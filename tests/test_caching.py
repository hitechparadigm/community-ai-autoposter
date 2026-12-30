"""Prompt caching only works if every step's request starts the same way: tools, system text, source."""
import json

import pytest

from autoposter import ai
from community import prompts as p


@pytest.fixture
def sent(monkeypatch):
    bodies = []

    def api(body, **k):
        bodies.append(body)
        return {"content": [{"type": "tool_use", "input": {"title": "т", "body": "б"}}], "usage": {}}
    monkeypatch.setattr(ai, "claude_api", api)
    monkeypatch.setattr(ai, "ANTHROPIC_KEY", "k")
    monkeypatch.setattr(ai, "_NOTES", [])
    return bodies


def start(body):
    """What comes before the step's own instructions."""
    c = body["messages"][0]["content"]
    return json.dumps([body["model"], body["tools"], body["system"], c[0] if isinstance(c, list) else ""])


def test_every_step_with_the_same_source_starts_the_same(sent):
    for prompt, schema in ((p.EDITOR_BRIEF_PROMPT, ai.SCHEMA_IDS), (p.WRITE_PROMPT, ai.schema_post(("title", "body"))),
                           (p.EDIT_PROMPT, ai.schema_post(("title",))), (p.REVIEW_PROMPT, ai.SCHEMA_REVIEW)):
        ai.ask_claude(prompt, source="S" * 50, schema=schema)
    assert len({start(b) for b in sent}) == 1
    assert p.STYLE in sent[0]["system"][0]["text"] and p.HEADLINE_RULES in sent[0]["system"][0]["text"]
    task = sent[1]["messages"][0]["content"][-1]["text"]
    assert p.STYLE not in task and '"body"' in task  # the rules once, at the start; the wanted fields in the task


def test_the_ukrainian_readers_share_their_rules(sent, monkeypatch):
    monkeypatch.setattr(ai.config, "LANGUAGE_MODEL", "opus-x")
    for prompt in (p.HEADLINE_PROMPT, p.POLISH_PROMPT, p.DESK_PROMPT):
        ai.ask_claude(prompt, schema=ai.SCHEMA_DESK, model="opus-x")
    assert len({start(b) for b in sent}) == 1 and p.VOICE in sent[0]["system"][0]["text"]
    assert "SOURCE TEXT:" not in json.dumps(sent)


def test_answers_are_put_in_the_wanted_shape():
    assert ai._unwrap({"answer": {"edits": []}}, ai.SCHEMA_EDITS) == {"edits": []}
    assert ai._unwrap({"edits": '[{"old": "a", "new": "b"}]'}, ai.SCHEMA_EDITS) == {"edits": [{"old": "a", "new": "b"}]}
    assert ai._unwrap({"ids": [1]}, ai.SCHEMA_IDS) == {"ids": [1]}
