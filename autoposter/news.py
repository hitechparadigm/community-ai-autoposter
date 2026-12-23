"""News drafts (and the daily practical story) and the morning digest."""
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse
from datetime import timedelta

from community import config
from community.prompts import (COVERAGE_SEARCH_PROMPT, EDITOR_BRIEF_PROMPT, FEATURE_HEADLINE, HEADLINE_PROMPT, LEDE_FIX, MULTI_SOURCE_NOTE, DIGEST_PROMPT, DIGEST_SHORTLIST_PROMPT, EDIT_PROMPT, PICK_PROMPT, SHORTEN_TITLE,
                               TIPS_CHECK, TIPS_PICK_PROMPT, TIPS_WRITE_PROMPT, WRITE_PROMPT, REGION_FIELD)

from .core import alert, ADMIN_IDS, LOCAL, http, load_state, now, save_state, visible_length
from .sources import commons_image, fetch_article, fetch_news, outlet, outlet_name, page_title, split_queries
from .ai import TRACE, claude_search, Blocked, take_trace, SCHEMA_DIGEST, SCHEMA_IDS, SCHEMA_TIPS, SOURCE_REF, _json, ask_claude, claude_fetch, edit_ok, parse_picks, parse_post, polish, review_note, review_post, schema_post
from .cards import card_photo
from .channels import fb_footer, format_post, telegraph, telegraph_nodes
from .drafts import learn, matching_referral, send_draft


def _site_name(url):
    """A site's own name (og:site_name, e.g. "Winnipeg Today") for the source line; never a bare domain."""
    try:
        page = http(url, timeout=20).decode("utf-8", errors="replace")[:200000]
    except Exception:
        page = ""
    return outlet_name(url, page)


def more_coverage(it, article):
    """Other reports of the same event when one isn't enough: the story matters to the community, or the article
    is thin. Claude searches the web for them; the pages are read and joined with the main article as one
    numbered source text ([1] = the main one). Returns (source text, [(site, url), ...] of the extra pages)."""
    rule = getattr(config, "MORE_COVERAGE", {})
    if not rule or not (it.get("community") or len(article) < rule.get("min_chars", 3000)):
        return article, []
    from .research import _read_pages  # the explainers' page reader (bot's own reader, then Claude's web fetch)
    n = rule.get("max_extra", 2)
    text, results = claude_search(COVERAGE_SEARCH_PROMPT.format(
        title=it["title"], source=it["source"], url=it["url"], summary=it["summary"], n=n + 2), max_uses=4)
    skip = config.RESEARCH.get("skip_domains", ())
    main = urllib.parse.urlparse(it["url"]).path.rstrip("/")
    found = []
    for u in dict.fromkeys(u.rstrip(".,;") for u in re.findall(r"https?://[^\s)\]>]+", text)):
        parts = urllib.parse.urlparse(u)
        if parts.path.rstrip("/") == main or any(d in parts.netloc for d in skip):
            continue
        found.append({"url": u, "title": "", "summary": "", "source": outlet_name(u)})
    extra = [(_site_name(url), url, txt) for site, url, txt in _read_pages(found, n) if len(txt) >= 600][:n]
    if not extra:
        print("More coverage: nothing usable found")
        return article, []
    print("More coverage: " + ", ".join(url for _, url, _ in extra))
    TRACE["extra_sources"] = len(extra)
    sources = [(it["source"], it["url"], article)] + extra
    joined = "\n\n".join(f"[{i}] {name} — {url}\n{txt}" for i, (name, url, txt) in enumerate(sources, 1))
    return joined, [(site, url) for site, url, _ in extra]


SCHEMA_BRIEF = {"type": "object", "properties": {
    "key_idea": {"type": "string"}, "angle": {"type": "string"}, "lede": {"type": "string"},
    "outline": {"type": "array", "items": {"type": "string"}}, "quote": {"type": "string"},
    "next": {"type": "string"}, "leave_out": {"type": "string"}, "length": {"type": "string", "enum": ["short", "full"]},
    "format": {"type": "string", "enum": ["report", "feature"]}, "other_side": {"type": "string"},
    "open_questions": {"type": "array", "items": {"type": "string"}}},
    "required": ["key_idea", "lede", "outline", "length"]}


