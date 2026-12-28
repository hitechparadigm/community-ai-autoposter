"""Commands that tie the rest together: the 5-minute tick, checks, previews, manual tools."""
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.parse
from datetime import datetime, timedelta, timezone

from community import config

from .core import alert, FB_PAGE_ID, FB_TOKEN, LOCAL, http, load_state, merge_state, now, save_state, tg
from .ai import _print_usage, ask_claude
from .sources import commons_image, fetch_page, outlet_name, page_title, parse_feed, split_queries
from .cards import card_photo, make_card, render_card, send_card
from .channels import format_post, move_photo_down, preview
from .drafts import send_draft
from .news import cmd_digest, cmd_draft
from .history import cmd_history, cmd_history_from, cmd_rewrite, cmd_thisday, history_card
from .learning import cmd_review, cmd_stats
from .evals import cmd_eval
from .research import NotCovered, research_topic
from .approval import cmd_approve

START = time.time()  # when this run started (the tick listens for taps until shortly before the next one)


def _daily_reel():
    import shutil
    import subprocess
    if not shutil.which("ffmpeg") and os.environ.get("GITHUB_ACTIONS"):  # installed only on the run that needs it
        subprocess.run("sudo apt-get update -q && sudo apt-get install -y -q ffmpeg", shell=True, check=False,
                       stdout=subprocess.DEVNULL)
    from .reels import cmd_daily_reel
    cmd_daily_reel()


def cmd_tick():
    """Runs every 5 minutes: starts the drafts that are due by config.SCHEDULE (local time, catching up on
    late runs), then publishes approved posts."""
    jobs = {"digest": cmd_digest, "thisday": cmd_thisday, "news": cmd_draft, "history": cmd_history,
            "tips": lambda: cmd_draft("tips"), "review": cmd_review, "reel": _daily_reel}
    from .approval import start_listening
    start_listening()  # copies taps as they arrive: Telegram drops one the bot hasn't collected in ~150 s
    cmd_approve()  # taps first: a scheduled job can take minutes, approvers shouldn't wait for it
    local = now().astimezone(LOCAL)
    for job, slots in config.SCHEDULE.items():
        for slot in slots:
            h, m = map(int, slot.split(":"))
            due = local.replace(hour=h, minute=m, second=0, microsecond=0)
            key = f"{job} {due:%Y-%m-%d %H:%M}"
            if not (due <= local < due + timedelta(hours=config.CATCH_UP_HOURS)):
                continue
            s = load_state()
            done = s.setdefault("schedule_done", {})
            if key in done:
                continue
            done[key] = now().isoformat()
            week_ago = (now() - timedelta(days=7)).isoformat()
            s["schedule_done"] = {k: v for k, v in done.items() if v > week_ago}
            save_state(s)  # mark first, so a crash can't make the same draft twice
            print(f"Running {key}")
            try:
                jobs[job]()
            except (Exception, SystemExit) as e:  # one job failing must not stop the others or publishing
                print(f"JOB ERROR {key}: {e}")
                s = load_state()
                failed = s.setdefault("schedule_failed", {})
                failed[key] = failed.get(key, 0) + 1
                s["schedule_failed"] = {k: v for k, v in failed.items() if k.split(" ", 1)[1] >= f"{now() - timedelta(days=7):%Y-%m-%d}"}
                retry = failed[key] <= config.JOB_RETRIES
                if retry:  # let the next tick (5 minutes later) run it again
                    s.get("schedule_done", {}).pop(key, None)
                save_state(s)
                alert(f"{key}: {str(e)[:300]}" + (" — повторю за 5 хв." if retry else " — більше не повторюю."),
                      key=f"job {key} {failed[key]}")
    cmd_approve()
    # Keep collecting taps until the next run is about to start (runs every 5 minutes, one at a time), so a tap
    # never waits long enough for Telegram to drop it, and a tapped post goes out within ~15 seconds.
    while time.time() - START < config.LISTEN_SECONDS:
        time.sleep(15)
        cmd_approve()


