"""A published post must show its photo in the channel, whatever happens to the link preview."""
from autoposter import channels as ch

POST = {"text": '<b>T</b> <a href="https://telegra.ph/T-12-28">x</a>',
        "card_spec": {"photo": "https://upload.wikimedia.org/wikipedia/commons/a/ab/X.jpg"}}


def run(monkeypatch, states, post=POST):
    calls = []
    left = list(states)
    monkeypatch.setattr(ch, "preview_state", lambda mid: left.pop(0))
    monkeypatch.setattr(ch, "refresh_preview", lambda mid, s: calls.append("refresh"))
    monkeypatch.setattr(ch, "attach_photo", lambda mid, p: calls.append("attach") or True)
    return ch.ensure_photo(7, {"published_posts": {"7": post}}, wait=0), calls


def test_a_good_preview_is_left_alone(monkeypatch):
    assert run(monkeypatch, ["image"]) == ("image", [])


def test_a_missing_preview_is_fetched_again(monkeypatch):
    assert run(monkeypatch, ["none", "image"]) == ("image", ["refresh"])


def test_the_photo_is_attached_when_the_preview_still_fails(monkeypatch):
    assert run(monkeypatch, ["none", "none"]) == ("image", ["refresh", "attach"])


def test_unknown_or_no_photo_changes_nothing(monkeypatch):
    assert run(monkeypatch, [""]) == ("", [])
    assert run(monkeypatch, [], {"text": "x", "card_spec": {}}) == ("", [])


def test_what_readers_see(monkeypatch):
    page = lambda extra: lambda url, **k: f'<div class="tgme_widget_message_text">{extra}</div>'.encode()
    for extra, want in (('<i class="link_preview_image">', "image"),
                        ('<a class="tgme_widget_message_link_preview">', "text"), ("", "none")):
        monkeypatch.setattr(ch, "http", page(extra))
        assert ch.preview_state(1) == want
    monkeypatch.setattr(ch, "http", lambda url, **k: b"error page")
    assert ch.preview_state(1) == ""