def editor_brief(it, source, mode="news", idea=""):
    """The desk editor's decision before anyone writes: what the story is (key idea), why it matters to our readers
    (or that it doesn't, honestly), the opening, the order, the quote, what's next, what to leave out, how long.
    The writer, the headline editor and the reviewer all work from it, so the post tells one clear story instead
    of a careful retelling of the article. {} if Claude's answer is unusable (the writer then works as before)."""
    note = ("This is a 'Варто знати' post: a real story readers learn from, then practical steps (the steps are "
            "written separately; the outline is the story).") if mode == "tips" else ""
    if idea:
        note += f" The approver asked: {idea}"
    b = _json(ask_claude(EDITOR_BRIEF_PROMPT.format(title=it["title"], mode_note=note), source=source,
                         schema=SCHEMA_BRIEF), "{", "}") or {}
    if not (b.get("key_idea") and b.get("outline")):
        print("Editor's brief: unusable; writing without it")
        return {}
    TRACE["key_idea"] = b["key_idea"][:200]
    print(f"Editor's brief: {b['key_idea']} | angle: {b.get('angle') or '-'} | {b.get('length')}")
    return b


def brief_text(b):
    """The brief as the writer and the reviewer read it."""
    if not b:
        return ""
    lines = [f"Key idea: {b['key_idea']}", f"Angle for our readers: {b.get('angle') or '(none: just tell the story)'}",
             f"Lede: {b.get('lede', '')}", "Outline:"] + [f"  {i}. {x}" for i, x in enumerate(b["outline"], 1)]
    for k, label in (("quote", "Quote"), ("next", "What's next"), ("leave_out", "Leave out")):
        if b.get(k):
            lines.append(f"{label}: {b[k]}")
    lines.append(f"Length: {b.get('length', 'short')}")
    lines.append(f"Format: {b.get('format', 'report')}")
    if b.get("format") == "feature":
        lines.append(f"Other side: {b.get('other_side') or '(what the article gives)'}")
        lines += ["Open questions:"] + [f"  - {q}" for q in b.get("open_questions") or []]
    return "\n\nEDITOR'S BRIEF (write to it):\n" + "\n".join(lines)


SCHEMA_HEADLINE = {"type": "object", "properties": {
    "key_idea": {"type": "string"}, "candidates": {"type": "array", "items": {"type": "string"}},
    "best": {"type": "string"}}, "required": ["key_idea", "candidates", "best"]}


def headline(post, original, source, key_idea="", feature=False, notes=""):
    """The headline, written once the post is final, from the Ukrainian text alone: Claude names the main news, writes
    three natural headlines and keeps the one that sounds best aloud. Returns "" if the answer is unusable."""
    notes = (f"\n\nThe reviewer found these problems with the current headline or opening; the new headline must "
             f"solve them:\n{notes}") if notes else ""
    # from the finished Ukrainian post alone: with the English article and headline in view, headlines came out as
    # translations of the original
    prompt = HEADLINE_PROMPT.format(notes=notes, post=post["body"])
    if feature:  # featured long stories may lead with the people, the stakes or a quote
        prompt += "\n\n" + FEATURE_HEADLINE
    r = _json(ask_claude(prompt, schema=SCHEMA_HEADLINE, model=getattr(config, "LANGUAGE_MODEL", "")), "{", "}") or {}
    best = str(r.get("best", "")).strip().strip('"').strip()  # «quotes» may be part of the headline
    print(f"Headline: key idea: {str(r.get('key_idea', ''))[:160]} -> {best}")
    limit = (getattr(config, "TITLE_MAX_WORDS", 12) or 12) + (2 if feature else 0)
    return best if best and len(best.split()) <= limit + 3 and "\n" not in best else ""


