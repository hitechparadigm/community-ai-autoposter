"""End-to-end flow with the network faked: a news draft is written, sent for approval, approved and published."""
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.parse
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from autoposter import approval, core, drafts, news  # noqa: E402
from community import config  # noqa: E402

RSS = """<rss><channel><item><title>Ottawa pauses refugee program</title>
<link>https://globalnews.ca/news/1/pause/</link><description>The federal government paused a program.</description>
<pubDate>{date}</pubDate></item></channel></rss>"""
ARTICLE = "<html><body><article>" + "<p>" + ("The federal government paused the program today. " * 30) + "</p></article></body></html>"


class FakeNet:
    def __init__(self):
        self.telegram, self.updates = [], []

    def __call__(self, req, timeout=0):
        url = req.full_url if hasattr(req, "full_url") else req
        body = json.loads(req.data) if getattr(req, "data", None) else {}
        if "api.anthropic.com" in url:
            return self.claude(body)
        if "api.telegram.org" in url:
            method = url.rsplit("/", 1)[1]
            self.telegram.append((method, body))
            result = self.updates if method == "getUpdates" else {"message_id": len(self.telegram)}
            if method == "getUpdates":
                self.updates = []
            return self.reply({"ok": True, "result": result})
        if url.endswith("/feed/") or "rss" in url or "outboundfeeds" in url or "bing.com" in url:
            date = core.now().strftime("%a, %d %b %Y %H:%M:%S GMT")
            return self.reply(RSS.format(date=date).encode() if "globalnews.ca/canada" in url else b"<rss/>", raw=True)
        return self.reply(ARTICLE.encode(), raw=True)

    def claude(self, body):
        content = body["messages"][0]["content"]  # the wanted fields are listed at the end of the prompt
        task = content if isinstance(content, str) else content[-1]["text"]
        props = json.loads(task.rsplit("\n", 1)[1])["properties"] if body.get("tools") else {}
        if "ids" in props:
            data = {"ids": [0]}
        elif "verdict" in props:
            data = {"verdict": "ok", "problems": []}
        elif "id" in props:
            data = {"id": None}
        else:
            data = {"title": "Оттава призупинила програму", "body": "Федеральний уряд призупинив програму сьогодні. "
                    "Це стосується спонсорів.", "image_query": "", "emoji": "🛂"}
        content = [{"type": "tool_use", "name": "answer", "input": data}]
        return self.reply({"content": content, "usage": {}})

    @staticmethod
    def reply(data, raw=False):
        payload = data if raw else json.dumps(data).encode()
        r = io.BytesIO(payload)
        r.__enter__ = lambda *a: r
        r.__exit__ = lambda *a: None
        return r