def cmd_check():
    """Check the Telegram and Facebook connections without posting anything."""
    ok = True
    try:
        me, chat = tg("getMe"), tg("getChat", chat_id=config.CHANNEL)
        print(f"Telegram: OK, bot @{me['username']}, channel {chat.get('title')}")
        hook = tg("getWebhookInfo")
        if hook.get("url"):  # a webhook stops the bot from reading taps
            ok = False
            print(f"Telegram: a webhook is set ({hook['url'].split('/')[2]}); taps can't be read. Revoke the token.")
        print(f"Telegram: waiting taps {hook.get('pending_update_count', 0)}")
        if hook.get("pending_update_count"):  # peek (doesn't mark anything as read)
            peek = tg("getUpdates", timeout=0, limit=10)
            print("Telegram: waiting updates " + ", ".join(
                f"{u['update_id']}:{'/'.join(k for k in u if k != 'update_id')}" for u in peek)
                  + f"; the bot reads from {load_state().get('tg_offset')}")
    except Exception as e:
        ok = False
        print(f"Telegram: FAILED ({e})")
    if os.environ.get("ANTHROPIC_API_KEY"):  # one tiny call per model: the key, the credit and both model names
        for fast in (False, True):
            name = (getattr(config, "FAST_MODEL", "") or config.MODEL) if fast else config.MODEL
            try:
                ask_claude("Reply with the word OK.", fast=fast)
                print(f"Claude: OK, {name}")
            except BaseException as e:  # ask_claude exits on a missing key; an HTTP error says why (e.g. credit)
                ok = False
                print(f"Claude: FAILED for {name} ({str(e)[:200]})")
    if not (FB_PAGE_ID and FB_TOKEN):
        print("Facebook: not set up (FACEBOOK_PAGE_ID / FACEBOOK_PAGE_TOKEN missing)")
    else:
        tok = urllib.parse.quote(FB_TOKEN)
        try:
            page = json.loads(http(f"https://graph.facebook.com/{FB_PAGE_ID}?fields=name&access_token={tok}"))
            info = json.loads(http(f"https://graph.facebook.com/debug_token?input_token={tok}&access_token={tok}"))["data"]
            exp = info.get("expires_at") or 0
            when = "never" if not exp else datetime.fromtimestamp(exp, timezone.utc).strftime("%Y-%m-%d")
            print(f"Facebook: OK, page {page.get('name')}, token type {info.get('type')}, expires {when}")
            print(f"Facebook permissions: {', '.join(info.get('scopes', []))}")
            feed = json.loads(http(f"https://graph.facebook.com/{FB_PAGE_ID}/posts?fields=created_time,message"
                                   f"&limit=3&access_token={tok}")).get("data", [])
            for p in feed:  # the latest posts, to confirm what went out
                print(f"Facebook latest: {p.get('created_time')} {(p.get('message') or '')[:60]!r}")
            for e in [e for e in load_state().get("learn", []) if e.get("fb")][-4:]:  # the bot's own last posts
                try:
                    p = json.loads(http(f"https://graph.facebook.com/{e['fb']}?fields=is_published,is_hidden,is_expired,timeline_visibility,is_eligible_for_promotion,"
                                        f"privacy,permalink_url,created_time,status_type,from&access_token={tok}"))
                    print(f"Facebook bot post {e['t'][:16]} {e.get('title', '')[:40]!r}: published={p.get('is_published')} "
                          f"hidden={p.get('is_hidden')} expired={p.get('is_expired')} timeline={p.get('timeline_visibility')} promotable={p.get('is_eligible_for_promotion')} "
                          f"privacy={(p.get('privacy') or {}).get('value')} type={p.get('status_type')} "
                          f"from={(p.get('from') or {}).get('name')} {p.get('permalink_url')} "
                          f"https://www.facebook.com/{e['fb'].replace('_', '/posts/')}")
                except Exception as ex:
                    print(f"Facebook bot post {e['t'][:16]} {e.get('title', '')[:40]!r}: NOT FOUND ({str(ex)[:120].replace(FB_TOKEN, '***')})")
            if "pages_manage_posts" not in info.get("scopes", []):
                ok = False
                print(f"Facebook: the token can't post (missing pages_manage_posts; has {info.get('scopes')})")
        except Exception as e:
            ok = False
            print(f"Facebook: FAILED ({str(e).replace(FB_TOKEN, '***')})")
    feeds = list(config.FEEDS) + [tuple(f.split("|", 1)) + ("test",) for f in os.environ.get("TEST_FEEDS", "").split()]
    broken = []
    for name, url, _region in feeds:  # every news feed should give stories
        try:
            n = len(parse_feed(http(url, timeout=45), name))
        except Exception as e:
            n, name = 0, f"{name} ({str(e)[:80]})"
        if not n and not name.startswith("News search"):  # a search can simply have no results today
            broken.append(name)
        elif _region == "test":
            print(f"Feed test OK: {name} — {n} stories")
    print(f"Feeds: {len(feeds) - len(broken)} of {len(feeds)} working" + (f"; not working: {'; '.join(broken)}" if broken else ""))
    if not ok:
        sys.exit(1)