def write_news(it, article, mode="news", idea=""):
    """Write, copy-edit and review one news (or "Варто знати") post from a story and its article text.
    Returns {"title", "body", "emoji", "photo_query", "problems"} (problems: what the reviewer still found),
    or None if Claude couldn't write it. Used for drafts and by the evaluation set (evals/)."""
    tips = mode == "tips"
    src_text = article or "(not available)"
    write_prompt = TIPS_WRITE_PROMPT if tips else WRITE_PROMPT
    summary = it["summary"] + (f"\nEDITOR'S REQUEST (follow it): {idea}" if idea else "")
    places = [r for r in getattr(config, "REGIONS", {}) if r not in config.COMMUNITY_REGIONS]
    where = REGION_FIELD.format(regions=", ".join(f'"{r}"' for r in places)) if places else ""
    reports = len(re.findall(r"(?m)^\[\d+\] \S", src_text)) if src_text.startswith("[1] ") else 1
    many = MULTI_SOURCE_NOTE.format(n=reports) if reports > 1 else ""
    use_brief = getattr(config, "EDITOR_BRIEF", True) and os.environ.get("NO_BRIEF") != "1"  # off: for comparisons
    brief = editor_brief(it, src_text, mode, idea) if article and use_brief else {}
    post = parse_post(ask_claude(write_prompt.format(
        source=it["source"], title=it["title"], summary=summary, article=SOURCE_REF) + many + where + brief_text(brief),
        source=src_text,
        schema=schema_post(("title", "body"), ("image_query", "emoji", "tips", "region", "hashtags"))))
    if not post:
        print(f"Could not write post for: {it['title']}")
        return None
    photo_query = (post.pop("image_query", "") or "").strip()  # for the Facebook card
    region = (post.pop("region", "") or "").strip()  # where the story is about (the feed's region can differ)
    if region not in places:
        region = it["region"]
    emoji = (post.pop("emoji", "") or "").strip()[:4]  # shown before the headline
    tags = " ".join(w for w in str(post.pop("hashtags", "") or "").replace(",", " ").split()
                    if re.fullmatch(r"#\w{2,40}", w))[:200]  # at the end of the post, Telegram and Facebook
    advice = (post.pop("tips", "") or "").strip() if tips else ""  # general advice, checked on its own
    edited = parse_post(ask_claude(EDIT_PROMPT.format(
        draft=json.dumps(post, ensure_ascii=False), title=it["title"],
        summary=it["summary"], article=SOURCE_REF), source=src_text, schema=schema_post(("title", "body"))))
    if edit_ok(post, edited):
        post = edited
    else:
        print("Copy edit failed; using the first draft")
    # the editor gave the headline word for word («заголовок: «…»»): it is kept as written
    m = re.search(r"(?i)(?:заголов\w*|headline|title)\W{0,3}«([^»]{8,200})»", idea or "")
    forced = m.group(1).strip() if m else ""
    # a featured long story (the desk editor's choice, or long enough for Instant View) gets a stronger headline
    feature = brief.get("format") == "feature" or len(post.get("body", "")) > getattr(config, "LONG_POST_CHARS", 10**6)
    better = forced or headline(post, it["title"], src_text, brief.get("key_idea", ""), feature)  # written last
    if better:
        post["title"] = better
    limit = getattr(config, "TITLE_MAX_WORDS", 0)
    if limit and feature:
        limit += 2
    if limit and len(post["title"].split()) > limit:  # the writers sometimes run long: one short call to fix it
        short = ask_claude(SHORTEN_TITLE.format(words=limit, title=post["title"]),
                           model=getattr(config, "LANGUAGE_MODEL", "")).strip().strip("«»\"")
        if short and len(short.split()) <= limit:
            post["title"] = short
    note = (f"\n\nThe desk editor's key idea for this story: {brief['key_idea']}. The body must tell it; the headline "
            "needs only the main fact.") if brief else ""
    if feature:
        note += "\nThis is a featured long story: its headline follows FEATURE_HEADLINE:\n" + FEATURE_HEADLINE
    if brief.get("format") == "feature":
        note += ("\nThis is a feature: the open questions («Відкриті питання») are allowed when they follow from the "
                 "article, as long as they contain no invented facts; it must give no verdict or opinion of its own.")
    post, problems = review_post(post, ("title", "body"), article or it["summary"], it["title"], note=note)
    about_top = [p for p in problems if re.search(r"(?i)заголов|headline|вступ|перш\w* абзац|lede|opening", p)]
    if about_top:  # the reviewer says the headline or opening misses the story: act on it rather than just flag it
        problems = [p for p in problems if p not in about_top]
        fixed = ask_claude(LEDE_FIX.format(problems="\n".join(about_top), key_idea=brief.get("key_idea", ""),
                                           draft=json.dumps(post, ensure_ascii=False)), source=src_text,
                           schema=schema_post(("title", "body")))
        fixed = parse_post(fixed)
        if fixed and edit_ok(post, fixed):
            post["body"] = fixed["body"]
        better = forced or headline(post, it["title"], src_text, brief.get("key_idea", ""), feature,
                                    "\n".join(about_top))
        if better:
            post["title"] = better
        again = review_post(post, ("title", "body"), article or it["summary"], it["title"], note=note)
        post, problems = again[0], problems + [p for p in again[1] if p not in problems]
    if forced:  # the editor's own headline survives the review fixes
        post["title"] = forced
    elif limit and len(post["title"].split()) > limit:  # a fix can lengthen the headline again
        short = ask_claude(SHORTEN_TITLE.format(words=limit, title=post["title"]),
                           model=getattr(config, "LANGUAGE_MODEL", "")).strip().strip("«»\"")
        if short and len(short.split()) <= limit:
            post["title"] = short
    if article:  # last: the Ukrainian read on its own
        post = polish(post, ("body",) if forced else ("title", "body"), FEATURE_HEADLINE if feature else "")
    if advice:  # general advice, not from the article: checked separately for accuracy and invented details
        checked = _json(ask_claude(TIPS_CHECK.format(story=post["body"], tips=advice), source=src_text,
                                   schema=SCHEMA_TIPS), "{", "}") or {}  # with the article: its own specifics stay
        if str(checked.get("tips", "")).count("•") >= 2:
            advice = checked["tips"].strip()
        post["body"] += f"\n\n{config.LABELS['tips_what_to_do']}\n{advice}"
    return {"title": post["title"], "body": post["body"], "emoji": emoji, "photo_query": photo_query,
            "region": region, "problems": problems, "hashtags": tags}


