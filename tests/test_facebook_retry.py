"""A dropped connection to Facebook is retried, without ever posting twice."""
import urllib.error

import pytest

from autoposter import channels as ch

RESET = urllib.error.URLError(ConnectionResetError(104, "Connection reset by peer"))


def setup(monkeypatch, answers, on_page=None):
    calls = []

    def post(url, fields, files):
        calls.append(url)
        a = answers.pop(0)
        if isinstance(a, Exception):
            raise a
        return a

    monkeypatch.setattr(ch, "post_multipart", post)
    monkeypatch.setattr(ch, "_already_on_facebook", lambda m: on_page)
    return calls


def test_a_reset_is_tried_again(monkeypatch):
    calls = setup(monkeypatch, [RESET, {"id": "1"}])
    assert ch._send_to_facebook("feed", "m", {}, wait=0) == {"id": "1"} and len(calls) == 2


def test_no_duplicate_when_the_first_try_got_through(monkeypatch):
    calls = setup(monkeypatch, [RESET], on_page="9")
    assert ch._send_to_facebook("feed", "m", {}, wait=0) == {"id": "9"} and len(calls) == 1


def test_a_refusal_is_not_retried(monkeypatch):
    calls = setup(monkeypatch, [RuntimeError("token")])
    with pytest.raises(RuntimeError):
        ch._send_to_facebook("feed", "m", {}, wait=0)
    assert len(calls) == 1