class Flow(unittest.TestCase):
    def test_draft_then_publish(self):
        net = FakeNet()
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch("urllib.request.urlopen", net), \
                mock.patch.object(core, "STATE_FILE", os.path.join(tmp, "state.json")), \
                mock.patch.object(core, "TG_TOKEN", "t"), \
                mock.patch.object(news, "ADMIN_IDS", ["1"]), mock.patch.object(drafts, "ADMIN_IDS", ["1"]), \
                mock.patch.object(approval, "ADMIN_IDS", ["1"]), mock.patch.object(core, "ADMIN_IDS", ["1"]), \
                mock.patch("autoposter.ai.ANTHROPIC_KEY", "k"), \
                mock.patch.object(config, "FEEDS", [("Global News", "https://globalnews.ca/canada/feed/", "Canada")]):
            news.cmd_draft()
            s = core.load_state()
            self.assertEqual(len(s["pending"]), 1)
            did, d = next(iter(s["pending"].items()))
            self.assertIn("🛂 Оттава призупинила програму", d["text"])
            self.assertIn("📊", [b for m, b in net.telegram if m == "sendMessage"][0]["text"])

            net.updates = [{"update_id": 10, "callback_query": {"id": "q", "from": {"id": 1, "first_name": "D"},
                                                                 "data": f"pub:{did}"}}]
            approval.cmd_approve()
            s = core.load_state()
            self.assertEqual(s["pending"], {})
            channel_posts = [b for m, b in net.telegram if m == "sendMessage" and b.get("chat_id") == config.CHANNEL]
            self.assertEqual(len(channel_posts), 1)
            self.assertEqual(s["learn"][-1]["event"], "published")
            self.assertEqual(s["tg_offset"], 11)

    def test_a_tap_telegram_dropped_is_handled_from_the_listeners_copy(self):
        net = FakeNet()
        with tempfile.TemporaryDirectory() as tmp, self._env(net, tmp):
            s = core.load_state()
            s["tg_offset"] = 50
            s["pending"]["abc"] = {"created": core.now().isoformat(), "text": "<b>T</b>", "url": "https://x/1",
                                   "msgs": []}
            core.save_state(s)
            approval.HEARD[50] = {"update_id": 50, "callback_query": {"id": "q", "from": {"id": 1, "first_name": "D"},
                                                                      "data": "skip:abc"}}
            net.updates = []  # Telegram already dropped it
            try:
                approval.cmd_approve()
            finally:
                approval.HEARD.clear()
            s = core.load_state()
            self.assertNotIn("abc", s["pending"])
            self.assertEqual(s["tg_offset"], 51)

    def _env(self, net, tmp):
        """The same fakes as above, as one context manager stack."""
        import contextlib
        st = contextlib.ExitStack()
        for cm in (mock.patch("urllib.request.urlopen", net),
                   mock.patch.object(core, "STATE_FILE", os.path.join(tmp, "state.json")),
                   mock.patch.object(core, "TG_TOKEN", "t"), mock.patch.object(news, "ADMIN_IDS", ["1"]),
                   mock.patch.object(drafts, "ADMIN_IDS", ["1"]), mock.patch.object(approval, "ADMIN_IDS", ["1"]),
                   mock.patch.object(core, "ADMIN_IDS", ["1"]), mock.patch("autoposter.ai.ANTHROPIC_KEY", "k"),
                   mock.patch.object(config, "FEEDS", [("Global News", "https://globalnews.ca/canada/feed/", "Canada")])):
            st.enter_context(cm)
        return st

    def test_a_failing_update_doesnt_block_the_rest(self):
        net = FakeNet()
        with tempfile.TemporaryDirectory() as tmp, self._env(net, tmp):
            news.cmd_draft()
            did = next(iter(core.load_state()["pending"]))
            net.updates = [{"update_id": 20, "message": {"chat": {"type": "private"}, "from": {"id": 1}}},
                           {"update_id": 21, "callback_query": {"id": "q", "from": {"id": 1, "first_name": "D"},
                                                                "data": f"pub:{did}"}}]
            with mock.patch.object(approval, "handle_feedback", side_effect=RuntimeError("boom")):
                approval.cmd_approve()
            s = core.load_state()
            self.assertEqual(s["pending"], {})          # the tap after the failing message still published
            self.assertEqual(s["tg_offset"], 22)
            alerts = [b for m, b in net.telegram if m == "sendMessage" and "🛠" in b.get("text", "")]
            self.assertTrue(alerts)                     # and the owner heard about the failure

    def test_no_double_post_after_a_crash_while_publishing(self):
        net = FakeNet()
        with tempfile.TemporaryDirectory() as tmp, self._env(net, tmp):
            news.cmd_draft()
            s = core.load_state()
            did = next(iter(s["pending"]))
            s["pending"][did]["publishing"] = "2026-01-01T00:00:00"  # an earlier run died mid-publish
            core.save_state(s)
            net.updates = [{"update_id": 30, "callback_query": {"id": "q", "from": {"id": 1, "first_name": "D"},
                                                                "data": f"pub:{did}"}}]
            approval.cmd_approve()
            posts = [b for m, b in net.telegram if m == "sendMessage" and b.get("chat_id") == config.CHANNEL]
            self.assertEqual(posts, [])
            self.assertEqual(core.load_state()["pending"], {})

    def test_missing_updates_are_reported(self):
        net = FakeNet()
        with tempfile.TemporaryDirectory() as tmp, self._env(net, tmp):
            s = core.load_state()
            s["tg_offset"] = 40
            core.save_state(s)
            net.updates = [{"update_id": 44, "message_reaction_count": {"message_id": 1, "reactions": []}}]
            approval.cmd_approve()
            alerts = [b["text"] for m, b in net.telegram if m == "sendMessage" and "🛠" in b.get("text", "")]
            self.assertTrue(any("2,5 хв" in a for a in alerts))
            self.assertEqual(core.load_state()["tg_offset"], 45)

    def test_an_approver_who_missed_a_draft_gets_it(self):
        net = FakeNet()
        with tempfile.TemporaryDirectory() as tmp, self._env(net, tmp):
            news.cmd_draft()
            s = core.load_state()
            did = next(iter(s["pending"]))
            s["pending"][did]["msgs"] = []          # the connection dropped when it was sent
            core.save_state(s)
            net.telegram.clear()
            approval.cmd_approve()
            sent = [b for m, b in net.telegram if m == "sendMessage" and b.get("chat_id") == "1"]
            self.assertTrue(any("reply_markup" in b for b in sent))
            self.assertEqual(len(core.load_state()["pending"][did]["msgs"]), 1)


if __name__ == "__main__":
    unittest.main()
