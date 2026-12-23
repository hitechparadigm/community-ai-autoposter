"""Short vertical videos (Facebook Reels) from a post: a script of short on-screen lines, a freely licensed photo
per line moving slowly (pan and zoom), the text drawn from community/reel.html with headless Chrome, all put
together with ffmpeg. Every day the most liked post of the last day gets a Ukrainian and an English Reel; the
approvers publish each to the Telegram channel and the Facebook Page with one tap (cmd_daily_reel)."""
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import urllib.parse
from datetime import timedelta

from community import config

from . import voice
from community.prompts import REEL_PROMPT

from .ai import _json, ask_claude
from .cards import card_photo
from .core import ADMIN_IDS, HERE, TG_TOKEN, http, load_state, now, post_multipart, save_state, tg
from .sources import commons_files, commons_image, outlet_name, page_title, wiki_thumb

W, H, FPS = 1080, 1920, 30
FADE = 0.5  # seconds of cross-fade between scenes

SCHEMA_REEL = {"type": "object", "properties": {
    "hook": {"type": "string"}, "hook_en": {"type": "string"}, "tag_en": {"type": "string"},
    "hook_show": {"type": "string"}, "hook_images": {"type": "array", "items": {"type": "string"}},
    "beats": {"type": "array", "items": {"type": "object", "properties": {
        "text": {"type": "string"}, "text_en": {"type": "string"}, "show": {"type": "string"},
        "images": {"type": "array", "items": {"type": "string"}}},
        "required": ["text", "text_en", "show", "images"]}}},
    "required": ["hook", "hook_en", "beats"]}


def reel_script(post_text, tag=""):
    """The on-screen lines in Ukrainian and English, from the post (already written and checked):
    {"hook", "hook_en", "tag_en", "hook_image", "beats": [{"text", "text_en", "image"}]}. One call for both
    languages, so the two videos tell the same facts scene by scene."""
    plain = html.unescape(re.sub(r"<[^>]+>", "", post_text))
    words = lambda x: len(re.sub(r"<[^>]+>", "", x or "").split())
    for _ in range(2):  # a line too long to read in a few seconds: ask once more
        r = _json(ask_claude(REEL_PROMPT.format(post=plain, tag=tag), schema=SCHEMA_REEL,
                             model=getattr(config, "LANGUAGE_MODEL", "")), "{", "}") or {}
        beats = [b for b in r.get("beats") or [] if isinstance(b, dict) and b.get("text") and b.get("text_en")][:5]
        if (r.get("hook") and r.get("hook_en") and beats and max(words(r["hook"]), words(r["hook_en"])) <= 11
                and all(max(words(b["text"]), words(b["text_en"])) <= 18 for b in beats)):
            break
        print("Reel script too long or incomplete; asking again")
    if not (r.get("hook") and r.get("hook_en") and beats):
        return None
    return {"hook": str(r["hook"]).strip(), "hook_en": str(r["hook_en"]).strip(),
            "tag_en": str(r.get("tag_en", "")).strip(), "hook_show": str(r.get("hook_show", "")),
            "hook_images": [str(q) for q in r.get("hook_images") or []][:3], "beats": beats}


def scene_seconds(text):
    """How long a line stays on screen: time to read it twice at a relaxed pace (about 14 letters a second)."""
    return round(min(7.0, max(3.2, len(re.sub(r"<[^>]+>", "", text)) / 14 + 1.2)), 1)


