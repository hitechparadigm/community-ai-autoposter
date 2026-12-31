"""The approvers' side: button taps, replies with feedback, ideas and links sent to the bot."""
import html
import re
import urllib.error
import urllib.parse
from datetime import timedelta

from community import config
from community.prompts import DATE_WORDS, REVISE_PROMPT

from .core import HTTPStatusError, alert, ADMIN_IDS, admin_key, answer, load_state, now, save_state, tg, visible_length
from .sources import fetch_page, wiki_text
from .ai import SCHEMA_REVISED, SOURCE_REF, _json, ask_claude, fix_homoglyphs
from .channels import ensure_photo, retire_telegraph
from .drafts import resend_drafts, auto_publish_on, close_draft, learn, publish_draft, send_draft
from .news import draft_from_link, read_article
from .history import _history_from, _write_history
from .research import NotCovered, research_topic
from .learning import handle_lessons, record_comment


# What Telegram sends the bot: taps, messages, approvers' reactions on drafts, readers' reaction counts
ALLOWED_UPDATES = ["callback_query", "message", "message_reaction", "message_reaction_count"]


def find_draft(s, sender, message_id):
    """The waiting draft whose message (the text or its Facebook card) this approver has as message_id."""
    key = admin_key(sender)
    return next(((k, v) for k, v in s["pending"].items()
                 if [key, message_id] in v.get("msgs", []) + v.get("card_msgs", [])), (None, None))


def decide(s, did, d, action, who):
    """Publish or skip a waiting draft (from a tap, a reply or a reaction). Returns the publish result text,
    "" for a skip, or None if publishing failed (the draft then stays waiting)."""
    if action == "pub":
        if d.get("publishing"):  # an earlier run crashed in the middle of publishing this one: don't post twice
            alert(f"Чернетка {did} могла вже вийти (попередній запуск перервався під час публікації). "
                  "Перевірте канал; чернетку закрито.")
            result = " (?)"
        else:
            d["publishing"] = now().isoformat()
            save_state(s)
            result = publish_draft(d, s)
            if result is None:
                d.pop("publishing", None)
                save_state(s)
                return None
        note = f"✅ Published by {who}{result}"
    else:
        result, note = "", f"❌ Skipped by {who}"
        learn(s, "skipped", d)
    del s["pending"][did]
    save_state(s)  # saved right after the decision, before anything that can fail, so it can't happen twice
    try:  # cosmetic: update the draft message, remove the Telegraph page of a skipped long-read
        close_draft(d, note)
        if action != "pub":
            retire_telegraph(d, s)
    except Exception as e:
        print(f"(could not close the draft message: {e})")
    if action == "pub" and d.get("channel_id"):  # the post is out and saved: does it show its photo?
        ensure_photo(d["channel_id"], s)
        save_state(s)
    return result


def _word(text):
    """A reply reduced to compare with PUBLISH_WORDS / SKIP_WORDS: lower case, no spaces or punctuation."""
    return re.sub(r"[\s.,!?:;\-—«»\"']+", "", text.lower())


def handle_reaction(r, s):
    """An approver put a reaction on a draft or its card: PUBLISH_REACTIONS (👍) publishes it."""
    sender = str((r.get("user") or {}).get("id", ""))
    if sender not in ADMIN_IDS:
        return
    new = {x.get("emoji") for x in r.get("new_reaction", [])} - {x.get("emoji") for x in r.get("old_reaction", [])}
    if not new & set(getattr(config, "PUBLISH_REACTIONS", ())):
        return
    did, d = find_draft(s, sender, r.get("message_id"))
    if d:
        who = html.escape(str(r["user"].get("first_name") or sender))
        print(f"Published by reaction: {d['url']}")
        if decide(s, did, d, "pub", who) is None:
            tg("sendMessage", chat_id=sender, text="Publishing failed, check the bot is a channel admin")
    else:  # say so, instead of leaving the approver waiting for a post that won't come
        print(f"👍 on message {r.get('message_id')} matches no waiting draft")
        tg("sendMessage", chat_id=sender, text=config.LABELS["feedback_gone"],
           reply_parameters={"message_id": r.get("message_id"), "allow_sending_without_reply": True})