def read_article(url, min_chars=600):
    """The article's text: the bot's own reader first, then Claude's web fetch tool (for sites that refuse
    scripts or load slowly). "" if neither gets enough text to write a post from."""
    text, how = fetch_article(url, 14000), "site"  # the whole article: a long story cut at 6000 loses its end
    if len(text) < min_chars:
        text, how = claude_fetch([url], max_chars=14000).get(url, "") or text, "claude_fetch"
    TRACE.update(source=url, read=how, source_chars=len(text))
    return text if len(text) >= min_chars else ""


def draft_from_link(s, url, mode="news", note=""):
    """A draft from an article link (sent to the bot, or Actions → Draft posts → link). note: the editor's words."""
    title = page_title(url)
    it = {"url": url, "title": title or note or url, "summary": "", "source": outlet_name(url), "region": "Canada",
          "published": now(),
          "community": any(w.lower() in f"{note} {url} {title}".lower() for w in config.COMMUNITY_WORDS)}
    s["seen"][url] = now().isoformat()
    return _draft_item(s, it, now().isoformat(), mode, idea=note)


def _draft_item(s, it, stamp, mode="news", idea=""):
    """Write one news (or "Варто знати") draft and send it to the approvers. idea: an approver's note to follow."""
    tips = mode == "tips"
    article = read_article(it["url"])
    if not article:  # a post written from the headline alone misses the story and invites invented details
        print(f"Skipped (the article can't be read): {it['title']}")
        return False
    article, extra = more_coverage(it, article)
    try:
        post = write_news(it, article, mode, idea)
    except Blocked as e:  # the reviewer still finds a blocker after fixing: don't send it, tell the owner
        print(f"Held back (blocker): {it['title']}: {e}")
        learn(s, "held", None, it["title"], reason=str(e)[:300], trace=take_trace())
        alert(f"Чернетку не надіслано (перевірка не пропустила): {it['title']}\n{e}\n{it['url']}",
              key=f"blocked {it['url']}")
        return False
    if not post:
        return False
    emoji, photo_query, problems = post["emoji"], post["photo_query"], post["problems"]
    header = config.LABELS["tips_header"] if tips else ""
    text = format_post(f"{emoji} {post['title']}".strip(), post["body"], it["source"], it["url"], header=header,
                       also=extra, hashtags=post.get("hashtags", ""))
    ref = matching_referral(s, post)
    if ref:
        text += f'\n\n<a href="{html.escape(ref[1], quote=True)}">{html.escape(ref[0], quote=False)}</a>'
    where = post.get("region") or it["region"]
    region, fallback = getattr(config, "REGIONS", {}).get(where, (where, ""))
    community = it.get("community")
    card = {"kind": "community" if community else "news", "title": post["title"],
            "tag": (re.sub(r"^\W+", "", config.LABELS["tips_header"]).strip() if tips
                    else config.CARD.get("community_tag", region) if community else region),
            "queries": [*split_queries(photo_query), fallback],
            # who may be in the photo: the post, plus the outlet's own headline and summary, which give names in
            # Latin letters (posts no longer do for well-known people)
            "story": "\n".join((post["title"], post["body"], it["title"], it.get("summary", "")))}
    limit = getattr(config, "LONG_POST_CHARS", 0)
    if limit and len(post["body"]) > limit and not ref:  # long: a teaser here, the whole story in Instant View
        sent = _send_long_news(s, it, post, extra, card, stamp, mode, problems, header)
        if sent is not None:
            if sent:
                print(f"Draft sent (Instant View): {it['title']}")
            return sent
    if not send_draft(s, it["url"], text, stamp, note=review_note(problems), card=card, kind=mode):
        return False
    if ref:
        s["pending"][hashlib.sha1(it["url"].encode()).hexdigest()[:10]]["referral"] = True
    print(f"Draft sent: {it['title']}")
    return True