def overlay(kind, content, count="", credit="", lang="uk"):
    """The transparent text layer of one scene as PNG bytes (b"" if Chrome isn't available)."""
    chrome = next((c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not chrome:
        return b""
    c = config.CARD
    page = open(os.path.join(HERE, "community", "reel.html"), encoding="utf-8").read()
    words = config.REEL_LANGUAGES.get(lang, {})
    values = {"kind": kind, "content": content, "count": count, "brand": html.escape(words.get("brand", c["brand"])),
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


SCHEMA_PICKS = {"type": "object", "properties": {"picks": {"type": "array", "items": {"type": "object", "properties": {
    "scene": {"type": "integer"}, "photo": {"type": "string"}, "why": {"type": "string"},
    "people": {"type": "boolean"}, "named": {"type": "string"}},
    "required": ["scene", "photo"]}}}, "required": ["picks"]}

PICK_PHOTOS = """You choose photos for a short news video. Below are the scenes, each with what its photo must show,
then candidate photos (each with its id and its file name on Wikimedia Commons, which often says what and where it
is). For each scene pick the ONE candidate that clearly shows what the scene needs, or "" if none does.

Be strict: the right place in the right city (St. Boniface's old city hall is not Winnipeg City Hall; the Château
Frontenac is not Winnipeg), the right monument, the right person. A photo of something merely related, a generic
landmark, a map, a logo, a document or a poster: "". Historical photos are right only for historical scenes. Each
photo can be used for one scene only. A photo from another city or country is wrong unless the scene is about
that place (a Holodomor commemoration in Lisbon is not the one in Winnipeg). Use the file name and what you see
together. A scene marked "(nothing specific)" takes a photo that fits the story as a whole (its city, venue,
community or subject) that no other scene uses: such a scene should not stay empty when a fitting photo is left.
PEOPLE: prefer photos of places, buildings, objects and events seen from a distance. A photo in which a person can
be recognised is right only if its file name names the person the story or scene is about. Someone else of the same
kind (another artist, politician, student) is always "": viewers would take them for the person in the story. This
holds for "(nothing specific)" scenes too. For every pick say "people": true if a person can be recognised in it,
and "named": the person's name exactly as the file name gives it ("" if the file names nobody).

Scenes:
{scenes}

Reply with JSON: {{"picks": [{{"scene": 0, "photo": "p3", "why": "a few words", "people": false, "named": ""}}, ...]}},
one entry per scene."""


def _candidates(queries, avoid, per_scene=6):
    """Commons photos for a scene's searches: each search's lead photo, then file-search results; no photo used
    in a recent Reel."""
    out = {}
    for q in queries:
        for u in filter(None, map(card_photo, ([commons_image(q)] + commons_files(q, 6)) if q else [])):
            if photo_key(u) not in avoid and photo_key(u) not in out:
                out[photo_key(u)] = u
        if len(out) >= per_scene:
            break
    return list(out.values())[:per_scene]


def person_ok(pick, story):
    """A picked photo with a recognisable person passes only if the file names that person and the story names
    them too (posts give names in Latin letters in brackets: «Марк Карні (Mark Carney)»). Code, not the model,
    has the last word: a photo of the wrong person must never reach a post."""
    if not pick.get("people"):
        return True
    named = re.sub(r"[^\w\s-]", " ", pick.get("named") or "").split()
    surname = next((w for w in reversed(named) if len(w) >= 3), "")
    return bool(surname and story and surname.lower() in story.lower())


def pick_with_eyes(scenes, cands, extra="", story=""):
    """Claude looks at the candidate photos (small copies) and picks one per scene, or none.
    scenes: ["what it must show", ...]; cands: {id: url}; story: the post's text, to check that a person in a
    photo is the person in the story (person_ok). Returns {scene: url}; {} if the check can't run."""
    import base64
    from .ai import _count, claude_api, ANTHROPIC_KEY
    if not cands or not ANTHROPIC_KEY:
        return {}
    content = [{"type": "text", "text": PICK_PHOTOS.format(
        scenes="\n".join(f"[{i}] {s or '(nothing specific)'}" for i, s in enumerate(scenes))) + extra}]
    shown = 0
    for cid, url in cands.items():
        try:
            data = _get(wiki_thumb(url, 500))
        except Exception as e:
            print(f"Reel candidate {cid} can't be loaded ({str(e)[:80]})")
            continue
        if len(data) > 4_000_000:  # the API refuses images over about 5 MB
            print(f"Reel candidate {cid} too large to show")
            continue
        print(f"Reel candidate {cid}: {urllib.parse.unquote(url.split('?')[0].rsplit('/', 1)[-1])[:90]}")
        mime = "image/png" if data[:4] == b"\x89PNG" else "image/jpeg"
        content += [{"type": "text", "text": f"{cid}: {urllib.parse.unquote(url.split('?')[0].rsplit('/', 1)[-1])}"},
                    {"type": "image", "source": {"type": "base64", "media_type": mime,
                                                 "data": base64.b64encode(data).decode()}}]
        shown += 1
    print(f"Reel photo check: {shown} of {len(cands)} candidates shown to Claude")
    if not shown:
        return {}
    body = {"model": config.MODEL, "max_tokens": 1500, "messages": [{"role": "user", "content": content}],
            "tools": [{"name": "answer", "description": "Return the picks.", "input_schema": SCHEMA_PICKS}],
            "tool_choice": {"type": "auto"}}
    try:
        resp = claude_api(body, timeout=180)
    except Exception as e:
        print(f"Reel photo check failed: {str(e)[:150]}")
        return {}
    _count(resp.get("usage", {}), config.MODEL)
    data = next((b.get("input") for b in resp.get("content", []) if b.get("type") == "tool_use"), None) \
        or _json("".join(b.get("text", "") for b in resp.get("content", []) if b.get("type") == "text"), "{", "}") or {}
    picks, used = {}, set()
    for p in data.get("picks") or []:
        url = cands.get(str(p.get("photo", "")))
        if url and not person_ok(p, story):
            print(f"Photo {p.get('photo')} rejected: shows a person ({p.get('named') or 'not named in the file'}) "
                  f"who isn't the story's")
            continue
        if url and isinstance(p.get("scene"), int) and p["scene"] not in picks and url not in used:
            picks[p["scene"]] = url
            used.add(url)
        print(f"Reel photo for scene {p.get('scene')}: {p.get('photo') or 'none'} ({p.get('why', '')})")
    return picks


def find_photos(script, fallback_queries, avoid=(), story=""):
    """A photo for every scene (hook first) that really shows what the scene is about, never repeated in the Reel
    or from a recent one (`avoid`: photo keys). Candidates come from Wikimedia Commons searches the script gives
    per scene; Claude then looks at them and picks (pick_with_eyes): file names alone mislead (a search for
    "Winnipeg City Hall" also finds St. Boniface's old city hall). A scene with no fitting photo gets "" (make_reels
    then shows another photo of the Reel, blurred, behind its text). Only freely licensed photos (card_photo)."""
    avoid = set(avoid)
    scenes = [(script.get("hook_show", ""), script.get("hook_images") or [])] + [
        (b.get("show", ""), b.get("images") or ([b["image"]] if b.get("image") else [])) for b in script["beats"]]
    cands, n = {}, 0
    for show, queries in scenes:
        for u in _candidates(queries, avoid):
            if u not in cands.values():
                cands[f"p{n}"] = u
                n += 1
        print(f"Reel candidates for '{show}': {n} so far")
    picks = pick_with_eyes([s for s, _ in scenes], cands, story=story)
    if not picks and cands:  # no check, no photos: an unchecked photo could show the wrong person
        print("Reel: photo check unavailable; no photos")
    return [picks.get(i, "") for i in range(len(scenes))]


def _get(url, tries=3):
    """Download with a pause and another try when Wikimedia says "too many requests" (HTTP 429)."""
    import time
    for attempt in range(tries):
        try:
            return http(url, timeout=60)
        except Exception as e:
            if "429" not in str(e)[:12] or attempt == tries - 1:
                raise
            time.sleep(4 * (attempt + 1))


def _download(url):
    """A photo for the video: a 1280 px copy (960 px if that fails), the original as a last resort."""
    for width in (1280, 960):
        try:
            return _get(wiki_thumb(url, width))
        except Exception:
            continue
    return _get(url.split("?")[0])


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


def join(scenes, lengths, out, voice=()):
    """Cross-fade the scenes into one video. voice: [(mp3, start seconds)], each scene's voiceover laid at its
    start; without it the sound track is silent (some players expect one)."""
    inputs, chain, offset, prev = [], [], 0.0, "0:v"
    for f in scenes:
        inputs += ["-i", f]
    for i in range(1, len(scenes)):
        offset += lengths[i - 1] - FADE
        chain.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[v{i}]")
        prev = f"v{i}"
    if not chain:
        chain.append("[0:v]null[v0]")
    total = sum(lengths) - FADE * (len(scenes) - 1)
    inputs += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
    audio = f"{len(scenes)}:a"
    if voice:
        labels = []
        for k, (mp3, start) in enumerate(voice):
            inputs += ["-i", mp3]
            ms = int(start * 1000)
            chain.append(f"[{len(scenes) + 1 + k}:a]aresample=44100,aformat=channel_layouts=stereo,"
                         f"adelay={ms}|{ms}[a{k}]")
            labels.append(f"[a{k}]")
        chain.append(f"[{len(scenes)}:a]{''.join(labels)}amix=inputs={len(labels) + 1}:duration=first:"
                     f"normalize=0[aout]")
        audio = "[aout]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(chain),
                    "-map", f"[{prev if len(scenes) > 1 else 'v0'}]", "-map", audio, "-t", f"{total:.2f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-movflags", "+faststart", out], check=True)
    return total


def make_reels(post_text, tag="", fallback_queries=(), out_dir=".", photo_files=None, avoid=()):
    """Script → photos → one video per language in REEL_LANGUAGES (same story, same photos).
    Returns ({lang: path}, script), or ({}, None). photo_files: local images instead of downloads (tests)."""
    if not shutil.which("ffmpeg"):
        print("Reel skipped: ffmpeg not found")
        return {}, None
    script = reel_script(post_text, tag)
    if not script:
        print("Reel: no script")
        return {}, None
    print("Reel script:", json.dumps(script, ensure_ascii=False))
    paths = {}
    with tempfile.TemporaryDirectory() as tmp:
        if photo_files:
            files = list(photo_files)
        else:
            urls = find_photos(script, fallback_queries, avoid, story=post_text)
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
            for i, path in enumerate(files):  # no photo for a scene: the previous photo, blurred, behind the text
                if not path:
                    near = next((files[j] for j in list(range(i - 1, -1, -1)) + list(range(i + 1, len(files)))
                                 if files[j] and not files[j].endswith("-blur.jpg")), "")
                    if near:
                        blurred = os.path.join(tmp, f"p{i}-blur.jpg")
                        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", near, "-vf",
                                            "scale=1280:-2,boxblur=24:2,eq=brightness=-0.12", blurred])
                        files[i] = blurred if r.returncode == 0 else ""
            print("Reel photos:", urls)
            script["photos"] = [photo_key(u) for u in urls if u]
        for lang in config.REEL_LANGUAGES:
            out = os.path.join(out_dir, f"reel-{lang}.mp4")
            if render_reel(script, lang, tag if lang == "uk" else script.get("tag_en", ""), files, tmp, out):
                paths[lang] = out
    return paths, script


