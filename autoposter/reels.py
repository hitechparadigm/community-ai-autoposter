"""Short vertical videos (Facebook Reels) from a post: a script of short on-screen lines, a freely licensed photo
per line moving slowly (pan and zoom), the text drawn from community/reel.html with headless Chrome, all put
together with ffmpeg. Prototype: the video goes to the owner in Telegram, nothing is published."""
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import urllib.parse

from community import config
from community.prompts import REEL_PROMPT

from .ai import _json, ask_claude
from .cards import card_photo
from .core import ADMIN_IDS, HERE, TG_TOKEN, http, load_state, post_multipart, save_state
from .sources import commons_files, commons_image, outlet_name, page_title, wiki_thumb

W, H, FPS = 1080, 1920, 30
FADE = 0.5  # seconds of cross-fade between scenes

SCHEMA_REEL = {"type": "object", "properties": {
    "hook": {"type": "string"}, "hook_image": {"type": "string"},
    "beats": {"type": "array", "items": {"type": "object", "properties": {
        "text": {"type": "string"}, "image": {"type": "string"}}, "required": ["text", "image"]}}},
    "required": ["hook", "beats"]}


def reel_script(post_text):
    """The on-screen lines: {"hook", "beats": [{"text", "image"}]}, from the post (already written and checked)."""
    plain = html.unescape(re.sub(r"<[^>]+>", "", post_text))
    words = lambda x: len(re.sub(r"<[^>]+>", "", x).split())
    for _ in range(2):  # a line too long to read in a few seconds: ask once more
        r = _json(ask_claude(REEL_PROMPT.format(post=plain), schema=SCHEMA_REEL), "{", "}") or {}
        beats = [b for b in r.get("beats") or [] if isinstance(b, dict) and b.get("text")][:5]
        if r.get("hook") and beats and words(r["hook"]) <= 11 and all(words(b["text"]) <= 18 for b in beats):
            break
        print("Reel script too long; asking again")
    if not (r.get("hook") and beats):
        return None
    return {"hook": str(r["hook"]).strip(), "hook_image": str(r.get("hook_image", "")), "beats": beats}


def scene_seconds(text):
    """How long a line stays on screen: time to read it twice at a relaxed pace (about 14 letters a second)."""
    return round(min(7.0, max(3.2, len(re.sub(r"<[^>]+>", "", text)) / 14 + 1.2)), 1)


def overlay(kind, content, count="", credit=""):
    """The transparent text layer of one scene as PNG bytes (b"" if Chrome isn't available)."""
    chrome = next((c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not chrome:
        return b""
    c = config.CARD
    page = open(os.path.join(HERE, "community", "reel.html"), encoding="utf-8").read()
    values = {"kind": kind, "content": content, "count": count, "brand": html.escape(c["brand"]),
              "credit": f'<div class="credit">{html.escape(credit)}</div>' if credit else "", **c.get("colors", {})}
    for k, v in values.items():
        page = page.replace("{{" + k + "}}", str(v))
    with tempfile.TemporaryDirectory() as tmp:
        src, out = os.path.join(tmp, "o.html"), os.path.join(tmp, "o.png")
        open(src, "w", encoding="utf-8").write(page)
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", f"--window-size={W},{H}", "--default-background-color=00000000",
                        "--virtual-time-budget=15000", f"--screenshot={out}", src], capture_output=True, timeout=90)
        return open(out, "rb").read() if os.path.exists(out) else b""


def keep_bold(text):
    """Escape a beat's text but keep its <b>…</b> highlights."""
    return re.sub(r"&lt;(/?)b&gt;", r"<\1b>", html.escape(text, quote=False))


def photo_key(url):
    """One name per photo file, whatever size or link form it comes in (thumbnail, original, ?utm_… tracking)."""
    return re.sub(r"^\d+px-", "", urllib.parse.unquote(url.split("?")[0]).rsplit("/", 1)[-1]).lower()