def _send_long_news(s, it, post, extra, card, stamp, mode, problems, header=""):
    """A long news post (over LONG_POST_CHARS): the whole story on a Telegraph page (Instant View), and in the
    channel a teaser (the opening paragraph) with "Read more" and the sources; Facebook gets the whole text.
    Returns True/False (sent or not), or None if Telegraph failed (the caller then sends a normal post)."""
    from .cards import pick_card_photo
    card.setdefault("avoid", s.get("card_photos", [])[-config.CARD_PHOTO_MEMORY:])
    card.setdefault("story", f"{post['title']}\n{post['body']}")  # to check people in photos
    pick_card_photo(card)  # the photo for the page; the card then uses the same one
    sources = [(it["source"], it["url"])] + list(extra)
    try:
        page = telegraph("createPage", s, title=f"{post['emoji']} {post['title']}".strip()[:256],
                         author_name=config.TELEGRAPH_AUTHOR, author_url=config.TELEGRAPH_AUTHOR_URL,
                         content=json.dumps(telegraph_nodes(post["body"], card.get("photo", ""), "Wikimedia Commons",
                                                            it["source"], it["url"],
                                                            sources=sources if extra else None), ensure_ascii=False))
    except Exception as e:
        print(f"Telegraph error, sending a normal post instead: {e}")
        return None
    e = html.escape
    teaser = re.split(r"\n\s*\n", post["body"].strip())[0]
    links = ", ".join(f'<a href="{e(u, quote=True)}">{e(n)}</a>' for n, u in sources)
    top = f"{e(header, quote=False)}\n\n" if header else ""
    headline = f"{post['emoji']} {post['title']}".strip()
    text = (f"{top}<b>{e(headline, quote=False)}</b>\n\n"
            f"{e(teaser, quote=False)}\n\n📖 <b><a href=\"{e(page['url'], quote=True)}\">{e(config.LABELS['read_more'])} →</a></b>"
            f"\n\n🔗 {e(config.LABELS['source'])}: {links}"
            + (f"\n\n{e(post['hashtags'], quote=False)}" if post.get("hashtags") else ""))
    fb = fb_footer(f"{post['emoji']} {post['title']}".strip() + f"\n\n{post['body']}\n\n"
                   f"{config.LABELS['source']}: " + ", ".join(n for n, _ in sources)
                   + (f"\n\n{post['hashtags']}" if post.get("hashtags") else ""))
    print(f"Telegraph page: {page['url']}")
    ok = send_draft(s, it["url"], text, stamp, preview_url=page["url"], note=review_note(problems), card=card,
                    kind=mode, fb=fb)
    if ok:
        s["pending"][hashlib.sha1(it["url"].encode()).hexdigest()[:10]]["telegraph_path"] = page["path"]
    return ok


