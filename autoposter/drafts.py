"""Drafts waiting for approval: sending them to approvers, daily counts, the learning log, publishing."""
import hashlib
import html
import re
from datetime import timedelta

from community import config
from community.prompts import REFERRAL_MATCH_PROMPT

from .core import ADMIN_IDS, LOCAL, admin_key, alert, now, tg
from .ai import SCHEMA_REFERRAL, _json, ask_claude, take_trace
from .cards import make_card
from .channels import buttons, post_to_facebook, preview, warm


def close_draft(d, status):
    """On every approver's copy of the draft, replace the buttons with a status line."""
    by_key = {admin_key(a): a for a in ADMIN_IDS}
    msgs = d.get("msgs") or [[ADMIN_IDS[0], d["admin_msg_id"]]]  # older drafts stored one id
    for who, msg_id in msgs:
        chat_id = by_key.get(who, who if who in ADMIN_IDS else None)
        if not chat_id:
            continue
        try:
            tg("editMessageText", chat_id=chat_id, message_id=msg_id,
               text=d["text"] + f"\n\n— {status}", parse_mode="HTML",
               link_preview_options={"is_disabled": True})
        except Exception as e:
            print(f"Could not update a draft message: {e}")


def auto_publish_on(kind):
    """Whether this kind of post goes out without approval (AUTO_PUBLISH in config.py)."""
    return bool(getattr(config, "AUTO_PUBLISH", {}).get(kind))


def send_draft(s, url, text, stamp, image="", preview_url="", kind="news", note="", card=None, fb=""):
    """Send a draft with Publish/Skip buttons to every approver and remember it.
    With an image, the picture is shown above the post (via an invisible link) instead of the source preview."""
    did = hashlib.sha1(url.encode()).hexdigest()[:10]
    if preview_url:
        if preview_url.startswith("https://telegra.ph/"):
            warm(preview_url)  # the slow first visit is ours, so Telegram gets the page (and its photo) at once
        lp = {"url": preview_url, "prefer_large_media": True, "show_above_text": True}
    elif image:
        text = f'<a href="{html.escape(image, quote=True)}">&#8203;</a>' + text
        lp = {"url": image, "prefer_large_media": True, "show_above_text": True}
    else:
        lp = preview(url)
    note += "\n\n<i>" + html.escape(count_note(s, kind), quote=False) + "</i>"
    if auto_publish_on(kind):
        at = (now() + timedelta(minutes=config.AUTO_PUBLISH_AFTER_MINUTES)).astimezone(LOCAL)
        note += "\n\n<i>⏱ " + config.LABELS["auto_publish_note"].format(time=f"{at:%H:%M}") + "</i>"
    msgs = []
    for admin in ADMIN_IDS:
        try:
            msg = tg("sendMessage", chat_id=admin, text=text + note, parse_mode="HTML",
                     link_preview_options=lp, reply_markup=buttons(did))
            msgs.append([admin_key(admin), msg["message_id"]])
        except Exception as e:  # e.g. this approver never pressed Start in the bot
            print(f"Could not send a draft to approver #{ADMIN_IDS.index(admin) + 1}: {e}")
    if msgs:
        s["pending"][did] = {"url": url, "text": text, "created": now().isoformat(), "msgs": msgs, "lp": lp,
                             "kind": kind, "trace": take_trace(), "note": note}
        if fb:
            s["pending"][did]["fb"] = fb
        card_msgs = []
        if card:
            card.setdefault("avoid", s.get("card_photos", [])[-config.CARD_PHOTO_MEMORY:])
            card.setdefault("story", html.unescape(re.sub(r"<[^>]+>", " ", text)))  # to check people in photos
        file_id = make_card(card, card_msgs)
        if card and card.get("photo"):  # never the same photo on cards in a row
            from .reels import photo_key
            s["card_photos"] = (s.get("card_photos", []) + [photo_key(card["photo"])])[-200:]
        if file_id:
            s["pending"][did]["card"] = file_id
            s["pending"][did]["card_msgs"] = card_msgs
        if card and (file_id or card.get("photo")):  # kept even if the upload failed: drawn again at publishing
            s["pending"][did]["card_spec"] = {k: v for k, v in card.items() if k not in ("queries", "avoid", "story")}
    return bool(msgs)


def _ref_today(s):
    """How many news posts with a referral link were published today."""
    today = now().astimezone(LOCAL).strftime("%Y-%m-%d")
    r = s.get("ref_news", {})
    return r.get("count", 0) if r.get("date") == today else 0