def find_photos(script, fallback_queries, avoid=()):
    """A different photo for every scene (hook first), never one shown in another scene or in a recent Reel
    (`avoid`: photo keys). Each beat's own subject first (its lead photo, then other Commons photos of it); a beat
    without one takes another photo of the story's subjects. When nothing new is left, the scene gets "" (a plain
    brand background): repeating a picture looks cheap. Landmarks only if the story has no photo at all, for the
    opening. Only freely licensed photos (card_photo)."""
    queries = [script.get("hook_image") or script["beats"][0].get("image", "")] + [b.get("image", "")
                                                                                     for b in script["beats"]]
    pools = {}

    def pool(q):
        if q not in pools:
            found = [commons_image(q)] + commons_files(q, 8) if q else []
            pools[q] = list({photo_key(u): u for u in filter(None, map(card_photo, found))}.values())
            print(f"Reel photos of '{q}': {len(pools[q])}")
        return pools[q]

    used = set(avoid)
    photos = [""] * len(queries)
    for i, q in enumerate(queries):  # 1) each scene's own subject
        pick = next((u for u in pool(q) if photo_key(u) not in used), "")
        if pick:
            photos[i] = pick
            used.add(photo_key(pick))
    spare = [u for q in queries for u in pool(q)]
    for i in range(len(photos)):  # 2) scenes without one: another unused photo of the story
        if not photos[i]:
            pick = next((u for u in spare if photo_key(u) not in used), "")
            photos[i] = pick
            if pick:
                used.add(photo_key(pick))
    if not photos[0]:  # 3) an opening with no photo of the story: a landmark not used before
        photos[0] = next((u for q in fallback_queries for u in pool(q) if photo_key(u) not in used), "")
    return photos


def _download(url):
    """A photo, as large as Wikimedia offers up to 1600 px wide (a thumbnail wider than the original is refused)."""
    for width in (1600, 1280, 960):
        try:
            return http(wiki_thumb(url, width), timeout=60)
        except Exception:
            continue
    return http(url, timeout=90)


