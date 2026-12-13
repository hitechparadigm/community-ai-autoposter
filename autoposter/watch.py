"""Diagnostic: watch the bot's update queue for a few minutes WITHOUT reading it, to see whether taps arrive and
whether anything else takes them. getUpdates without an offset never marks updates as read."""
import time

from .core import tg
from .approval import ALLOWED_UPDATES


def cmd_watch(minutes=12):
    me = tg("getMe")
    hook = tg("getWebhookInfo")
    print(f"bot @{me['username']} id {me['id']}; webhook: {hook.get('url') or 'none'}; "
          f"allowed: {hook.get('allowed_updates')}; waiting: {hook.get('pending_update_count')}")
    seen = {}
    end = time.time() + minutes * 60
    while time.time() < end:
        try:
            peek = tg("getUpdates", timeout=0, limit=100, allowed_updates=ALLOWED_UPDATES)
        except Exception as e:
            print(f"{time.strftime('%H:%M:%S')} getUpdates FAILED: {e}")  # 409 = another program is long-polling
            time.sleep(5)
            continue
        ids = {u["update_id"]: u for u in peek}
        for i, u in ids.items():
            if i not in seen:
                kind = "/".join(k for k in u if k != "update_id")
                extra = ""
                if "callback_query" in u:
                    q = u["callback_query"]
                    extra = f" data={q.get('data')} from={q['from']['id']}"
                print(f"{time.strftime('%H:%M:%S')} NEW {i} {kind}{extra}")
                seen[i] = time.time()
        for i in list(seen):
            if i not in ids and seen[i]:
                print(f"{time.strftime('%H:%M:%S')} GONE {i}: read by something else ({time.time() - seen[i]:.0f}s after it arrived)")
                seen[i] = 0
        time.sleep(3)
    print("done; still waiting:", sorted(i for i, t in seen.items() if t))