def matching_referral(s, post):
    """A (text, link) offer that clearly fits this news story, within the daily limit; otherwise None."""
    refs = getattr(config, "REFERRALS", [])
    cap = getattr(config, "REFERRALS_IN_NEWS_PER_DAY", 0)
    waiting = sum(1 for d in s["pending"].values() if d.get("referral"))
    if not refs or _ref_today(s) + waiting >= cap:
        return None
    offers = "\n".join(f"[{i}] {r[0]} ({r[2] if len(r) > 2 else ''})" for i, r in enumerate(refs))
    pick = _json(ask_claude(fast=True, prompt=REFERRAL_MATCH_PROMPT.format(
        offers=offers, post=f"{post['title']}\n{post['body']}"), schema=SCHEMA_REFERRAL), "{", "}") or {}
    try:
        i = int(pick.get("id"))
    except (TypeError, ValueError):
        return None
    if 0 <= i < len(refs):
        print(f"Referral added: {refs[i][0]}")
        return refs[i][:2]
    return None


def publish_draft(d, s):
    """Post a draft to the channel (and Facebook). Returns a status suffix, or None if Telegram failed."""
    try:
        sent = tg("sendMessage", chat_id=config.CHANNEL, text=d["text"], parse_mode="HTML",
                  link_preview_options=d.get("lp") or preview(d["url"]))
    except Exception as e:
        print(f"PUBLISH ERROR: {e}")
        alert(f"Не вдалося опублікувати в Telegram ({d['url'][:100]}): {str(e)[:300]}")
        return None
    remember_published(s, d, sent.get("message_id"))
    fb, fb_id = "", None
    try:
        fb_id = post_to_facebook(d)
        if fb_id:
            fb = " + Facebook"
    except Exception as e:
        print(f"FACEBOOK ERROR: {e}")
        fb = " (Facebook failed)"
        offer_facebook_retry(s, d, e)
    if d.get("referral"):
        today = now().astimezone(LOCAL).strftime("%Y-%m-%d")
        s["ref_news"] = {"date": today, "count": _ref_today(s) + 1}
    kind = d.get("kind") or "news"
    n, limit = daily_count(s, kind, add=1)
    learn(s, "published", d, tg=sent.get("message_id"), fb=fb_id if isinstance(fb_id, str) else None)
    print(f"Published {d['url']}")
    d["channel_id"] = sent.get("message_id")  # for the photo check once the decision is saved (approval.decide)
    return fb + f" · {n}/{limit}" + (" ⚠️" if n > limit else "")


def remember_published(s, d, message_id):
    """Keep a published post for 3 days (its text, card, long-read page): the daily Reel is made from one."""
    if not message_id:
        return
    posts = s.setdefault("published_posts", {})
    cutoff = (now() - timedelta(days=3)).isoformat()
    for k in [k for k, v in posts.items() if v.get("at", "") < cutoff]:
        del posts[k]
    posts[str(message_id)] = {"at": now().isoformat(), "text": d.get("text", ""), "url": d.get("url", ""),
                              "kind": d.get("kind") or "news", "card_spec": d.get("card_spec") or {},
                              "telegraph_path": d.get("telegraph_path", "")}


FB_RETRY_KEEP = ("text", "fb", "card", "card_spec", "lp", "url", "kind")


def offer_facebook_retry(s, d, error):
    """Facebook refused a post that is already in the Telegram channel: keep what Facebook needs and send the
    approvers a 🔁 button that posts it to Facebook only (never to Telegram again)."""
    key = hashlib.sha1(d["url"].encode()).hexdigest()[:10]
    retry = s.setdefault("fb_retry", {})
    for k in [k for k, v in retry.items() if v.get("at", "") < (now() - timedelta(days=3)).isoformat()]:
        del retry[k]
    retry[key] = {**{k: d[k] for k in FB_RETRY_KEEP if k in d}, "at": now().isoformat()}
    title = re.sub(r"<[^>]+>", "", (re.search(r"<b>(.*?)</b>", d.get("text", ""), re.S) or [None, d["url"]])[1])
    text = (f"⚠️ Facebook не прийняв публікацію (у Telegram вона вийшла): «{html.unescape(title)[:80]}».\n"
            f"{str(error)[:300]}\nКоли виправите причину (токен, текст), натисніть, щоб опублікувати лише у Facebook:")
    keyboard = {"inline_keyboard": [[{"text": "🔁 Facebook", "callback_data": f"fbretry:{key}"}]]}
    for admin in ADMIN_IDS:
        try:
            tg("sendMessage", chat_id=admin, text=text, reply_markup=keyboard)
        except Exception as ex:
            print(f"(could not offer the Facebook retry: {ex})")


def retry_facebook(s, key):
    """Post a stored post to Facebook only. Returns a short status for the button."""
    d = s.get("fb_retry", {}).get(key)
    if not d:
        return "Already done or expired"
    try:
        fb_id = post_to_facebook(d)
    except Exception as e:
        return f"Facebook failed again: {str(e)[:150]}"
    if not fb_id:
        return "Facebook isn't set up"
    del s["fb_retry"][key]
    learn(s, "facebook_retry", d, fb=fb_id if isinstance(fb_id, str) else None)
    print(f"Facebook retry published {d['url']}")
    return "Published on Facebook"


