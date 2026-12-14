"""The daily Reel: which post it's made from, and publishing it."""
from datetime import timedelta

from autoposter import reels
from autoposter.core import now


def _post(hours_ago, kind="news"):
    return {"at": (now() - timedelta(hours=hours_ago)).isoformat(), "text": "<b>T</b>", "url": "u", "kind": kind}


def test_picks_the_most_liked_recent_post():
    s = {"published_posts": {"1": _post(2), "2": _post(5), "3": _post(48), "4": _post(1, "digest")},
         "tg_reactions": {"1": {"👍": 3}, "2": {"👍": 9, "❤": 1}, "3": {"👍": 50}, "4": {"👍": 99}}}
    assert reels.pick_post_for_reel(s)[0] == "2"
    s["reels_done"] = ["2"]
    assert reels.pick_post_for_reel(s)[0] == "1"


def test_nothing_to_pick():
    assert reels.pick_post_for_reel({}) == (None, None)


def test_publish_goes_to_telegram_then_facebook(monkeypatch):
    calls = []
    monkeypatch.setattr(reels, "tg", lambda m, **k: calls.append(m) or ({"file_path": "v.mp4"} if m == "getFile" else {}))
    monkeypatch.setattr(reels, "http", lambda url, timeout=0: b"video")
    import autoposter.channels as ch
    monkeypatch.setattr(ch, "post_reel_to_facebook", lambda data, caption: "vid1")
    import autoposter.drafts as dr
    monkeypatch.setattr(dr, "learn", lambda *a, **k: None)
    s = {"pending_reels": {"r5": {"title": "T", "videos": {"uk": {"file_id": "F", "caption": "c"},
                                                           "en": {"file_id": "G", "caption": "c"}}}}}
    assert reels.publish_reel(s, "r5", "uk") == "Published: Telegram + Facebook"
    assert calls[0] == "sendVideo" and "uk" not in s["pending_reels"]["r5"]["videos"]
    assert reels.skip_reel(s, "r5", "en") == "Skipped" and "r5" not in s["pending_reels"]
    assert reels.publish_reel(s, "r5", "uk") == "Already published or expired"


def test_voice_is_off_without_a_key(monkeypatch, tmp_path):
    from autoposter import voice
    monkeypatch.setattr(voice, "KEY", "")
    assert voice.speak("Привіт", "uk", str(tmp_path / "v.mp3")) == 0
