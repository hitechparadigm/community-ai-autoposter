"""Publishing destinations: Telegraph long-reads and the Facebook Page; Telegram post formatting."""
import html
import json
import re
import time
import urllib.parse
import urllib.request

from community import config

from .core import FB_PAGE_ID, FB_TOKEN, TELEGRAPH_TOKEN, TG_TOKEN, http, post_multipart, tg, visible_length

FB_API_VERSION = "v21.0"


def format_post(title, body, source, url, header="", also=(), hashtags=""):
    """A Telegram post (HTML): optional header line, bold headline, body, then the source link (and the other
    reports the post also used: [(site, url), ...])."""
    e = html.escape
    top = f"{e(header, quote=False)}\n\n" if header else ""
    more = "".join(f", <a href=\"{e(u, quote=True)}\">{e(n)}</a>" for n, u in also)
    return (f"{top}<b>{e(title, quote=False)}</b>\n\n{e(body, quote=False)}\n\n"
            f"🔗 {e(config.LABELS['source'])}: <a href=\"{e(url, quote=True)}\">{e(source)}</a>{more}"
            + (f"\n\n{e(hashtags, quote=False)}" if hashtags else ""))


def buttons(did):
    """The ✅ Publish / ❌ Skip buttons under a draft; the button data carries the draft id."""
    return {"inline_keyboard": [[
        {"text": "✅ Publish", "callback_data": f"pub:{did}"},
        {"text": "❌ Skip", "callback_data": f"skip:{did}"},
    ]]}


def preview(url):
    """Telegram link-preview options: a large preview of this page."""
    return {"url": url, "prefer_large_media": True}


_telegraph_session = {}


def telegraph(method, s, **params):
    """Call the Telegraph API (telegra.ph) with the account key from the TELEGRAPH_TOKEN secret.
    The key is never written to state.json (the repository may be public)."""
    if method not in ("createAccount", "revokeAccessToken"):
        token = TELEGRAPH_TOKEN or _telegraph_session.get("token")
        if not token:  # no secret yet: use a temporary account for this run
            print("TELEGRAPH_TOKEN is not set: using a temporary Telegraph account")
            acc = telegraph("createAccount", s, short_name=config.BOT_NAME[:32], author_name=config.TELEGRAPH_AUTHOR,
                            author_url=config.TELEGRAPH_AUTHOR_URL)
            token = _telegraph_session["token"] = acc["access_token"]
        params["access_token"] = token
    resp = json.loads(http(f"https://api.telegra.ph/{method}", params))
    if not resp.get("ok"):
        raise RuntimeError(f"Telegraph {method} failed: {resp.get('error')}")
    return resp["result"]


def telegraph_nodes(body, image, image_credit, source_name, url, sources=None):
    """Turn the article text into Telegraph content: photo, paragraphs, subheadings, source.
    sources: [(name, url), ...] for an article written from several sources (listed at the end instead)."""
    nodes = []
    caption = [f"{config.LABELS['photo']}: {image_credit}"]
    if image_credit == "Wikimedia Commons" and "wikimedia.org" in (image or ""):
        from .sources import commons_credit  # the author and licence, as CC BY / CC BY-SA ask to be credited
        info = commons_credit(image)
        caption = [f"{config.LABELS['photo']}: {info['who']}"]
        if info["page"]:
            caption += [" (", {"tag": "a", "attrs": {"href": info["page"]}, "children": ["Wikimedia Commons"]}, ")"]
    figure = {"tag": "figure", "children": [{"tag": "img", "attrs": {"src": image}},
                                            {"tag": "figcaption", "children": caption}]}
    for block in re.split(r"\n\s*\n", body.strip()):
        block = block.strip()
        if block.startswith("#"):
            nodes.append({"tag": "h4", "children": [block.lstrip("# ").strip()]})
        elif block:
            nodes.append({"tag": "p", "children": [block]})
        if image and len(nodes) == 1 and nodes[0]["tag"] == "p":
            # the photo goes after the first paragraph: as the article's first block, Telegram's Instant View
            # would show it as a cover cropped to a wide strip (a portrait loses its top and bottom)
            nodes.append(figure)
    if image and figure not in nodes:  # no opening paragraph (e.g. a subheading first): photo at the top
        nodes.insert(0, figure)
    nodes.append({"tag": "hr"})
    if sources:
        nodes.append({"tag": "p", "children": [config.LABELS["sources"] + ":"]})
        nodes.append({"tag": "ol", "children": [{"tag": "li", "children": [
            {"tag": "a", "attrs": {"href": u}, "children": [n]}]} for n, u in sources]})
    else:
        nodes.append({"tag": "p", "children": [config.LABELS["source"] + ": ", {"tag": "a", "attrs": {"href": url}, "children": [source_name]}]})
    nodes.append({"tag": "p", "children": [{"tag": "a", "attrs": {"href": config.TELEGRAPH_AUTHOR_URL},
                                            "children": [config.TELEGRAPH_AUTHOR]}]})
    return nodes