def render_reel(script, lang, tag, files, tmp, out):
    """One language's video: the hook, the beats and the closing card over the photos. True if made."""
    words = config.REEL_LANGUAGES[lang]
    sfx = "" if lang == "uk" else f"_{lang}"
    n = len(script["beats"])
    hook = script.get("hook" + sfx) or script["hook"]
    texts = [("hook", (f'<div class="tag">{html.escape(tag)}</div>' if tag else "")
              + f"<h1>{html.escape(hook)}</h1>", hook)]
    texts += [("beat", f'<div class="bar"></div><p>{keep_bold(b.get("text" + sfx) or b["text"])}</p>',
               b.get("text" + sfx) or b["text"]) for b in script["beats"]]
    outro = ('<div class="flag"><i></i><i></i></div>'
             f'<h1>{html.escape(words["tagline"])}</h1>'
             f'<div class="sub">{html.escape(words["more"])}</div>'
             f'<div class="handle">{html.escape(config.CARD.get("handle", ""))}</div>')
    texts.append(("outro", outro, "outro"))
    files = files[:len(texts) - 1] + [""] * (len(texts) - len(files))  # the outro: brand background
    motions = ["in", "left", "out", "right", "in", "left", "out"]
    scenes, lengths, voiced = [], [], []
    for i, (kind, content, plain) in enumerate(texts):
        png = overlay(kind, content, count=f"{i}/{n}" if kind == "beat" else "",
                      credit=f"{words['photo']}: Wikimedia Commons" if files[i] else "", lang=lang)
        if not png:
            print("Reel skipped: Chrome not found")
            return False
        ov = os.path.join(tmp, f"o-{lang}-{i}.png")
        open(ov, "wb").write(png)
        seconds = 3.5 if kind == "outro" else 3.0 if kind == "hook" else scene_seconds(plain)
        said = words.get("say_outro", "") if kind == "outro" else plain
        mp3 = os.path.join(tmp, f"v-{lang}-{i}.mp3")
        spoken = voice.speak(said, lang, mp3) if said else 0
        if spoken:  # the scene lasts until its words are said, with a breath after
            seconds = max(seconds, spoken + 0.6)
            voiced.append((mp3, sum(lengths) - FADE * len(lengths) + FADE * 0.6))
        scene = os.path.join(tmp, f"s-{lang}-{i}.mp4")
        ffmpeg_scene(files[i], ov, seconds + FADE, scene, motions[i % len(motions)])
        scenes.append(scene)
        lengths.append(seconds + FADE)
    total = join(scenes, lengths, out, voiced)
    print(f"Reel ({lang}): {out}, {total:.1f} s, {len(texts)} scenes, voice: {'yes' if voiced else 'no'}")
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
                print(f"REEL_SHEET_{lang} {data[i:i + 3000]}")
    return True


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
    paths, script = make_reels(text, tag, fallback + config.CARD.get("fallback_photos", {}).get("news", []),
                               avoid=recent)
    for lang, path in paths.items():
        send_reel(path, f"🎬 Reel ({lang.upper()}, прототип, не опубліковано): {title}")
    if paths:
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