NO_PHOTO = {"без", "без фото", "none", "no photo", "graphic", "графіка"}


def change_photo(s, did, query):
    """Redraw a waiting draft's card with a photo found for QUERY (an approver's words, Ukrainian or English),
    or with no photo. Returns the message for the approver."""
    d = s["pending"].get(did)
    if not d or not d.get("card_spec"):
        return "Ця чернетка без картки для Facebook."
    card = {k: v for k, v in d["card_spec"].items() if k not in ("photo", "credit", "credit_page", "queries")}
    if query.lower().strip(" .") in NO_PHOTO:
        card["no_photo"] = True  # no landmark fallback either
    else:
        from .sources import commons_image
        from .cards import card_photo
        photo = card_photo(commons_image(query)) or card_photo(commons_image(translate_query(query)))
        if not photo:
            return f"Не знайшов вільного фото для «{query}». Спробуйте інші слова (англійською теж можна)."
        card["photo"] = photo
    sent = []
    file_id = make_card(card, sent)
    if not file_id:
        return "Не вдалося намалювати картку."
    d["card"], d["card_msgs"] = file_id, d.get("card_msgs", []) + sent
    d["card_spec"] = {k: v for k, v in card.items() if k != "queries"}
    print(f"New card photo for {d['url']}: {card.get('photo') or 'none'}")
    return "🖼 Нова картка вище: її і буде опубліковано у Facebook."


def translate_query(query):
    """A photo search in English (Wikipedia titles are English): one short call to the fast model."""
    if not re.search(r"[а-яіїєґ]", query, re.I):
        return query
    try:
        return ask_claude(f"Translate this photo search into a short English Wikipedia-style search phrase. "
                          f"Reply with the phrase only.\n\n{query}", fast=True).strip().splitlines()[0].strip("\"")
    except Exception:
        return query


def daily_count(s, kind, add=0):
    """(published today, daily limit) for this kind of post; add=1 counts one more."""
    today = now().astimezone(LOCAL).strftime("%Y-%m-%d")
    log = s.setdefault("published_log", {})
    if add:
        log.setdefault(today, {})[kind] = log.get(today, {}).get(kind, 0) + add
        for day in [d for d in log if d < (now() - timedelta(days=60)).strftime("%Y-%m-%d")]:
            del log[day]
    limit = getattr(config, "DAILY_LIMITS", {}).get(kind) or len(config.SCHEDULE.get(kind, [])) or 1
    return log.get(today, {}).get(kind, 0), limit


def count_note(s, kind):
    """The draft's daily count line, e.g. "📊 Сьогодні опубліковано новин: 4 з 5" (⚠️ at or over the limit)."""
    n, limit = daily_count(s, kind)
    name = config.KIND_NAMES.get(kind, kind)
    over = " ⚠️" if n >= limit else ""
    return config.LABELS["count_line"].format(n=n, limit=limit, kind=name) + over


def learn(s, event, d=None, text="", **extra):
    """Remember what happened to a post (published, skipped, feedback, idea) for the monthly review."""
    m = re.search(r"<b>(.*?)</b>", (d or {}).get("text", ""), re.S)
    entry = {"t": now().isoformat(timespec="seconds"), "event": event, "kind": (d or {}).get("kind", ""),
             "title": html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))[:150] if m else "", "text": text[:500],
             **extra}
    if (d or {}).get("trace"):  # how the draft was made (source, checks, review rounds, cost): for the stats
        entry["trace"] = d["trace"]
    cutoff = (now() - timedelta(days=120)).isoformat()
    s["learn"] = [e for e in s.get("learn", []) if e["t"] > cutoff][-1500:] + [entry]


def resend_drafts(s, match=""):
    """Send waiting drafts again to approvers who never got them (a dropped connection, the bot not started yet).
    match: a draft id or part of its link; empty = every waiting draft. Returns how many messages were sent."""
    sent = 0
    for did, d in s["pending"].items():
        if match and match != did and match not in d["url"]:
            continue
        have = {k for k, _ in d.get("msgs", [])}
        if not match and d.get("resent", 0) >= 3:  # an approver who can't get messages (never started the bot)
            continue
        missing = [a for a in ADMIN_IDS if admin_key(a) not in have]
        if missing and not match:
            d["resent"] = d.get("resent", 0) + 1
        for admin in missing:
            try:
                msg = tg("sendMessage", chat_id=admin, text=d["text"] + d.get("note", ""), parse_mode="HTML",
                         link_preview_options=d.get("lp") or preview(d["url"]), reply_markup=buttons(did))
                d.setdefault("msgs", []).append([admin_key(admin), msg["message_id"]])
                sent += 1
                print(f"Resent draft {did} to approver #{ADMIN_IDS.index(admin) + 1}")
            except Exception as e:
                print(f"Could not resend draft {did} to approver #{ADMIN_IDS.index(admin) + 1}: {e}")
    return sent