def cmd_draft(mode="news"):
    """News drafts. mode="tips": the daily practical story (consumer and family matters) with what to do."""
    tips = mode == "tips"
    if not ADMIN_IDS:
        sys.exit("TELEGRAM_ADMIN_ID is not set")
    s = load_state()
    week_ago = (now() - timedelta(days=7)).isoformat()
    s["seen"] = {u: t for u, t in s["seen"].items() if t > week_ago}

    items = fetch_news(s["seen"])
    print(f"{len(items)} new items")
    if not items:
        save_state(s)
        return

    listing = "\n".join(
        f"[{i}] {'[UKRAINIAN COMMUNITY] ' if it.get('community') else ''}({it['region']}, {it['source']}) "
        f"{it['title']} — {it['summary'][:120]}" for i, it in enumerate(items))
    pick_prompt = TIPS_PICK_PROMPT if tips else PICK_PROMPT
    covered = recent_stories(s)
    if covered:  # another outlet's article about a story we already drafted is not a new story
        listing += ("\n\nALREADY COVERED in the last days (never pick another item about these stories unless it "
                    "reports a major new development):\n" + "\n".join(f"- {c}" for c in covered))
    # a couple of spare picks, in case an article can't be read
    picks = parse_picks(ask_claude(pick_prompt.format(n=config.DRAFTS_PER_RUN + 2, items=listing),
                                   schema=SCHEMA_IDS, fast=True))
    print(f"Claude picked {picks}")

    stamp = now().isoformat()
    for it in items:  # don't offer the same stories again next run
        s["seen"][it["url"]] = stamp

    sent = 0
    for i in picks:
        if sent >= config.DRAFTS_PER_RUN:
            break
        if 0 <= i < len(items) and _draft_item(s, items[i], stamp, mode):
            sent += 1
    save_state(s)


def recent_stories(s, days=3):
    """Titles of the stories drafted in the last few days (waiting, published, skipped or held), so the picker
    doesn't offer the same event again from another outlet (the Moncton festival came twice)."""
    since = (now() - timedelta(days=days)).isoformat()
    titles = [e.get("title", "") for e in s.get("learn", [])
              if e.get("t", "") >= since and e.get("event") in ("published", "skipped", "held")]
    titles += [(d.get("card_spec") or {}).get("title", "") for d in s.get("pending", {}).values()
               if d.get("created", "") >= since]
    return list(dict.fromkeys(t for t in titles if t))[-40:]


def _digest_ids(digest, items):
    """The item ids the digest draft uses (the copy editor only needs those stories, not all of them)."""
    ids = set()
    for part in ("national", "community", "today"):
        ids |= {e.get("id") for e in digest.get(part, []) if isinstance(e, dict)}
    for reg in digest.get("regions", []):
        ids |= {e.get("id") for e in reg.get("items", []) if isinstance(e, dict)}
    return sorted(i for i in ids if isinstance(i, int) and 0 <= i < len(items))


def card_line(entry, limit=110):
    """A digest item for the picture card as a complete sentence: Claude's short version, else the item's first
    sentence if it fits, else the text cut at a word (with "…") as a last resort."""
    for h in (entry.get("short", ""), re.split(r"(?<=[.!?])\s+", entry.get("text", ""))[0]):
        h = re.sub(r"[\[\]]", "", h or "").strip()
        if h and len(h) <= limit:
            return h
    h = re.sub(r"[\[\]]", "", entry.get("text", "")).strip()
    return h if len(h) <= limit else h[:limit - 3].rsplit(" ", 1)[0] + "…"