def fb_long(header, post, source_name):
    """The whole long-read as one Facebook post (Facebook readers may not open Telegram or Telegraph)."""
    body = re.sub(r"^##\s*(.+)$", lambda m: "▪️ " + m.group(1).strip().upper(), post["body"], flags=re.M)
    text = f"{header}\n\n{post['title'].upper()}\n\n{post['teaser']}\n\n{body}\n\n{config.LABELS['source']}: {source_name}"
    return fb_footer(text)


def retire_telegraph(d, s):
    """A long-read that won't be published: replace its Telegraph page with a short notice."""
    if not d.get("telegraph_path"):
        return
    try:
        telegraph("editPage", s, path=d["telegraph_path"], title=config.LABELS["unpublished"],
                  content=json.dumps([{"tag": "p", "children": [config.LABELS["unpublished"] + "."]}],
                                     ensure_ascii=False))
    except Exception as e:
        print(f"Could not retire Telegraph page: {e}")


def fb_footer(text):
    """Add the FB_FOOTER line (the invitation to the Telegram channel) to a Facebook text."""
    footer = getattr(config, "FB_FOOTER", "")
    return f"{text}\n\n{footer}" if footer else text


def fb_text(text):
    """Telegram HTML -> plain text for Facebook: links keep only their words (see FB_COMMENT for why),
    the channel signature and referral lines are dropped, and the FB_FOOTER line is added."""
    text = re.sub(r'<a href="[^"]*">&#8203;</a>', "", text)  # invisible image link
    drop = [config.TELEGRAPH_AUTHOR_URL]  # the digest's channel signature line
    if not getattr(config, "FB_REFERRALS", False):
        drop += [r[1] for r in getattr(config, "REFERRALS", [])]
    text = "\n".join(l for l in text.split("\n") if not any(f'href="{html.escape(u, quote=True)}"' in l for u in drop))
    text = re.sub(r'\n*📖 <b><a href="[^"]+">[^<]*</a></b>', "", text)  # "read more" (it goes in the comment)
    text = re.sub(r'<a href="[^"]+">(.*?)</a>', lambda m: re.sub(r"<[^>]+>", "", m.group(1)), text, flags=re.S)
    text = html.unescape(re.sub(r"</?(b|i|u|s)>", "", text))
    return fb_footer(re.sub(r"\n{3,}", "\n\n", text).strip())


def fb_comment(d):
    """The first comment: the clickable links Facebook allows (the channel, a Telegraph long-read)."""
    parts = []
    if d.get("lp", {}).get("url", "").startswith("https://telegra.ph/") and getattr(config, "FB_COMMENT_READ_MORE", ""):
        parts.append(config.FB_COMMENT_READ_MORE.format(url=d["lp"]["url"]))
    if getattr(config, "FB_COMMENT", ""):
        parts.append(config.FB_COMMENT)
    card = d.get("card_spec") or {}
    if card.get("credit_page"):  # photo credit with a link to the photo's licence page
        parts.append(f"📷 {config.LABELS['photo']}: {card.get('credit', 'Wikimedia Commons')} — {card['credit_page']}")
    return "\n\n".join(parts)


# A web address written as plain text ("winnipegtoday.com", "www.cbc.ca/news"): Facebook makes it a link
DOMAIN = re.compile(r"\b(?:https?://)?(?:www\.)?((?:[a-z0-9-]+\.)+)(com|ca|org|net|news|info|co|tv)\b(?:/[^\s,;)]*)?", re.I)


