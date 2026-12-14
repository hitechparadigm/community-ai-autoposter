"""Voiceover for Reels: Microsoft Azure neural voices read each scene's text (Ukrainian and English).
Needs AZURE_SPEECH_KEY and AZURE_SPEECH_REGION; without them Reels stay silent. Azure's free tier (F0) covers
about 500,000 characters a month, far more than one Reel pair a day uses."""
import html
import os
import re
import subprocess
import urllib.request

from community import config

KEY = os.environ.get("AZURE_SPEECH_KEY", "").strip()
REGION = os.environ.get("AZURE_SPEECH_REGION", "").strip()


def available():
    return bool(KEY and REGION)


def speak(text, lang, out):
    """Write `text` read aloud to `out` (mp3). Returns its length in seconds, 0 if it couldn't be made."""
    voice = config.REEL_VOICES.get(lang)
    plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text))).strip()
    if not (available() and voice and plain):
        return 0
    locale = "-".join(voice.split("-")[:2])
    ssml = (f'<speak version="1.0" xml:lang="{locale}"><voice name="{voice}">'
            f'<prosody rate="{config.REEL_VOICE_RATE}">{html.escape(plain)}</prosody></voice></speak>')
    req = urllib.request.Request(f"https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1",
                                 data=ssml.encode(), method="POST",
                                 headers={"Ocp-Apim-Subscription-Key": KEY,
                                          "Content-Type": "application/ssml+xml",
                                          "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
                                          "User-Agent": "community-autoposter"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            open(out, "wb").write(r.read())
    except Exception as e:
        print(f"Voiceover failed ({lang}): {str(e)[:150]}")
        return 0
    return duration(out)


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0