def _shortlist(items):
    """Cut the day's items to the DIGEST_SHORTLIST most relevant, chosen by the cheaper FAST_MODEL from headlines
    only, so the digest writer (MODEL) reads a short list instead of every headline. Keeps the original order."""
    n = getattr(config, "DIGEST_SHORTLIST", 0)
    if not n or len(items) <= n:
        return items
    listing = "\n".join(f"[{i}] {'[UKRAINIAN COMMUNITY] ' if it.get('community') else ''}({it['region']}) "
                        f"{it['title']}" for i, it in enumerate(items))
    keep = set(parse_picks(ask_claude(DIGEST_SHORTLIST_PROMPT.format(n=n, items=listing), schema=SCHEMA_IDS,
                                      fast=True)))
    keep |= {i for i, it in enumerate(items) if it.get("community")}  # community news always goes through
    short = [it for i, it in enumerate(items) if i in keep]
    print(f"Shortlist: {len(short)} of {len(items)} items for the digest")
    return short if len(short) >= 20 else items  # a failed shortlist: use everything


def _polish_digest(digest):
    """The language pass over every line of the digest at once; a line keeps its [link phrase] or stays as it was."""
    entries = [en for en in [*digest.get("national", []), *(i for r in digest.get("regions", []) for i in r.get("items", [])),
                             *(digest.get("community") or []), *(digest.get("today") or [])] if isinstance(en, dict)]
    flat = {f"{name}{i}": en[name] for i, en in enumerate(entries) for name in ("text", "short") if en.get(name)}
    new = polish(flat, tuple(flat), extra="Це ранковий дайджест: кожне поле — окрема новина в 1-2 реченнях (short — одне "
                 "речення до 80 знаків). Рівно одна фраза в [квадратних дужках] у кожному полі text.")
    for i, en in enumerate(entries):
        t = new.get(f"text{i}", "")
        if len(re.findall(r"\[[^\]]+\]", t)) == 1:
            en["text"] = t
        if 0 < len(new.get(f"short{i}", "")) <= 90:
            en["short"] = new[f"short{i}"]
    return digest