def ffmpeg_scene(bg, ov, seconds, out, motion):
    """One scene: the photo slowly zooming or panning (Ken Burns) under the text layer, which fades in."""
    frames = int(seconds * FPS)
    z = {"in": "min(1+0.0009*on,1.25)", "out": "max(1.25-0.0009*on,1)", "left": "1.18", "right": "1.18"}[motion]
    x = {"in": "iw/2-(iw/zoom/2)", "out": "iw/2-(iw/zoom/2)",
         "left": f"(iw-iw/zoom)*(1-on/{frames})", "right": f"(iw-iw/zoom)*on/{frames}"}[motion]
    y = "ih/2-(ih/zoom/2)"
    if not bg:  # no new photo for this scene: the brand colours, slowly shifting, under the text
        dark, blue = (config.CARD.get("colors", {}).get(k, d).lstrip("#") for k, d in (("dark", "#081228"),
                                                                                      ("blue", "#0057B7")))
        src = ["-f", "lavfi", "-t", str(seconds), "-i",
               f"gradients=s={W}x{H}:c0=0x{dark}:c1=0x{blue}:x0=0:y0=0:x1={W}:y1={H}:speed=0.008:r={FPS}"]
        vf = "[1]format=rgba,fade=t=in:st=0.2:d=0.45:alpha=1[ov];[0][ov]overlay=0:0,format=yuv420p"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-loop", "1", "-t", str(seconds), "-i", ov,
                        "-filter_complex", vf, "-t", str(seconds), "-r", str(FPS), "-c:v", "libx264", "-preset",
                        "veryfast", "-crf", "20", out], check=True)
        return
    vf = (f"[0]scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{H * 2},"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={W}x{H}:fps={FPS}[bg];"
          f"[1]format=rgba,fade=t=in:st=0.2:d=0.45:alpha=1[ov];[bg][ov]overlay=0:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(seconds), "-i", bg,
                    "-loop", "1", "-t", str(seconds), "-i", ov, "-filter_complex", vf, "-t", str(seconds),
                    "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out], check=True)


def join(scenes, lengths, out):
    """Cross-fade the scenes into one video, with a silent sound track (some players expect one)."""
    inputs, chain, offset, prev = [], [], 0.0, "0:v"
    for f in scenes:
        inputs += ["-i", f]
    for i in range(1, len(scenes)):
        offset += lengths[i - 1] - FADE
        chain.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[v{i}]")
        prev = f"v{i}"
    total = sum(lengths) - FADE * (len(scenes) - 1)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-f", "lavfi", "-t", f"{total:.2f}",
                    "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", ";".join(chain) or "[0:v]null[v0]",
                    "-map", f"[{prev if chain else 'v0'}]", "-map", f"{len(scenes)}:a", "-shortest",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-movflags", "+faststart", out], check=True)
    return total


def make_reel(post_text, tag="", fallback_queries=(), out="reel.mp4", photo_files=None, avoid=()):
    """Script → photos → scenes → video. Returns (path, script) or (None, None).
    photo_files: local image paths to use instead of downloading (tests and offline previews)."""
    if not shutil.which("ffmpeg"):
        print("Reel skipped: ffmpeg not found")
        return None, None
    script = reel_script(post_text)
    if not script:
        print("Reel: no script")
        return None, None
    print("Reel script:", json.dumps(script, ensure_ascii=False))
    c = config.CARD
    with tempfile.TemporaryDirectory() as tmp:
        if photo_files:
            files = list(photo_files)
        else:
            urls = find_photos(script, fallback_queries, avoid)
            files = []
            for i, u in enumerate(urls):
                path = ""
                if u:
                    try:
                        path = os.path.join(tmp, f"p{i}.jpg")
                        open(path, "wb").write(_download(u))
                    except Exception as e:  # a photo that won't download: this scene goes plain
                        print(f"Reel photo failed ({e}); plain background")
                        path, urls[i] = "", ""
                files.append(path)
            print("Reel photos:", urls)
            script["photos"] = [photo_key(u) for u in urls if u]
        n = len(script["beats"])
        texts = [("hook", (f'<div class="tag">{html.escape(tag)}</div>' if tag else "")
                  + f"<h1>{html.escape(script['hook'])}</h1>", script["hook"])]
        texts += [("beat", f'<div class="bar"></div><p>{keep_bold(b["text"])}</p>', b["text"]) for b in script["beats"]]
        outro = ('<div class="flag"><i></i><i></i></div>'
                 f'<h1>{html.escape(c.get("tagline", c["brand"]))}</h1>'
                 f'<div class="sub">{html.escape(config.LABELS.get("reel_more", "Більше новин щодня"))}</div>'
                 f'<div class="handle">{html.escape(c.get("handle", ""))}</div>')
        texts.append(("outro", outro, "outro"))
        files = files[:len(texts) - 1] + [""] * (len(texts) - len(files))  # the outro: brand background
        motions = ["in", "left", "out", "right", "in", "left", "out"]
        scenes, lengths = [], []
        for i, (kind, content, plain) in enumerate(texts):
            png = overlay(kind, content, count=f"{i}/{n}" if kind == "beat" else "",
                          credit="Фото: Wikimedia Commons" if files[i] else "")
            if not png:
                print("Reel skipped: Chrome not found")
                return None, None
            ov = os.path.join(tmp, f"o{i}.png")
            open(ov, "wb").write(png)
            seconds = 3.5 if kind == "outro" else 3.0 if kind == "hook" else scene_seconds(plain)
            scene = os.path.join(tmp, f"s{i}.mp4")
            ffmpeg_scene(files[i], ov, seconds + FADE, scene, motions[i % len(motions)])
            scenes.append(scene)
            lengths.append(seconds + FADE)
        total = join(scenes, lengths, out)
    print(f"Reel: {out}, {total:.1f} s, {len(texts)} scenes")
    if os.environ.get("REEL_SHEET"):  # a small contact sheet in the log, to check the look without the video
        import base64
        sheet = out + ".jpg"
        starts = [sum(lengths[:i]) - FADE * i + lengths[i] * 0.6 for i in range(len(lengths))]
        sel = "+".join(f"eq(n\\,{int(s * FPS)})" for s in starts)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-vf",
                        f"select='{sel}',scale=200:-1,tile={len(starts)}x1", "-frames:v", "1", "-q:v", "5", sheet])
        if os.path.exists(sheet):  # in short lines: very long log lines get dropped
            data = base64.b64encode(open(sheet, "rb").read()).decode()
            for i in range(0, len(data), 3000):
                print(f"REEL_SHEET {data[i:i + 3000]}")
        else:
            print("Reel: the contact sheet could not be made")
    return out, script