def no_domains(text):
    """Facebook text without web addresses: each becomes its site name (winnipegtoday.com -> Winnipegtoday).
    In Canada Meta hides posts that link to news sites (Online News Act), and Facebook turns any "site.com" in
    the text into a link: a post naming a source by its domain went out but nobody could see it."""
    return DOMAIN.sub(lambda m: m.group(1).rstrip(".").split(".")[-1].capitalize(), text)


def _already_on_facebook(message):
    """The id of the page's post with this text from the last minutes: a dropped connection can hide a success.
    Raises if the page can't be read, because then posting again could make a duplicate."""
    start = " ".join(message.split())[:120]
    q = urllib.parse.urlencode({"fields": "id,message", "limit": 5, "access_token": FB_TOKEN})
    for p in json.loads(http(f"https://graph.facebook.com/{FB_PAGE_ID}/posts?{q}")).get("data", []):
        if " ".join((p.get("message") or "").split())[:120] == start:
            return p.get("id")
    return None


def _send_to_facebook(path, message, files, tries=3, wait=10):
    """Post to the page, trying again when the connection drops (never when Facebook answers no)."""
    for attempt in range(1, tries + 1):
        try:
            return post_multipart(f"https://graph.facebook.com/{FB_PAGE_ID}/{path}",
                                  {"message": message, "access_token": FB_TOKEN}, files)
        except OSError as e:  # reset, timeout, DNS; Facebook's own refusals are RuntimeErrors
            if attempt == tries:
                raise
            print(f"Facebook: connection problem ({str(e)[:80]}); checking the page and trying again")
            time.sleep(wait * attempt)
            found = _already_on_facebook(message)
            if found:
                print("Facebook: the post had gone out after all")
                return {"id": found}


def _download(url, tries=3):
    """Read a file, trying again when the connection drops."""
    for attempt in range(1, tries + 1):
        try:
            return http(url)
        except OSError:
            if attempt == tries:
                raise
            time.sleep(3 * attempt)


def post_to_facebook(d):
    """Publish an approved post to the Facebook Page (only if the Facebook secrets are set): the picture card
    with the full text (or the text alone if there is no card), then the first comment with the links."""
    if not (FB_PAGE_ID and FB_TOKEN):
        return None
    message = no_domains(d.get("fb") or fb_text(d["text"]))
    api = "https://graph.facebook.com"
    png = b""
    if d.get("card"):
        path = tg("getFile", file_id=d["card"])["file_path"]
        png = _download(f"https://api.telegram.org/file/bot{TG_TOKEN}/{path}")
    elif (d.get("card_spec") or {}).get("photo"):  # the card never reached Telegram: draw it again now
        from .cards import render_card
        png = render_card(d["card_spec"]) or b""
        print("Facebook card drawn again at publishing" if png else "Facebook card could not be drawn")
    if png:
        r = _send_to_facebook("photos", message, {"source": ("card.png", png, "image/png")})
        post_id = r.get("post_id") or r.get("id")
    else:
        r = _send_to_facebook("feed", message, {})
        post_id = r.get("id")
    comment = fb_comment(d)
    if comment and post_id:
        try:
            post_multipart(f"{api}/{post_id}/comments", {"message": comment, "access_token": FB_TOKEN}, {})
        except Exception as e:  # the post is out; a missing comment isn't worth failing over
            print(f"Facebook comment failed: {e}")
    return post_id or "ok"


def fb_stats(post_id):
    """Reactions, comments (with text) and shares of a Facebook post."""
    q = urllib.parse.urlencode({"fields": "reactions.summary(total_count).limit(0),shares,"
                                          "comments.summary(total_count).limit(25){message}",
                                "access_token": FB_TOKEN})
    try:
        r = json.loads(http(f"https://graph.facebook.com/{post_id}?{q}"))
    except Exception as e:
        print(f"Facebook stats failed for {post_id}: {str(e)[:120]}")
        return {}
    return {"reactions": r.get("reactions", {}).get("summary", {}).get("total_count", 0),
            "shares": r.get("shares", {}).get("count", 0),
            "comments": r.get("comments", {}).get("summary", {}).get("total_count", 0),
            "comment_texts": [c.get("message", "")[:300] for c in r.get("comments", {}).get("data", [])
                              if c.get("message")]}


