"""Photo credits, Facebook-only retry and changing a card's photo."""
from autoposter import approval, channels, drafts
from autoposter.sources import commons_file_name


def test_commons_file_name():
    assert commons_file_name("https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Some_photo.jpg/1280px-"
                             "Some_photo.jpg") == "File:Some_photo.jpg"
    assert commons_file_name("https://upload.wikimedia.org/wikipedia/commons/a/ab/Two%20words.jpg") == \
        "File:Two words.jpg"
    assert commons_file_name("https://example.com/x.jpg") == ""


def test_facebook_comment_credits_the_photo():
    d = {"card_spec": {"credit": "Jane Doe, CC BY-SA 4.0",
                       "credit_page": "https://commons.wikimedia.org/wiki/File:X.jpg"}}
    assert "Jane Doe, CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:X.jpg" in channels.fb_comment(d)


def test_photo_request_is_recognised():
    m = approval.PHOTO_REQUEST.match
    assert m("/image Holodomor monument Winnipeg").group(1) == "Holodomor monument Winnipeg"
    assert m("фото: пам'ятник Голодомору").group(1) == "пам'ятник Голодомору"
    assert m("фото без").group(1) == "без"
    assert not m("коротше, будь ласка")


def test_facebook_retry_posts_to_facebook_only(monkeypatch):
    sent, posted = [], []
    monkeypatch.setattr(drafts, "tg", lambda method, **k: sent.append((method, k)))
    monkeypatch.setattr(drafts, "ADMIN_IDS", ["1"])
    s = {"pending": {}}
    d = {"url": "https://x/1", "text": "<b>Заголовок</b>\n\nтекст", "fb": "текст", "msgs": [[1, 2]]}
    drafts.offer_facebook_retry(s, d, Exception("token expired"))
    key = next(iter(s["fb_retry"]))
    assert sent[0][1]["reply_markup"]["inline_keyboard"][0][0]["callback_data"] == f"fbretry:{key}"
    assert "msgs" not in s["fb_retry"][key]
    monkeypatch.setattr(drafts, "post_to_facebook", lambda d: posted.append(d) or "123_456")
    monkeypatch.setattr(drafts, "learn", lambda *a, **k: None)
    assert drafts.retry_facebook(s, key) == "Published on Facebook"
    assert posted and key not in s["fb_retry"]
    assert drafts.retry_facebook(s, key) == "Already done or expired"


def test_change_photo_to_none(monkeypatch):
    made = []
    monkeypatch.setattr(drafts, "make_card", lambda card, sent: made.append(dict(card)) or "FILE2")
    s = {"pending": {"a": {"url": "u", "card": "FILE1", "card_spec": {"title": "T", "photo": "p", "credit": "c"}}}}
    assert "Нова картка" in drafts.change_photo(s, "a", "без фото")
    assert made[0].get("no_photo") and "photo" not in made[0]
    assert s["pending"]["a"]["card"] == "FILE2"


def test_card_photo_prefers_a_photo_that_fits_then_a_fresh_landmark(monkeypatch):
    from autoposter import cards, reels
    import autoposter.ai as ai
    monkeypatch.setattr(ai, "ask_claude", lambda *a, **k: "Telesat | satellite dish")
    monkeypatch.setattr(reels, "_candidates", lambda qs, avoid, per_scene=3:
                        ["https://upload.wikimedia.org/wikipedia/commons/a/ab/Dish.jpg"] if "satellite dish" in qs else [])
    monkeypatch.setattr(reels, "pick_with_eyes", lambda scenes, cands, extra="": {0: cands["p0"]})
    card = {"title": "Telesat", "kind": "news", "queries": []}
    cards.pick_card_photo(card)
    assert card["photo"].endswith("Dish.jpg")
    # nothing fits: a landmark, but not the one used on a recent card
    monkeypatch.setattr(reels, "pick_with_eyes", lambda scenes, cands, extra="": {})
    monkeypatch.setattr(cards, "commons_image", lambda q: f"https://upload.wikimedia.org/wikipedia/commons/a/ab/{q.replace(' ', '_')}.jpg")
    monkeypatch.setattr(cards, "card_photo", lambda u: u)
    monkeypatch.setattr(cards.config, "CARD", {"fallback_photos": {"news": ["Parliament Hill", "Peace Tower"]}})
    card = {"title": "x", "kind": "news", "queries": [], "avoid": ["parliament_hill.jpg"]}
    cards.pick_card_photo(card)
    assert card["photo"].endswith("Peace_Tower.jpg")


def test_digest_card_stays_a_graphic(monkeypatch):
    from autoposter import cards
    called = []
    monkeypatch.setattr(cards, "pick_card_photo", lambda card: called.append(card))
    monkeypatch.setattr(cards, "render_card", lambda card: b"")
    monkeypatch.setenv("CARDS_ALWAYS", "1")
    cards.make_card({"kind": "digest", "title": "Головне", "items": ["a"]})
    assert called == []


def test_photo_rules_forbid_other_people():
    from autoposter import cards, reels
    assert "never right" in cards.CARD_PHOTO_NOTE and "Lu Sakhno" in cards.CARD_PHOTO_NOTE
    assert "kind of person" in cards.PHOTO_QUERIES
    assert "names the person" in reels.PICK_PHOTOS