# a reply asking for a different card photo: "/image QUERY", "фото: QUERY", "/фото QUERY", "фото без" (no photo)
PHOTO_REQUEST = re.compile(r"(?is)^\s*(?:/image|/photo|/фото|фото|photo|image)\s*[:\-—]?\s+(.{2,200})$")


def handle_feedback(msg, s):
    """An approver replied to a draft: "publish"/"skip" (PUBLISH_WORDS, SKIP_WORDS) decides it; anything else is
    feedback, and the bot rewrites the draft and sends the new version for approval."""
    sender = str((msg.get("from") or {}).get("id", ""))
    reply = msg.get("reply_to_message") or {}
    feedback = (msg.get("text") or "").strip()
    if sender not in ADMIN_IDS or not feedback:
        return
    if not reply:
        handle_idea(msg, s, sender)
        return
    did, d = find_draft(s, sender, reply.get("message_id"))
    word = _word(feedback)
    action = ("pub" if word in map(_word, getattr(config, "PUBLISH_WORDS", ())) else
              "skip" if word in map(_word, getattr(config, "SKIP_WORDS", ())) else "")
    if d and action:
        who = html.escape(str(msg["from"].get("first_name") or sender))
        print(f"{'Published' if action == 'pub' else 'Skipped'} by reply: {d['url']}")
        if decide(s, did, d, action, who) is None:
            tg("sendMessage", chat_id=sender, text="Publishing failed, check the bot is a channel admin",
               reply_parameters={"message_id": msg["message_id"]})
        return
    if not d:
        print(f"Reply to message {(msg.get('reply_to_message') or {}).get('message_id')} matches no waiting draft")
        tg("sendMessage", chat_id=sender, text=config.LABELS["feedback_gone"],
           reply_parameters={"message_id": msg["message_id"]})
        return
    photo = PHOTO_REQUEST.match(feedback)
    if photo:  # "/image Holodomor monument Winnipeg" or "фото: …": a new card photo, the text stays
        from .drafts import change_photo
        tg("sendMessage", chat_id=sender, text=change_photo(s, did, photo.group(1).strip()),
           reply_parameters={"message_id": msg["message_id"]})
        save_state(s)
        return
    tg("sendMessage", chat_id=sender, text=config.LABELS["feedback_working"],
       reply_parameters={"message_id": msg["message_id"]})
    print(f"Feedback on {d['url']}: {feedback[:200]}")
    learn(s, "feedback", d, feedback)
    who = html.escape(str(msg["from"].get("first_name") or sender))
    try:
        if d.get("topic"):  # a "Розбираємося" article: research and write it again with the feedback
            retire_telegraph(d, s)
            ok = research_topic(s, d["topic"], feedback)
        elif d.get("telegraph_path") and d.get("kind") in ("news", "tips"):  # a long news post: write it again
            retire_telegraph(d, s)
            ok = draft_from_link(s, d["url"], d["kind"], feedback)
        elif d.get("telegraph_path"):
            ok = _redo_long_read(d, feedback, s)
        else:
            ok = _revise_post(did, d, feedback, s)
    except Exception as e:
        print(f"FEEDBACK ERROR: {e}")
        ok = False
    if ok:
        close_draft(d, f"✏️ {config.LABELS['feedback_done']} ({who})")
    else:
        tg("sendMessage", chat_id=sender, text=config.LABELS["feedback_failed"],
           reply_parameters={"message_id": msg["message_id"]})