def move_photo_down(path, s):
    """On a published Telegraph page, move a photo that opens the article to after the first paragraph, so
    Instant View shows it whole instead of as a cropped cover. The link stays the same."""
    page = telegraph("getPage", s, path=path, return_content=True)
    content = page.get("content") or []
    if not content or not isinstance(content[0], dict) or content[0].get("tag") != "figure":
        print("The page doesn't open with a photo; nothing to move")
        return False
    first_p = next((i for i, n in enumerate(content) if isinstance(n, dict) and n.get("tag") == "p"), None)
    if first_p is None:
        return False
    figure = content.pop(0)
    content.insert(first_p, figure)  # first_p was counted with the figure still in place: now right after it
    telegraph("editPage", s, path=path, title=page["title"], author_name=page.get("author_name", ""),
              author_url=page.get("author_url", ""), content=json.dumps(content, ensure_ascii=False))
    print(f"Photo moved below the first paragraph: {page['url']}")
    return True


def warm(url):
    """Open a page once and wait for it. A new Telegraph page can take 20 seconds to answer its first visitor; when
    that was Telegram, it gave up and the post went out with no preview and no photo (Dec 27-28, 2026)."""
    start = time.time()
    try:
        http(urllib.parse.quote(url, safe=":/?=&%"), timeout=45)
        print(f"Page opened in {time.time() - start:.1f} s: {url}")
    except Exception as e:
        print(f"Could not open {url}: {str(e)[:120]}")


def preview_state(message_id):
    """What readers see on a channel post: "image", "text" (a preview without a picture), "none", or "" (unknown)."""
    try:
        page = http(f"https://t.me/{config.CHANNEL.lstrip('@')}/{message_id}?embed=1&mode=tme").decode("utf-8", "replace")
    except Exception as e:
        print(f"Could not check post {message_id}: {str(e)[:120]}")
        return ""
    if "tgme_widget_message_text" not in page and "tgme_widget_message_photo" not in page:
        return ""  # not the post (an error page): don't act on it
    if re.search(r"link_preview_(?:right_)?image|link_preview_video|tgme_widget_message_photo_wrap", page):
        return "image"
    return "text" if "tgme_widget_message_link_preview" in page else "none"


def refresh_preview(message_id, s):
    """Make Telegram fetch a channel post's link preview again (it keeps its own copy, e.g. of a long-read's old
    photo): the post's text stays, its long-read link gets a harmless ?v= mark so Telegram treats it as new.
    Telegram only."""
    p = s.get("published_posts", {}).get(str(message_id))
    if not p:
        raise SystemExit(f"Post {message_id} is not among the posts of the last 3 days")
    text = p["text"]
    links = re.findall(r'href="(https://telegra\.ph/[^"?]+)(?:\?v=\d+)?"', text)
    if not links:
        raise SystemExit("The post has no long-read link")
    new_url = f"{links[0]}?v={int(time.time()) % 10**7}"
    warm(new_url)
    text = re.sub(r'href="https://telegra\.ph/[^"]+"', f'href="{new_url}"', text, count=1)
    tg("editMessageText", chat_id=config.CHANNEL, message_id=int(message_id), text=text, parse_mode="HTML",
       link_preview_options={"url": new_url, "prefer_large_media": True, "show_above_text": True})
    p["text"] = text
    print(f"Preview refreshed for post {message_id}: {new_url}")


def attach_photo(message_id, p):
    """Put the card's photo into a published channel post itself (the text becomes its caption)."""
    from .sources import wiki_thumb
    if visible_length(p["text"]) > 1024:  # Telegram's limit for a caption
        print(f"Post {message_id} is too long for a photo caption")
        return False
    data = http(wiki_thumb(p["card_spec"]["photo"]), timeout=40)
    r = post_multipart(f"https://api.telegram.org/bot{TG_TOKEN}/editMessageMedia",
                       {"chat_id": config.CHANNEL, "message_id": str(message_id),
                        "media": json.dumps({"type": "photo", "media": "attach://photo", "caption": p["text"],
                                             "parse_mode": "HTML"}, ensure_ascii=False)},
                       {"photo": ("photo.jpg", data, "image/jpeg")})
    print(f"Photo attached to post {message_id}" if r.get("ok") else f"Photo not attached to {message_id}: {r}")
    return bool(r.get("ok"))


