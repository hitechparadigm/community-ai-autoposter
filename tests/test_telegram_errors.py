"""Telegram's passing server errors (502) must not fail a run or send a message twice."""
import json

import pytest

from autoposter import approval, core

BAD_GATEWAY = core.HTTPStatusError("HTTP 502", 502)


def fake(monkeypatch, answers):
    calls = []

    def http(url, data=None, **k):
        calls.append(url.rsplit("/", 1)[1])
        a = answers.pop(0)
        if isinstance(a, Exception):
            raise a
        return json.dumps({"ok": True, "result": a}).encode()
    monkeypatch.setattr(core, "http", http)
    monkeypatch.setattr(core, "TG_TOKEN", "t")
    monkeypatch.setattr("time.sleep", lambda s: None)
    return calls


def test_reading_is_tried_again(monkeypatch):
    calls = fake(monkeypatch, [BAD_GATEWAY, [1]])
    assert core.tg("getUpdates") == [1] and len(calls) == 2


def test_sending_is_not_repeated(monkeypatch):
    calls = fake(monkeypatch, [BAD_GATEWAY, {}])
    with pytest.raises(core.HTTPStatusError):
        core.tg("sendMessage")
    assert len(calls) == 1


def approve(monkeypatch, error):
    def tg(*a, **k):
        raise error
    monkeypatch.setattr(approval, "tg", tg)
    monkeypatch.setattr("time.sleep", lambda s: None)
    monkeypatch.setattr(approval, "load_state", lambda: {"tg_offset": 5, "pending": {}})
    monkeypatch.setattr(approval, "HEARD", {})
    approval.cmd_approve()


def test_a_long_outage_waits_for_the_next_look(monkeypatch):
    approve(monkeypatch, BAD_GATEWAY)


def test_a_revoked_token_still_fails_visibly(monkeypatch):
    with pytest.raises(core.HTTPStatusError):
        approve(monkeypatch, core.HTTPStatusError("HTTP 401", 401))