def handle_idea(msg, s, sender):
    """A message to the bot (not a reply): a link or an idea for a post. "історія …" / "/history …" makes a
    long-read, "варто знати …" / "/tips …" a practical story, a plain link a news post."""
    text = (msg.get("text") or "").strip()
    low = text.lower()
    say = lambda t: tg("sendMessage", chat_id=sender, text=t, reply_parameters={"message_id": msg["message_id"]})
    if low.startswith(("/start", "/help")) or not text:
        return say(config.LABELS["ideas_help"])
    mode = "news"
    for prefix, m in (("/history", "history"), ("/історія", "history"), ("історія", "history"),
                      ("/tips", "tips"), ("варто знати", "tips"), ("/news", "news")):
        if low.startswith(prefix):
            mode, text = m, text[len(prefix):].strip(" :—-")
            break
    urls = re.findall(r"https?://\S+", text)
    note = re.sub(r"https?://\S+", "", text).strip()
    if mode != "history" and not urls:  # a topic or a task, no link: search the web and write an article
        if len(note) < 15:
            return say(config.LABELS["idea_needs_link"])
        say(config.LABELS["research_working"])
        learn(s, "idea", None, msg.get("text", ""), mode="research")
        try:
            ok, missing = research_topic(s, note), ""
        except NotCovered as e:
            ok, missing = False, str(e)
        except Exception as e:
            print(f"RESEARCH ERROR: {e}")
            ok, missing = False, ""
        if not ok:
            say(config.LABELS["research_failed"] + (f"\n\n{missing}" if missing else ""))
        return
    say(config.LABELS["idea_working"])
    learn(s, "idea", None, msg.get("text", ""), mode=mode)
    ok = False
    try:
        if mode == "history":
            if urls:
                u = urls[0]
                src = ("wiki:" + urllib.parse.unquote(u.split("/wiki/", 1)[1])) if "wikipedia.org/wiki/" in u else u
            else:  # a topic: find its English Wikipedia article
                title = ask_claude(fast=True, prompt="Give the exact English Wikipedia article title for this Canadian history topic: "
                                   f"{note}\nReply with the title only.").strip().strip('"«»')[:120]
                src = "wiki:" + title.replace(" ", "_")
            ok = _history_from(s, src, False, note)
        elif urls:
            ok = draft_from_link(s, urls[0], mode, note)
    except Exception as e:
        print(f"IDEA ERROR: {e}")
    if not ok:
        say(config.LABELS["idea_failed"])