def ensure_photo(message_id, s, wait=6):
    """After publishing: a post whose card has a photo must show a picture in the channel too. If its link preview
    has none, fetch the preview again; if that doesn't help, attach the photo. Never raises."""
    p = s.get("published_posts", {}).get(str(message_id))
    if not p or not (p.get("card_spec") or {}).get("photo"):
        return ""
    try:
        time.sleep(wait)  # Telegram builds the preview a moment after the post
        state = preview_state(message_id)
        if state in ("", "image"):
            return state
        print(f"Post {message_id} shows no photo in the channel (preview: {state})")
        if "https://telegra.ph/" in p["text"]:
            refresh_preview(message_id, s)
            time.sleep(wait)
            state = preview_state(message_id)
            if state in ("", "image"):
                return state
        return "image" if attach_photo(message_id, p) else state
    except (Exception, SystemExit) as e:
        print(f"Could not fix the photo of post {message_id}: {str(e)[:200]}")
        return ""


def swap_photo(path, s, image, credit):
    """On a published Telegraph page, replace the photo (every figure's picture, the first if there are several)
    with IMAGE, credited to CREDIT; with no figure, put the photo after the first paragraph. The link stays."""
    page = telegraph("getPage", s, path=path, return_content=True)
    content = page.get("content") or []
    figure = {"tag": "figure", "children": [{"tag": "img", "attrs": {"src": image}},
                                            {"tag": "figcaption", "children": [f"{config.LABELS['photo']}: {credit}"]}]}
    at = next((i for i, n in enumerate(content) if isinstance(n, dict) and n.get("tag") == "figure"), None)
    if at is None:
        at = next((i + 1 for i, n in enumerate(content) if isinstance(n, dict) and n.get("tag") == "p"), 0)
        content.insert(at, figure)
    else:
        content[at] = figure
    telegraph("editPage", s, path=path, title=page["title"], author_name=page.get("author_name", ""),
              author_url=page.get("author_url", ""), content=json.dumps(content, ensure_ascii=False))
    print(f"Photo replaced: {page['url']}")
    return page["url"]


def post_reel_to_facebook(video, description):
    """Publish a vertical video to the Facebook Page as a Reel (start → upload → finish). If the Reels API refuses
    (an app without that permission), the video goes out as an ordinary Page video. Returns the video id."""
    if not (FB_PAGE_ID and FB_TOKEN):
        return None
    api = f"https://graph.facebook.com/{FB_API_VERSION}/{FB_PAGE_ID}"
    try:
        start = post_multipart(f"{api}/video_reels", {"upload_phase": "start", "access_token": FB_TOKEN}, {})
        video_id = start["video_id"]
        req = urllib.request.Request(f"https://rupload.facebook.com/video-upload/{FB_API_VERSION}/{video_id}",
                                     data=video, method="POST",
                                     headers={"Authorization": f"OAuth {FB_TOKEN}", "offset": "0",
                                              "file_size": str(len(video)), "User-Agent": "community-autoposter"})
        with urllib.request.urlopen(req, timeout=300) as r:
            if not json.loads(r.read()).get("success"):
                raise RuntimeError("upload not accepted")
        done = post_multipart(f"{api}/video_reels", {"upload_phase": "finish", "video_id": video_id,
                                                    "video_state": "PUBLISHED", "description": description,
                                                    "access_token": FB_TOKEN}, {})
        if not done.get("success"):
            raise RuntimeError(f"finish: {done}")
        return video_id
    except Exception as e:
        print(f"Facebook Reels upload failed ({str(e)[:200]}); posting as a Page video")
    r = post_multipart(f"https://graph-video.facebook.com/{FB_API_VERSION}/{FB_PAGE_ID}/videos",
                       {"description": description, "access_token": FB_TOKEN},
                       {"source": ("reel.mp4", video, "video/mp4")}, timeout=300)
    return r.get("id")