# ---- The daily Reel: made from the most liked post of the last day, published on approval ----

REEL_SKIP_KINDS = ("digest",)  # a list of headlines makes a poor video


def pick_post_for_reel(s, hours=30):
    """The published post with the most reader reactions in the last `hours` that has no Reel yet:
    (message id, post) or (None, None)."""
    cutoff = (now() - timedelta(hours=hours)).isoformat()
    done = set(s.get("reels_done", []))
    reactions = s.get("tg_reactions", {})
    best, best_score = (None, None), -1
    for mid, p in s.get("published_posts", {}).items():
        if p.get("at", "") < cutoff or mid in done or p.get("kind") in REEL_SKIP_KINDS:
            continue
        score = sum(reactions.get(mid, {}).values())
        if score > best_score or (score == best_score and p["at"] > best[1]["at"]):
            best, best_score = (mid, p), score
    return best


def _post_text(s, p):
    if p.get("telegraph_path"):  # a long-read: the whole article, not just the teaser
        from .channels import telegraph
        try:
            page = telegraph("getPage", s, path=p["telegraph_path"], return_content=True)
            return page["title"] + "\n\n" + _node_text(page.get("content") or [])
        except Exception as e:
            print(f"Reel: long-read not readable ({e}); using the teaser")
    return html.unescape(re.sub(r"<[^>]+>", "", p.get("text", "")))