def cmd_digest():
    """The morning digest: everything the feeds published since yesterday, grouped by Claude into national
    news, a few rotating regions, the community and today's events; each item links to its outlet."""
    if not ADMIN_IDS:
        sys.exit("TELEGRAM_ADMIN_ID is not set")
    s = load_state()
    s.setdefault("digest_regions", {})
    d = now().astimezone(LOCAL)
    # Everything the feeds published since yesterday 00:00 local time (straight from the outlets' feeds, not
    # from the channel), all items per feed, so a busy evening can't push yesterday's main stories out
    since = d.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
    hours = (now() - since).total_seconds() / 3600
    items = [it for it in fetch_news({}, max_age_hours=hours, limit=config.DIGEST_MAX_ITEMS, per_feed=100)
             if it["region"] not in config.DIGEST_EXCLUDE_REGIONS]
    print(f"{len(items)} items for the digest")
    if len(items) < 5:
        return save_state(s)
    items = _shortlist(items)
    recent = sorted(s["digest_regions"], key=lambda r: s["digest_regions"][r], reverse=True)[:6]
    listing = "\n".join(
        f"[{i}] {'[UKRAINIAN COMMUNITY] ' if it.get('community') else ''}({it['region']}, {it['source']}, "
        f"{it['published'].astimezone(LOCAL).strftime('%a %b %d %H:%M') if it['published'] else '?'}) "
        f"{it['title']} — {it['summary'][:120]}" for i, it in enumerate(items))
    prompt = DIGEST_PROMPT.format(national=config.DIGEST_NATIONAL, regions=config.DIGEST_REGIONS,
                                  recent=", ".join(recent) or "none", items=listing, today=f"{d:%A, %B %d, %Y}")
    digest = _json(ask_claude(prompt, schema=SCHEMA_DIGEST), "{", "}")
    if not isinstance(digest, dict) or not digest.get("national"):
        sys.exit("Could not write the digest")
    edited = _json(ask_claude(EDIT_PROMPT.format(
        draft=json.dumps(digest, ensure_ascii=False), title="Daily news digest", summary="",
        article="\n".join(f"[{i}] {items[i]['title']} — {items[i]['summary']}" for i in _digest_ids(digest, items))),
        schema=SCHEMA_DIGEST), "{", "}")
    if isinstance(edited, dict) and edited.get("national"):
        digest = edited
    digest = _polish_digest(digest)

    e = html.escape

    used = {}  # line -> outlet

    def line(entry):
        """One digest item as a bullet whose [key phrase] links to the outlet's article."""
        try:
            it = items[int(entry["id"])]
        except (KeyError, ValueError, IndexError, TypeError):
            return ""
        text = entry.get("text", "")
        link = f'<a href="{e(it["url"], quote=True)}">'
        m = re.search(r"\[([^\]]+)\]", text)
        if not m:  # no marked phrase: link the first few words
            m = re.match(r"\s*((?:\S+\s+){0,3}\S+)", text)
        if not m:
            return ""
        before, phrase, after = text[:m.start()], m.group(1), text[m.end():].replace("[", "").replace("]", "")
        result = f"• {e(before, quote=False)}{link}{e(phrase, quote=False)}</a>{e(after, quote=False)}"
        used[result] = outlet(it["source"])
        return result

    y = d - timedelta(days=1)
    national = [l for l in map(line, digest["national"]) if l]
    regions = []
    for reg in digest.get("regions", []):
        lines = [l for l in map(line, reg.get("items", [])) if l]
        if lines:
            regions.append([reg, lines])
    community_lines = [l for l in map(line, digest.get("community") or []) if l]
    today_lines = [l for l in map(line, digest.get("today") or []) if l]

    def build():
        """Assemble the digest text from the current lists (rebuilt while trimming to Telegram's length limit)."""
        parts = [f"🗞 <b>{config.LABELS['digest_title']} · {y.day} {config.MONTHS[y.month - 1]}</b>", "",
                 f"<b>{config.LABELS['digest_national']}</b>"] + national
        for reg, lines in regions:
            parts += ["", f"📍 <b>{e(reg.get('region', ''), quote=False)}</b>"] + lines
        if community_lines:
            parts += ["", f"<b>{config.LABELS['digest_community']}</b>"] + community_lines
        if today_lines:
            parts += ["", f"📌 <b>{config.LABELS['digest_today']}, {d.day} {config.MONTHS[d.month - 1]}</b>"] + today_lines
        kept = national + [l for _, ls in regions for l in ls] + community_lines + today_lines
        outlets = list(dict.fromkeys(used[l] for l in kept if l in used))
        parts += ["", f"<i>{config.LABELS['digest_sources']}: {e(', '.join(outlets), quote=False)}</i>",
                  f"<a href=\"{config.TELEGRAPH_AUTHOR_URL}\">{e(config.TELEGRAPH_AUTHOR, quote=False)}</a>"]
        if referral:
            parts += ["", referral]
        return "\n".join(parts)

    refs = getattr(config, "REFERRALS", [])
    referral = ""
    if refs:  # one referral link per digest, rotating
        label, link = refs[s.get("ref_index", 0) % len(refs)][:2]
        s["ref_index"] = s.get("ref_index", 0) + 1
        referral = f"<a href=\"{e(link, quote=True)}\">{e(label, quote=False)}</a>"
        if config.REFERRAL_DISCLOSURE:
            referral += f"\n<i>{e(config.REFERRAL_DISCLOSURE, quote=False)}</i>"

    # Telegram counts only the visible text (max 4096). If too long, drop regional items from the end,
    # then whole regions, then extra national items - never the ending (sources, channel, referral).
    while visible_length(build()) > 4000:
        if regions and len(regions[-1][1]) > 1:
            regions[-1][1].pop()
        elif regions:
            regions.pop()
        elif len(national) > 3:
            national.pop()
        elif today_lines:
            today_lines.pop()
        elif community_lines:
            community_lines.pop()
        else:
            break
    text = build()
    for reg, _ in regions:
        s["digest_regions"][reg.get("region_en") or reg.get("region", "")] = d.strftime("%Y-%m-%d")
    try:
        top = items[int(digest["national"][0]["id"])]["url"]
    except (KeyError, ValueError, IndexError, TypeError):
        top = ""
    key = f"digest:{d:%Y-%m-%d}"
    n = config.CARD.get("digest_items", 4)
    card = {"kind": "digest", "title": config.LABELS["digest_title"], "tag": f"{y.day} {config.MONTHS[y.month - 1]}",
            "items": [h for h in map(card_line, digest["national"][:n]) if h]}
    if send_draft(s, key, text, now().isoformat(), preview_url=top, kind="digest", card=card):
        print("Digest draft sent")
    save_state(s)