def cmd_cards(path="community/samples/cards.json"):
    """Draw sample Facebook cards (to try changes to card.html): sends them to the approvers and saves them in cards/."""
    os.makedirs("cards", exist_ok=True)
    one = os.environ.get("CARD_JSON", "").strip()  # a single card given as JSON (e.g. for a post made earlier)
    cards = json.loads(one) if one else json.load(open(path, encoding="utf-8"))
    cards = cards if isinstance(cards, list) else [cards]
    from .cards import pick_card_photo
    for i, card in enumerate(cards, 1):
        if not card.get("photo"):
            pick_card_photo(card)  # as for real drafts: a photo that fits the headline
        if "wikimedia.org" in card.get("photo", "") and not card.get("credit"):
            from .sources import commons_credit
            card["credit"] = commons_credit(card["photo"])["who"]
        png = render_card(card)
        if not png:
            continue
        name = f"cards/{i}-{card.get('kind', 'news')}.png"
        open(name, "wb").write(png)
        send_card(png, "🖼 Facebook" if one else f"🖼 Зразок картки: {card.get('kind', 'news')}")
        print(f"{name}: photo {card.get('photo') or 'none'}")


def cmd_edit(link):
    """Replace the text of a published post, in the channel and on Facebook.
    EDIT_TEXT: the new text (first line the headline, then the body), with EDIT_SOURCE (optional) as the source.
    No EDIT_TEXT but EDIT_SOURCE: the post is written again from that article, with today's rules (EDIT_MODE
    "tips" for a 💡 Варто знати post). Facebook is updated when the bot published the post (its id is in the
    learning log); the Facebook card picture can't be changed, only the text."""
    m = re.search(r"(\d+)\s*$", link.strip().rstrip("/"))
    text = os.environ.get("EDIT_TEXT", "").strip()
    source = os.environ.get("EDIT_SOURCE", "").strip()
    if not m or not (text or source):
        sys.exit("Usage: edit POST_LINK, with the new text in EDIT_TEXT or the article link in EDIT_SOURCE")
    msg_id = int(m.group(1))
    if text:
        title, _, body = text.partition("\n")
        if source:
            post = format_post(title.strip(), body.strip(), outlet_name(source), source)
        else:
            post = f"<b>{html.escape(title.strip(), quote=False)}</b>\n\n{html.escape(body.strip(), quote=False)}"
    else:  # write it again from the article
        from .news import more_coverage, read_article, write_news
        mode = os.environ.get("EDIT_MODE", "news").strip() or "news"
        article = read_article(source)
        if not article:
            sys.exit("Can't read the article")
        it = {"url": source, "title": page_title(source), "summary": "", "source": outlet_name(source),
              "region": "Canada", "community": False}
        article, extra = more_coverage(it, article)
        new = write_news(it, article, mode)
        if not new:
            sys.exit("Could not write the post")
        header = config.LABELS["tips_header"] if mode == "tips" else ""
        post = format_post(f"{new['emoji']} {new['title']}".strip(), new["body"], it["source"], source,
                           header=header, also=extra)
        if new["problems"]:
            print("Review notes: " + "; ".join(new["problems"]))
        print(f"New headline: {new['title']}")
    tg("editMessageText", chat_id=config.CHANNEL, message_id=msg_id, text=post, parse_mode="HTML",
       link_preview_options=preview(source) if source else {"is_disabled": True})
    print(f"Edited post {msg_id}")
    fb = next((e.get("fb") for e in reversed(load_state().get("learn", [])) if e.get("tg") == msg_id), "")
    if fb and FB_TOKEN:
        from .channels import fb_text, no_domains
        http(f"https://graph.facebook.com/v21.0/{fb}", {"message": no_domains(fb_text(post)),
                                                        "access_token": FB_TOKEN})
        print("Edited the Facebook post too")