def reel_buttons(key, lang):
    return {"inline_keyboard": [[{"text": "✅ Telegram + Facebook", "callback_data": f"reel:{key}.{lang}"},
                                 {"text": "❌", "callback_data": f"reelskip:{key}.{lang}"}]]}


def cmd_daily_reel():
    """Make Ukrainian and English Reels of the day's most liked post and send them to the approvers, each with
    a button that publishes it to the Telegram channel and the Facebook Page."""
    s = load_state()
    mid, p = pick_post_for_reel(s)
    if not p:
        print("Reel: no published post to make one from")
        return
    title = (p.get("card_spec") or {}).get("title") or re.sub(r"<[^>]+>", "", (re.search(
        r"<b>(.*?)</b>", p.get("text", ""), re.S) or [None, p["url"]])[1])
    title = html.unescape(title)
    tag = (p.get("card_spec") or {}).get("tag", "")
    recent = s.get("reel_photos", [])
    with tempfile.TemporaryDirectory() as out_dir:
        paths, script = make_reels(_post_text(s, p), tag, [title] + config.CARD.get("fallback_photos", {}).get(
            "news", []), out_dir=out_dir, avoid=recent)
        if not paths:
            print("Reel: not made")
            return
        key = f"r{mid}"
        entry = {"at": now().isoformat(), "title": title, "post": mid, "videos": {}}
        for lang, path in paths.items():
            caption = reel_caption(lang, title, script, mid)
            file_id = offer_reel(path, f"🎬 Reel ({lang.upper()}) · {title}", key, lang)
            if file_id:
                entry["videos"][lang] = {"file_id": file_id, "caption": caption}
    s = load_state()  # the render took minutes: taps may have changed the state meanwhile
    s.setdefault("pending_reels", {})
    cutoff = (now() - timedelta(days=2)).isoformat()
    for k in [k for k, v in s["pending_reels"].items() if v.get("at", "") < cutoff]:
        del s["pending_reels"][k]
    if entry["videos"]:
        s["pending_reels"][key] = entry
    s["reels_done"] = (s.get("reels_done", []) + [mid])[-60:]
    s["reel_photos"] = (recent + script.get("photos", []))[-config.REEL_PHOTO_MEMORY:]
    save_state(s)


