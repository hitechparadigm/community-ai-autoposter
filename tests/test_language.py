"""The language pass: better Ukrainian, same facts; and editorial notes that stay changed."""
import json

import pytest

from autoposter import ai, core


@pytest.fixture(autouse=True)
def model(monkeypatch):
    monkeypatch.setattr(ai.config, "LANGUAGE_MODEL", "m", raising=False)


def answer(monkeypatch, new, changed=()):
    monkeypatch.setattr(ai, "ask_claude", lambda *a, **k: json.dumps({"awkward": ["x"], **new}, ensure_ascii=False))
    monkeypatch.setattr(ai, "_changed_facts", lambda old, new_: changed)


OLD = {"title": "США схвалили продаж 16 Black Hawk, але угоди ще немає",
       "body": "США схвалили запит Канади на купівлю 16 гелікоптерів Black Hawk приблизно за 1,8 млрд доларів."}


def test_better_wording_is_kept(monkeypatch):
    new = {"title": "США дозволили продати Канаді 16 гелікоптерів Black Hawk",
           "body": "США дозволили продати Канаді 16 гелікоптерів Black Hawk. Коштуватимуть вони близько 1,8 млрд доларів."}
    answer(monkeypatch, new)
    assert ai.polish(OLD, ("title", "body")) == new


@pytest.mark.parametrize("body", [
    "США дозволили продати Канаді 18 гелікоптерів Black Hawk приблизно за 1,8 млрд доларів, повідомив уряд.",   # number
    "США дозволили продати Канаді 16 гелікоптерів Black Hawk компанії Sikorsky за 1,8 млрд доларів, це так.",  # name
])
def test_changed_facts_are_refused(monkeypatch, body):
    answer(monkeypatch, {"title": OLD["title"], "body": body})
    assert ai.polish(OLD, ("title", "body")) == OLD


def test_a_changed_meaning_is_refused_and_errors_cost_nothing(monkeypatch):
    new = {"title": "Канада купує гелікоптери Black Hawk", "body": OLD["body"].replace("схвалили", "підтримали")}
    for changed in (["угоду підписано"], None):   # a changed fact, or no answer: the checked text stays
        answer(monkeypatch, new, changed)
        assert ai.polish(OLD, ("title", "body")) == OLD

    def boom(*a, **k):
        raise RuntimeError("overloaded")
    monkeypatch.setattr(ai, "ask_claude", boom)
    assert ai.polish(OLD, ("title", "body")) == OLD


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


def test_a_refused_rewrite_gets_a_second_try_with_the_reason(monkeypatch):
    good = {"title": "США дозволили продати Канаді 16 гелікоптерів Black Hawk", "body": OLD["body"]}
    bad = {"title": "Канада купила 16 гелікоптерів Black Hawk", "body": OLD["body"]}
    prompts, answers = [], iter([bad, good])

    def fake(prompt, **k):
        prompts.append(prompt)
        return json.dumps(next(answers), ensure_ascii=False)
    monkeypatch.setattr(ai, "ask_claude", fake)
    monkeypatch.setattr(ai, "_changed_facts", lambda o, n: ["купівля ще не відбулася"] if n == bad else [])
    assert ai.polish(OLD, ("title", "body")) == good
    assert "купівля ще не відбулася" in prompts[1]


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


def test_the_duty_editor_sees_only_ukrainian_and_sends_fixes_back(monkeypatch):
    calls = []
    monkeypatch.setattr(ai.config, "LANGUAGE_MODEL", "m")
    monkeypatch.setattr(ai, "_polish", lambda post, keys, extra="": calls.append(extra) or {**post, "title": f"v{len(calls)}"})
    seen = {}
    monkeypatch.setattr(ai, "ask_claude", lambda prompt, **k: seen.update(k, prompt=prompt) or
                        '{"fixes": ["«обговорював» → «обговорив»"], "language": 3, "headline": 2}')
    out = ai.polish({"title": "т", "body": "б"}, ("title", "body"))
    assert out["title"] == "v2" and "«обговорив»" in calls[1]
    assert not seen.get("source") and '"body"' in seen["prompt"]