def cmd_compare(urls, mode="news"):
    """Write the same articles with and without the language pass and print both, side by side (nothing is sent).
    For judging a change in how posts are written on real stories."""
    from .news import more_coverage, read_article, write_news
    out = []
    for url in urls:
        article = read_article(url)
        if not article:
            print(f"Can't read {url}")
            continue
        print(f"ARTICLE {url}: {len(article)} characters; starts: {article[:600]!r}")
        it = {"url": url, "title": page_title(url), "summary": "", "source": outlet_name(url), "region": "Canada",
              "community": any(w.lower() in f"{url} {page_title(url)}".lower() for w in config.COMMUNITY_WORDS)}
        article, _ = more_coverage(it, article)
        for label, model in (("BEFORE (no language pass)", ""), ("AFTER (with it)", config.LANGUAGE_MODEL)):
            if label.startswith("BEFORE") and os.environ.get("COMPARE_ONLY_AFTER"):
                continue
            keep, config.LANGUAGE_MODEL = config.LANGUAGE_MODEL, model
            try:
                p = write_news(it, article, mode)
            except Exception as e:  # a held draft is a result too
                p = {"title": f"(not written: {e})", "body": "", "problems": []}
            finally:
                config.LANGUAGE_MODEL = keep
            block = f"### {label}: {it['title']}\n\n**{p['title']}**\n\n{p['body']}\n"
            if p.get("problems"):
                block += "\n⚠️ " + "; ".join(p["problems"]) + "\n"
            print(block)
            out.append(block)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("\n---\n".join(out))


def cmd_post():
    """A draft from your own text (POST_TEXT: headline on the first line, then the body; POST_SOURCE: optional
    source link; POST_PHOTO: optional picture searches 'A | B'). It goes to the approvers like any draft,
    with its Facebook card, and is published to the channel and Facebook when approved."""
    text = os.environ.get("POST_TEXT", "").strip()
    if not text:
        sys.exit("POST_TEXT is empty")
    title, _, body = text.partition("\n")
    source = os.environ.get("POST_SOURCE", "").strip()
    s = load_state()
    if source:
        post = format_post(title.strip(), body.strip(), outlet_name(source), source)
        key = source
    else:
        post = f"<b>{html.escape(title.strip(), quote=False)}</b>\n\n{html.escape(body.strip(), quote=False)}"
        key = "own:" + hashlib.sha1(text.encode()).hexdigest()[:10]
    region = getattr(config, "REGIONS", {}).get("Canada", ("", ""))
    card = {"kind": "news", "title": title.strip(), "tag": region[0],
            "queries": [*split_queries(os.environ.get("POST_PHOTO", "")), region[1]]}
    if send_draft(s, key, post, now().isoformat(), card=card):
        print("Draft sent")
    save_state(s)


def cmd_recard(match):
    """Redraw the Facebook card of a waiting draft whose source link contains MATCH (e.g. after a design fix)."""
    s = load_state()
    for did, d in s["pending"].items():
        if match.lower() not in d["url"].lower():
            continue
        m = re.search(r"<b>(.*?)</b>", d["text"], re.S)
        title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else ""
        kind = d.get("kind") or "news"
        header = config.LABELS["thisday_header"] if kind == "thisday" else config.LABELS["history_header"]
        image = fetch_page(d["url"])[1] if d["url"].startswith("http") else ""
        if d.get("card_spec"):  # the card as first made (kind, title, tag, date): redraw it, finding a photo again
            card = {k: v for k, v in d["card_spec"].items() if k not in ("photo", "credit")}
            card["queries"] = [title] if kind in ("history", "thisday") else []
        else:
            card = (history_card(kind, header, title, image, "", "") if kind in ("history", "thisday")
                    else {"kind": kind, "title": title})
        sent = []
        file_id = make_card(card, sent)
        if file_id:
            d["card"], d["card_msgs"] = file_id, d.get("card_msgs", []) + sent
            d["card_spec"] = {k: v for k, v in card.items() if k != "queries"}
            print(f"New card for: {title} (photo: {card.get('photo') or 'none'})")
    save_state(s)