def _revise_post(did, d, feedback, s):
    """Rewrite a post (news, practical story, digest) by the feedback, keeping its links and format."""
    m = re.match(r'(<a href="[^"]*">&#8203;</a>)', d["text"])
    invisible = m.group(1) if m else ""
    text = d["text"][len(invisible):]
    # read_article also tries Claude's own fetch: sites like CTV block the bot's plain request, and without the
    # article "more details" has nothing to come from
    source = read_article(d["url"]) if d["url"].startswith("http") else ""
    r = _json(ask_claude(REVISE_PROMPT.format(feedback=feedback, post=text,
                                              article=SOURCE_REF if source else "(not available)"),
                         source=source or None, schema=SCHEMA_REVISED), "{", "}") or {}
    new = fix_homoglyphs(str(r.get("text", "")).replace("\\n", "\n")).strip()
    links_before = set(re.findall(r'href="([^"]+)"', text))
    bad_tag = re.search(r"<(?!/?(b|i|u|s|a|code|blockquote)\b)[^>]*>", new)
    new_links = set(re.findall(r'href="([^"]+)"', new)) - links_before - set(re.findall(r'https?://\S+', feedback))
    problem = ("empty" if not new else f"tag {bad_tag.group(0)}" if bad_tag
               else f"too long ({visible_length(new)} characters)" if visible_length(new) > 4000
               else "too short" if len(new) < 0.3 * len(text) else f"new links {new_links}" if new_links else "")
    if problem:
        print(f"Revision rejected: {problem} (article {'read' if source else 'not available'})")
        return False
    old = dict(d)
    card = dict(d.get("card_spec") or {})
    m = re.search(r"<b>(.*?)</b>", new, re.S)
    if card and m:  # new headline on the Facebook card
        card["title"] = re.sub(r"^\W+\s*", "", html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip()
    image = html.unescape(re.search(r'href="([^"]*)"', invisible).group(1)) if invisible else ""
    lp_url = (d.get("lp") or {}).get("url", "")
    sent = send_draft(s, d["url"], new, d["created"], kind=d.get("kind", "news"), card=card or None, image=image,
                      preview_url=lp_url if lp_url and lp_url != d["url"] and not image else "")
    if sent:
        for k in ("referral",):  # keep what the old draft had
            if old.get(k):
                s["pending"][did][k] = old[k]
    return sent


def _redo_long_read(d, feedback, s):
    """Write a long-read (history, this day) again from its source, following the feedback."""
    url = d["url"]
    if "wikipedia.org/wiki/" in url:
        article, url = wiki_text(urllib.parse.unquote(url.split("/wiki/", 1)[1]))
        image, source_name = fetch_page(url)[1], config.LABELS["wikipedia"]
    else:
        article, image = fetch_page(url, 15000)
        source_name = urllib.parse.urlparse(url).netloc.replace("www.", "")
    if len(article) < 500:
        return False
    m = re.search(r"<b>(.*?)</b>", d["text"], re.S)
    title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else url
    kind = d.get("kind") or "history"
    header = config.LABELS["thisday_header" if kind == "thisday" else "history_header"]
    opening = ("Start with the date" + DATE_WORDS[:-1] + " and what happened on it." if kind == "thisday"
               else "Open with a vivid detail or the key moment.")
    opening += (f"\n\nEDITOR'S FEEDBACK on the previous version (titled «{title}»); follow it closely: {feedback}")
    retire_telegraph(d, s)
    return _write_history(title, source_name, article, opening, header, source_name, d["url"], s,
                          now().isoformat(), image)


# Telegram drops a button tap about 150 seconds after it arrives if the bot hasn't collected it (measured with
# `bot.py watch`), while runs start only every 5 minutes. So during a run a listener looks at the queue every few
# seconds without reading it (getUpdates with no offset marks nothing as read) and keeps a copy of every update;
# cmd_approve handles the copies of any that Telegram dropped meanwhile.
HEARD = {}
_listening = []


def start_listening(every=3):
    """Start the background listener (once per process)."""
    if _listening:
        return
    import threading
    import time

    def listen():
        while True:
            try:
                for u in tg("getUpdates", timeout=0, limit=100, allowed_updates=ALLOWED_UPDATES):
                    HEARD.setdefault(u["update_id"], u)
            except Exception:
                pass  # a missed look is fine: the next one is a few seconds later
            time.sleep(every)

    _listening.append(threading.Thread(target=listen, daemon=True))
    _listening[0].start()


def cmd_approve():
    """Every run: read Telegram updates (taps, replies, ideas, comments, reactions) and act on them,
    publish drafts due for auto-publishing, and expire drafts older than DRAFT_EXPIRY_HOURS."""
    s = load_state()
    updates = None
    for attempt in range(3):  # reading taps is safe to retry; a dropped connection is usually momentary
        try:
            updates = tg("getUpdates", offset=s["tg_offset"], timeout=0, allowed_updates=ALLOWED_UPDATES)
            break
        except (urllib.error.URLError, ConnectionError, TimeoutError, HTTPStatusError) as e:
            if isinstance(e, HTTPStatusError) and e.code < 500:
                raise  # a real refusal (a revoked token): the run must fail visibly
            print(f"Telegram unreachable ({e}); retrying" if attempt < 2 else
                  f"Telegram unreachable ({e}); taps will be read on the next run")
            if attempt < 2:
                import time
                time.sleep(5)
    if updates is None:
        if not HEARD:
            return
        updates = []  # the listener's copies of taps can still be handled
    heard = {i: u for i, u in list(HEARD.items()) if i >= s["tg_offset"]}  # copies of taps Telegram may have dropped
    if heard:
        heard.update({u["update_id"]: u for u in updates})
        updates = [heard[i] for i in sorted(heard)]
    if updates and s["tg_offset"] and updates[0]["update_id"] > s["tg_offset"]:
        # Telegram numbers updates one by one: a gap can mean something else read them (another program using
        # the bot's token), which takes the taps. A gap of one now and then is normal (Telegram skips numbers for
        # update types the bot doesn't ask for, e.g. a reader editing a comment), so only several missing at once,
        # or many single gaps in a day, are reported.
        missing = updates[0]["update_id"] - s["tg_offset"]
        print(f"MISSING UPDATES: {missing} (dropped by Telegram before the bot collected them)")
        day = now().strftime("%Y-%m-%d")
        gaps = s.setdefault("update_gaps", {})
        gaps.update({day: gaps.get(day, 0) + missing})
        s["update_gaps"] = {d: n for d, n in gaps.items() if d >= (now() - timedelta(days=3)).strftime("%Y-%m-%d")}
    if updates and s["tg_offset"] and updates[0]["update_id"] > s["tg_offset"] and (missing >= 3 or gaps[day] >= 8):
        alert(f"{missing} оновлень Telegram (натискання, 👍, відповіді) не дійшли: Telegram видаляє натискання, якщо "
              "бот не забрав його за ~2,5 хв (наприклад, запуск затримався на GitHub).", key="missing updates")
    if updates and s["tg_offset"] and updates[0]["update_id"] - s["tg_offset"] >= 2:
        ask_to_tap_again(s, updates[0]["update_id"] - s["tg_offset"])
    if updates:
        print(f"{len(updates)} update(s) from {s['tg_offset']}: " + ", ".join(
            f"{u['update_id']} " + "/".join(k for k in u if k != "update_id") for u in updates))
    # Each update is handled, then the read position is saved, then the next one. If the run crashes halfway,
    # the saved position (pushed by save_state.sh, which always runs) makes the next run continue from the first
    # update not yet handled: nothing is lost, nothing is done twice. Telegram is told only at the end.
    for u in updates:
        try:
            _handle_update(u, s)
        except Exception as e:  # one bad update must not block the ones after it forever
            print(f"UPDATE ERROR {u['update_id']}: {e}")
            alert(f"Не вдалося обробити повідомлення/натискання {u['update_id']}: {str(e)[:300]}")
        s["tg_offset"] = u["update_id"] + 1
        save_state(s)
        HEARD.pop(u["update_id"], None)
    if updates:
        try:  # confirm to Telegram, so a run from an older state.json can't get these again
            tg("getUpdates", offset=s["tg_offset"], timeout=0, limit=1, allowed_updates=ALLOWED_UPDATES)
        except Exception as e:
            print(f"(could not confirm the updates: {e})")
    _auto_publish_and_expire(s)
    if resend_drafts(s):  # an approver who missed a draft (a dropped connection) gets it now
        save_state(s)


def ask_to_tap_again(s, missing):
    """Another program read some updates, and with them, probably, Publish taps. The approvers get one message
    with a Publish button for each draft still waiting (newest first), so a lost tap costs one more tap."""
    waiting = sorted(((d.get("created", ""), did, d) for did, d in s["pending"].items()), reverse=True)[:8]
    if not waiting:
        return
    def title(d):
        text = d.get("text") or ""
        bold = re.search(r"<b>(.*?)</b>", text, re.S)  # the headline (a header line like «Цей день…» comes first)
        first = re.sub(r"<[^>]+>", "", bold.group(1) if bold else text.strip().split("\n")[0])
        return html.unescape(first).strip()[:60] or "?"
    keyboard = {"inline_keyboard": [[{"text": "✅ " + title(d), "callback_data": f"pub:{did}"}] for _, did, d in waiting]}
    text = "Чернетки, що чекають. Натисніть, щоб опублікувати:" if not missing else (f"⚠️ {missing} натискань/повідомлень не дійшли до бота вчасно. "
            "Якщо ви натискали Publish, натисніть ще раз тут:")
    for admin in ADMIN_IDS:
        try:
            tg("sendMessage", chat_id=admin, text=text, reply_markup=keyboard)
        except Exception as e:
            print(f"(could not ask approver to tap again: {e})")


def _describe(u):
    """One log line about an update, without names, ids or text (the log is public): who (approver or not),
    where, what it points at, and which waiting draft that is."""
    m = u.get("message") or u.get("message_reaction") or (u.get("callback_query") or {}).get("message") or {}
    who = (u.get("message") or {}).get("from") or (u.get("message_reaction") or {}).get("user") \
        or (u.get("callback_query") or {}).get("from") or {}
    target = ((u.get("message") or {}).get("reply_to_message") or {}).get("message_id") \
        or (u.get("message_reaction") or {}).get("message_id") or m.get("message_id")
    return (f"  {u['update_id']}: approver={str(who.get('id', '')) in ADMIN_IDS} chat={(m.get('chat') or {}).get('type')} "
            f"target={target}")


def _handle_update(u, s):
    """One Telegram update: a reaction count, an approver's reaction, a message, or a button tap."""
    if not u.get("message_reaction_count"):
        print(_describe(u))
    if u.get("message_reaction_count"):  # readers' reactions to a channel post (anonymous counts)
        r = u["message_reaction_count"]
        s.setdefault("tg_reactions", {})[str(r["message_id"])] = {
            (x["type"].get("emoji") or x["type"].get("type", "?")): x["total_count"] for x in r.get("reactions", [])}
        return
    if u.get("message_reaction"):  # an approver's reaction on a draft (👍 = publish)
        handle_reaction(u["message_reaction"], s)
        return
    if u.get("message"):
        m = u["message"]
        if m.get("chat", {}).get("type") in ("group", "supergroup"):  # a reader's comment under a post
            record_comment(m, s)
        else:  # an approver's message: a reply to a draft = feedback; anything else = an idea for a post
            handle_feedback(m, s)
            save_state(s)
        return
    cq = u.get("callback_query")
    if not cq:
        return
    if (cq.get("data") or "").startswith("lessons:"):
        if str(cq["from"]["id"]) in ADMIN_IDS:
            handle_lessons(cq, s)
        return
    if str(cq["from"]["id"]) not in ADMIN_IDS:
        answer(cq, "Not allowed")
        return
    who = html.escape(str(cq["from"].get("first_name") or cq["from"]["id"]))
    action, _, did = (cq.get("data") or "").partition(":")
    if action in ("reel", "reelskip"):  # the daily Reel: publish to Telegram + Facebook, or skip
        from .reels import publish_reel, skip_reel
        key, _, lang = did.partition(".")
        status = publish_reel(s, key, lang) if action == "reel" else skip_reel(s, key, lang)
        save_state(s)
        answer(cq, status, alert=action == "reel" and not status.startswith("Published"))
        if status.startswith(("Published", "Skipped")):
            try:
                tg("editMessageReplyMarkup", chat_id=cq["message"]["chat"]["id"],
                   message_id=cq["message"]["message_id"],
                   reply_markup={"inline_keyboard": [[{"text": f"{'✅ ' + status if action == 'reel' else '❌ Skipped'}"
                                                               f" · {who}", "callback_data": "noop"}]]})
            except Exception:
                pass
        return
    if action == "noop":
        answer(cq, "")
        return
    if action == "fbretry":  # a post Facebook refused earlier: Facebook only
        from .drafts import retry_facebook
        status = retry_facebook(s, did)
        save_state(s)
        answer(cq, status, alert=not status.startswith("Published"))
        if status.startswith("Published"):
            try:
                tg("editMessageText", chat_id=cq["message"]["chat"]["id"], message_id=cq["message"]["message_id"],
                   text=f"✅ Facebook: опубліковано ({who})")
            except Exception:
                pass
        return
    d = s["pending"].get(did)
    if not d:
        answer(cq, "Already handled or expired")
        return
    result = decide(s, did, d, "pub" if action == "pub" else "skip", who)
    if result is None:
        answer(cq, "Publishing failed, check the bot is a channel admin", alert=True)
    else:
        answer(cq, "Published" + result if action == "pub" else "Skipped")


def _auto_publish_and_expire(s):
    """Publish drafts due for auto-publishing (config.AUTO_PUBLISH), expire drafts older than DRAFT_EXPIRY_HOURS."""
    # Auto-publish: drafts of the kinds switched on in config.AUTO_PUBLISH go out after the waiting time
    due = (now() - timedelta(minutes=getattr(config, "AUTO_PUBLISH_AFTER_MINUTES", 60))).isoformat()
    for did, d in list(s["pending"].items()):
        if auto_publish_on(d.get("kind", "news")) and d["created"] < due:
            result = publish_draft(d, s)
            if result is not None:
                close_draft(d, f"✅ Published automatically{result}")
                del s["pending"][did]
                save_state(s)

    cutoff = (now() - timedelta(hours=config.DRAFT_EXPIRY_HOURS)).isoformat()
    for did, d in list(s["pending"].items()):
        if d["created"] < cutoff:
            close_draft(d, "⌛ Expired")
            retire_telegraph(d, s)
            del s["pending"][did]
    save_state(s)


def cmd_publish(match):
    """Publish a waiting draft from GitHub (Actions → Publish approved posts → draft): for when taps don't arrive."""
    s = load_state()
    found = [(did, d) for did, d in s["pending"].items() if match and (match == did or match in d["url"])]
    if len(found) != 1:
        raise SystemExit(f"{len(found)} waiting drafts match '{match}': " + "; ".join(
            f"{did} {d['url'][:80]}" for did, d in s["pending"].items()))
    did, d = found[0]
    result = decide(s, did, d, "pub", "GitHub")
    print(f"Published from GitHub: {d['url']}" if result is not None else "Publishing failed")