def reel_caption(lang, title, script, mid):
    """The words under the published video: the hook, the post's title, where to read more."""
    channel = config.CHANNEL.lstrip("@")
    hook = script.get("hook" if lang == "uk" else "hook_en", "")
    hook = re.sub(r"<[^>]+>", "", hook)
    more = config.REEL_LANGUAGES[lang]["more"]
    head = title if lang == "uk" else hook
    lines = [head] + ([hook] if lang == "uk" and hook and hook != title else [])
    return "\n\n".join(lines + [f"{more}: t.me/{channel}/{mid}"])


def offer_reel(path, label, key, lang):
    """Upload the video once (to the first approver), send the same file to the others, each with the buttons.
    Returns Telegram's file id (used again to publish it)."""
    if not (ADMIN_IDS and TG_TOKEN):
        return ""
    data = open(path, "rb").read()
    file_id = ""
    for admin in ADMIN_IDS:
        fields = {"chat_id": admin, "caption": label[:1000], "supports_streaming": "true", "width": str(W),
                  "height": str(H), "reply_markup": json.dumps(reel_buttons(key, lang))}
        try:
            if file_id:
                r = post_multipart(f"https://api.telegram.org/bot{TG_TOKEN}/sendVideo", {**fields, "video": file_id},
                                   {}, timeout=60)
            else:
                r = post_multipart(f"https://api.telegram.org/bot{TG_TOKEN}/sendVideo", fields,
                                   {"video": ("reel.mp4", data, "video/mp4")}, timeout=300)
                file_id = r["result"]["video"]["file_id"]
        except Exception as e:
            print(f"Could not send the Reel to an approver: {e}")
    return file_id


def publish_reel(s, key, lang):
    """Publish a waiting Reel: the Telegram channel (by file id), then the Facebook Page. Returns a short status."""
    entry = s.get("pending_reels", {}).get(key)
    video = (entry or {}).get("videos", {}).get(lang)
    if not video:
        return "Already published or expired"
    try:
        tg("sendVideo", chat_id=config.CHANNEL, video=video["file_id"], caption=video["caption"][:1000],
           supports_streaming=True)
    except Exception as e:
        return f"Telegram failed: {str(e)[:150]}"
    status = "Published: Telegram"
    try:
        path = tg("getFile", file_id=video["file_id"])["file_path"]  # up to 20 MB, a Reel is well under
        data = http(f"https://api.telegram.org/file/bot{TG_TOKEN}/{path}", timeout=120)
        from .channels import post_reel_to_facebook
        if post_reel_to_facebook(data, video["caption"]):
            status += " + Facebook"
    except Exception as e:
        print(f"Reel to Facebook failed: {e}")
        status += " (Facebook failed)"
    del entry["videos"][lang]
    if not entry["videos"]:
        del s["pending_reels"][key]
    from .drafts import learn
    learn(s, "reel_published", None, text=f"{lang}: {entry.get('title', '')}")
    return status


def skip_reel(s, key, lang):
    entry = s.get("pending_reels", {}).get(key)
    if entry and lang in entry.get("videos", {}):
        del entry["videos"][lang]
        if not entry["videos"]:
            del s["pending_reels"][key]
    return "Skipped"