def main(argv=None):
    """python bot.py COMMAND [ARGS]: see bot.py for the list."""
    import atexit
    atexit.register(_print_usage)
    argv = sys.argv if argv is None else argv
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "draft":
        mode = argv[2] if len(argv) > 2 else "news"  # draft [tips]
        link = os.environ.get("DRAFT_LINK", "").strip()
        if link:  # a draft from this article, like a link sent to the bot
            from .news import draft_from_link
            s = load_state()
            ok = draft_from_link(s, link, mode, os.environ.get("DRAFT_NOTE", "").strip())
            save_state(s)
            if not ok:
                sys.exit("No draft from that link")
        else:
            cmd_draft(mode)
    elif cmd == "approve":
        match = os.environ.get("PUBLISH_DRAFT", "").strip()
        if match == "buttons":  # send approvers a Publish button for every waiting draft
            from .approval import ask_to_tap_again
            ask_to_tap_again(load_state(), 0)
        elif match:  # publish this waiting draft (id or part of its link), then read taps as usual
            from .approval import cmd_publish
            cmd_publish(match)
        cmd_approve()
    elif cmd == "watch":  # diagnostic: does a tap arrive, and does anything else take it?
        from .watch import cmd_watch
        cmd_watch(int(os.environ.get("WATCH_MINUTES") or 12))
    elif cmd == "history":
        cmd_history(community=len(argv) > 2 and argv[2] == "community")
    elif cmd == "thisday":
        cmd_thisday()
    elif cmd == "digest":
        cmd_digest()
    elif cmd == "tick":
        cmd_tick()
    elif cmd == "move-photo":  # move-photo PAGE: a published long-read's opening photo below its first paragraph
        s = load_state()
        move_photo_down(argv[2], s)
    elif cmd == "refresh-preview":  # refresh-preview POST_LINK: the channel post's link preview fetched anew
        from .channels import ensure_photo, refresh_preview
        s = load_state()
        for post in argv[2].split():  # one or more links
            mid = post.rstrip("/").split("/")[-1]
            refresh_preview(mid, s)
            print(f"Post {mid}: {ensure_photo(mid, s) or 'not checked'}")
    elif cmd == "swap-photo":  # swap-photo PAGE IMAGE_URL CREDIT: a published long-read gets another photo
        from .channels import swap_photo
        swap_photo(argv[2], load_state(), argv[3], argv[4] if len(argv) > 4 else "")
    elif cmd == "rewrite":  # rewrite TELEGRAPH_PATH SOURCE  (SOURCE = URL or "wiki:Title")
        cmd_rewrite(argv[2], argv[3])
    elif cmd == "cards":  # sample Facebook cards: cards [FILE]
        cmd_cards(*argv[2:3])
    elif cmd == "compare":  # compare URL... : the same articles written with and without the editor's brief
        urls = os.environ.get("COMPARE_URLS", "").split() or argv[2:]
        cmd_compare(urls, os.environ.get("COMPARE_MODE", "news") or "news")
    elif cmd == "edit":  # edit POST_LINK (text in EDIT_TEXT, source link in EDIT_SOURCE)
        cmd_edit(argv[2] if len(argv) > 2 else "")
    elif cmd == "post":  # a draft from your own text (POST_TEXT, POST_SOURCE, POST_PHOTO)
        cmd_post()
    elif cmd == "recard":  # recard MATCH: redraw a waiting draft's Facebook card
        cmd_recard(argv[2] if len(argv) > 2 else "")
    elif cmd == "history-from":  # history-from SOURCE [thisday]
        cmd_history_from(argv[2], len(argv) > 3 and argv[3] == "thisday")
    elif cmd == "review":  # the monthly review now (normally on REVIEW_DAY)
        cmd_review(force=True)
    elif cmd == "research":  # an article on a topic (TOPIC), like a topic sent to the bot without a link
        topic = os.environ.get("TOPIC", "").strip() or " ".join(argv[2:])
        s = load_state()
        try:
            ok = research_topic(s, topic)
        except NotCovered as e:
            sys.exit(f"The sources found don't cover the topic: {e}")
        save_state(s)
        if not ok:
            sys.exit("Could not write the article")
    elif cmd == "reel":  # reel DRAFT_OR_LINK: a prototype Reel sent to the owner (not published)
        which = os.environ.get("REEL_FROM", "").strip() or (argv[2] if len(argv) > 2 else "")
        if which == "daily":  # the daily Reel now, from the most liked post of the last day, for approval
            from .reels import cmd_daily_reel
            cmd_daily_reel()
        else:
            from .reels import cmd_reel
            cmd_reel(which)
    elif cmd == "eval":  # eval [CASE_ID ...]: the evaluation set (evals/)
        cmd_eval(argv[2:])
    elif cmd == "stats":  # stats [DAYS]: production numbers into docs/RESULTS.md
        cmd_stats(int(argv[2]) if len(argv) > 2 else 30)
    elif cmd == "check":  # test the connections, posts nothing
        cmd_check()
    elif cmd == "merge-state":  # used by save_state.sh: merge-state BASE OURS (theirs = state.json)
        with open(argv[2], encoding="utf-8") as f:
            base = json.load(f)
        with open(argv[3], encoding="utf-8") as f:
            ours = json.load(f)
        save_state(merge_state(base, ours, load_state()))
    else:
        sys.exit("Usage: python bot.py tick|draft [tips]|digest|thisday|history [community]|history-from SOURCE [thisday]|"
                 "approve|research TOPIC|review|eval [ID]|stats [DAYS]|rewrite PAGE SOURCE|post|edit LINK|recard MATCH|cards [FILE]|check|merge-state BASE OURS")
