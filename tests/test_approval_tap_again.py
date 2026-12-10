from autoposter import approval


def test_ask_to_tap_again_lists_waiting_drafts(monkeypatch):
    sent = []
    monkeypatch.setattr(approval, "tg", lambda method, **k: sent.append(k))
    monkeypatch.setattr(approval, "ADMIN_IDS", ["1", "2"])
    s = {"pending": {
        "aaa": {"created": "2026-12-10T10:00", "text": "📅 Цей день\n\n<b>Old &amp; story</b>\n\nbody"},
        "bbb": {"created": "2026-12-10T12:00", "text": "<b>New story</b>\n\nbody"}}}
    approval.ask_to_tap_again(s, 3)
    assert len(sent) == 2
    rows = sent[0]["reply_markup"]["inline_keyboard"]
    assert [r[0]["callback_data"] for r in rows] == ["pub:bbb", "pub:aaa"]
    assert rows[1][0]["text"] == "✅ Old & story"


def test_ask_to_tap_again_silent_without_drafts(monkeypatch):
    sent = []
    monkeypatch.setattr(approval, "tg", lambda method, **k: sent.append(k))
    approval.ask_to_tap_again({"pending": {}}, 5)
    assert sent == []