def send_reel(path, caption):
    """Send the video to the owner (the first TELEGRAM_ADMIN_ID) to look at; nothing is published."""
    if not (ADMIN_IDS and TG_TOKEN):
        return
    data = open(path, "rb").read()
    post_multipart(f"https://api.telegram.org/bot{TG_TOKEN}/sendVideo",
                   {"chat_id": ADMIN_IDS[0], "caption": caption[:1000], "supports_streaming": "true",
                    "width": str(W), "height": str(H)},
                   {"video": ("reel.mp4", data, "video/mp4")}, timeout=180)


def cmd_reel(which):
    """A prototype Reel from a waiting draft (part of its link or its id) or from a news article link."""
    from .news import read_article, write_news
    s = load_state()
    d = next((d for did, d in s["pending"].items() if which and (which == did or which in d["url"])), None)
    if d:
        text, tag = d["text"], (d.get("card_spec") or {}).get("tag", "")
        if d.get("telegraph_path"):  # a long-read: the whole article, not just the teaser
            from .channels import telegraph
            page = telegraph("getPage", s, path=d["telegraph_path"], return_content=True)
            text = page["title"] + "\n\n" + _node_text(page.get("content") or [])
        fallback = [(d.get("card_spec") or {}).get("title", "")]
        title = (d.get("card_spec") or {}).get("title", "") or d["url"]
    elif which.startswith("http"):
        article = read_article(which)
        if not article:
            raise SystemExit("Can't read the article")
        item = {"title": page_title(which), "summary": "", "source": outlet_name(which), "url": which,
                "region": "Canada"}
        post = write_news(item, article, "news")
        if not post:
            raise SystemExit("Could not write the post")
        text, title = f"{post['title']}\n\n{post['body']}", post["title"]
        region = getattr(config, "REGIONS", {}).get(post.get("region") or "Canada", ("Канада", "Parliament Hill"))
        tag, fallback = region[0], [region[1]]
    else:
        raise SystemExit(f"No waiting draft matches '{which}', and it isn't a link")
    recent = s.get("reel_photos", [])  # photos of earlier Reels: never shown again
    path, script = make_reel(text, tag, fallback + config.CARD.get("fallback_photos", {}).get("news", []),
                             avoid=recent)
    if path:
        send_reel(path, f"🎬 Reel (прототип, не опубліковано): {title}")
        s["reel_photos"] = (recent + script.get("photos", []))[-config.REEL_PHOTO_MEMORY:]
        save_state(s)


def _node_text(nodes):
    """Plain text of Telegraph page nodes."""
    out = []
    for n in nodes:
        if isinstance(n, str):
            out.append(n)
        elif isinstance(n, dict) and n.get("tag") not in ("figure", "img"):
            out.append(_node_text(n.get("children") or []))
            if n.get("tag") in ("p", "h3", "h4", "li", "blockquote"):
                out.append("\n")
    return "".join(out)
