"""The language pass: better Ukrainian, same facts; and editorial notes that stay changed."""
import json

import pytest

from autoposter import ai, core


@pytest.fixture(autouse=True)
def model(monkeypatch):
    monkeypatch.setattr(ai.config, "LANGUAGE_MODEL", "m", raising=False)


def editor(monkeypatch, first=(), desk=(), bad=()):
    """Fake the literary editor's and the duty editor's corrections, and the comparison's verdict on them."""
    def fake(prompt, source=None, schema=None, **k):
        assert source is None  # the Ukrainian is judged on its own, never against the English
        if schema is ai.SCHEMA_BAD:
            if isinstance(bad, Exception):
                raise bad
            return json.dumps({"bad": list(bad)})
        pairs = desk if schema is ai.SCHEMA_DESK else first
        return json.dumps({"edits": [{"old": o, "new": n} for o, n in pairs], "language": 4, "headline": 4},
                          ensure_ascii=False)
    monkeypatch.setattr(ai, "ask_claude", fake)


OLD = {"title": "США схвалили продаж 16 Black Hawk, але угоди ще немає",
       "body": "США схвалили запит Канади на купівлю 16 гелікоптерів Black Hawk приблизно за 1,8 млрд доларів."}


KEYS = ("title", "body")


def test_both_editors_corrections_go_in(monkeypatch):
    editor(monkeypatch, [(OLD["title"], "США дозволили продати Канаді 16 гелікоптерів Black Hawk")],
           [("схвалили запит Канади на купівлю", "дозволили Канаді купити")])
    assert ai.polish(OLD, KEYS) == {
        "title": "США дозволили продати Канаді 16 гелікоптерів Black Hawk",
        "body": "США дозволили Канаді купити 16 гелікоптерів Black Hawk приблизно за 1,8 млрд доларів."}


@pytest.mark.parametrize("edit", [
    ("16 гелікоптерів", "18 гелікоптерів"),               # a new number
    ("гелікоптерів Black Hawk", "гелікоптерів Sikorsky"),  # a new name
    ("такого в тексті немає", "щось"),                     # doesn't quote the text
    ("а", "о"),                                            # not a single place
])
def test_a_wrong_edit_is_dropped(monkeypatch, edit):
    editor(monkeypatch, [edit])
    assert ai.polish(OLD, KEYS) == OLD


def test_one_bad_edit_does_not_cost_the_good_ones(monkeypatch):
    editor(monkeypatch, [("схвалили запит", "підтримали угоду"), ("приблизно за", "десь за")], bad=[1])
    assert ai.polish(OLD, KEYS)["body"] == OLD["body"].replace("приблизно за", "десь за")


def test_errors_cost_nothing(monkeypatch):
    editor(monkeypatch, [("приблизно за", "десь за")], bad=RuntimeError("overloaded"))
    assert ai.polish(OLD, KEYS) == OLD

    def boom(*a, **k):
        raise RuntimeError("overloaded")
    monkeypatch.setattr(ai, "ask_claude", boom)
    assert ai.polish(OLD, KEYS) == OLD


def test_numbers_written_differently_are_the_same():
    assert ai._numbers("25 605 і 99,4") == ai._numbers("25605 і 99.4")


def test_an_older_run_does_not_bring_old_notes_back():
    base = {"editorial_notes": ["old"]}
    assert core.merge_state(base, {"editorial_notes": ["old"]}, {"editorial_notes": ["new"]})["editorial_notes"] == ["new"]
    assert core.merge_state(base, {"editorial_notes": ["mine"]}, {"editorial_notes": ["old"]})["editorial_notes"] == ["mine"]


def test_digest_lines_keep_their_links(monkeypatch):
    from autoposter import news
    digest = {"national": [{"id": 1, "text": "Партія [обрала лідера].", "short": "Партія обрала лідера."}],
              "regions": [{"region": "Манітоба", "items": [{"id": 2, "text": "Місто [зняло обмеження]."}]}],
              "community": [], "today": []}
    monkeypatch.setattr(news, "polish", lambda flat, keys, extra="": {
        "text0": "У партії [новий лідер].", "short0": "У партії новий лідер.", "text1": "Обмежень більше немає."})
    out = news._polish_digest(digest)
    assert out["national"][0]["text"] == "У партії [новий лідер]."
    assert out["regions"][0]["items"][0]["text"] == "Місто [зняло обмеження]."   # the new line lost its link phrase


def test_everything_that_writes_for_readers_follows_the_voice_and_headline_rules():
    from community import prompts as p
    for name in ("WRITE", "TIPS_WRITE", "HISTORY_WRITE", "RESEARCH_WRITE", "DIGEST", "EDIT", "FIX", "REVISE", "REEL",
                 "POLISH", "TIPS_CHECK"):
        text = getattr(p, name if name == "TIPS_CHECK" else name + "_PROMPT")
        assert p.VOICE in text, name
    for name in ("HEADLINE_PROMPT", "SHORTEN_TITLE", "REVIEW_PROMPT", "REVISE_PROMPT", "POLISH_PROMPT"):
        assert p.HEADLINE_RULES in getattr(p, name), name


def test_posts_open_with_the_news_and_use_the_perfective():
    from community import prompts as p
    assert "Перше речення не повторює" not in p.VOICE  # it pushed the news out of the opening
    assert "Перше речення — це сама новина" in p.VOICE and "доконаного виду" in p.VOICE
    assert "обговорив вплив" in p.HEADLINE_RULES
