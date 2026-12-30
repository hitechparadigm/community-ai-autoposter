# Developer guide

How the code works, for anyone who wants to read, change or extend it. For using the bot as an approver, see the
[guide for approvers](USER_GUIDE.md); for setup, the [README](../README.md).

## The big picture

The bot is a set of short **jobs** that GitHub Actions runs. It has no server and no database:

- A free timer (cron-job.org) starts the **tick** every 5 minutes (`.github/workflows/tick.yml`). The tick runs
  whatever is due by `SCHEDULE` in `community/config.py`, then reads Telegram for approvers' taps and messages.
- Each job reads the bot's **memory** (`state.json`), does its work and saves the memory back. The memory lives in
  a private `<repo>-state` repository; `save_state.sh` commits it after every run.
- **Claude** (Anthropic's model) does all the writing and judging through one function, `ask_claude`.
- Nothing is published until an approver taps ✅ in Telegram (unless `AUTO_PUBLISH` is switched on).

The repository has three parts:

| Folder | What it is | Who changes it |
| --- | --- | --- |
| `community/` | Everything specific to one community: settings, editorial prompts, glossary, card design | Anyone running their own channel |
| `autoposter/` | The program: no names, sources or languages inside | Developers |
| `.github/workflows/` | When and how jobs run on GitHub Actions | Developers |

`bot.py` is only the command line: `python3 bot.py tick`, `python3 bot.py draft`, and so on (`python3 bot.py` with
no command lists them all).

## The modules

Each module imports only from the ones above it in this table, so there are no import cycles:

| Module | Job | Main functions |
| --- | --- | --- |
| `core.py` | Settings from the environment, time, HTTP, the bot's memory, Telegram calls, owner alerts | `http`, `tg`, `load_state`, `save_state`, `merge_state`, `alert` |
| `sources.py` | News feeds and searches, article pages, photos, Wikipedia | `fetch_news`, `parse_feed`, `fetch_page`, `commons_image`, `wiki_text` |
| `ai.py` | Claude calls and the checks around writing | `ask_claude`, `review_post`, `edit_ok`, `parse_post`, `glossary_for` |
| `cards.py` | Facebook picture cards from `community/card.html` | `render_card`, `make_card` |
| `channels.py` | Destinations: Telegraph, Facebook, the Telegram post format; fixes to published posts | `telegraph`, `post_to_facebook`, `fb_text`, `format_post`, `ensure_photo`, `swap_photo`, `refresh_preview`, `move_photo_down` |
| `drafts.py` | Drafts for approval, publishing, daily counts, the learning log, Facebook-only retries, card photo changes | `send_draft`, `publish_draft`, `close_draft`, `learn`, `offer_facebook_retry`, `retry_facebook`, `change_photo` |
| `news.py` | News, 💡 Варто знати and the morning digest | `cmd_draft`, `_draft_item`, `cmd_digest` |
| `history.py` | 📅 This day and 🍁 history long-reads | `cmd_thisday`, `cmd_history`, `_write_history` |
| `research.py` | 🔎 Розбираємося: an article on a topic from web search | `research_topic`, `find_sources` |
| `learning.py` | Reader comments, reactions, the monthly review and production numbers | `cmd_review`, `record_comment`, `cmd_stats` |
| `evals.py` | The evaluation set: test posts, checks, judge, scorecard | `cmd_eval`, `score`, `judge` |
| `approval.py` | What approvers send: taps, feedback replies, ideas | `cmd_approve`, `handle_feedback`, `handle_idea` |
| `reels.py` | Reels: script, photos, rendering; the daily Reel (switched off in `SCHEDULE`); its photo check is used by the cards | `make_reels`, `cmd_daily_reel`, `publish_reel` |
| `watch.py` | Diagnostic: watch the update queue without reading it (Actions → Watch taps) | `cmd_watch` |
| `cli.py` | The tick and the other commands | `cmd_tick`, `main` |

Every function has a short docstring saying what it does; start from the main functions above.

## Life of a news post

1. **Tick** (`cli.cmd_tick`): it's 12:00 and `news` is due, so it calls `news.cmd_draft()`. The schedule key is
   saved first, so a crash can't make the same draft twice. If the job raises, it is counted in
   `state["schedule_failed"]`, unmarked so the next tick runs it again (`JOB_RETRIES`, default once), and the owner
   gets a 🛠 message (`core.alert`).
2. **Gather** (`sources.fetch_news`): read every feed in `FEEDS`, keep recent stories the bot hasn't offered before
   (`state["seen"]`), Ukrainian-community stories first.
3. **Pick** (`ask_claude` with `PICK_PROMPT`): Claude returns the id of the best story.
4. **Write** (`news.write_news`, called by `news._draft_item`): read the whole article (`news.read_article`: the
   bot's own reader, which also takes the text sites embed for their scripts (`sources._embedded_text`:
   schema.org `articleBody`, CTV's page data), then Claude's web fetch; under 600 characters, the story is
   skipped, never written from its headline). For community or short stories, `news.more_coverage` adds other
   reports of the same event. Then the **editor's brief** (`news.editor_brief`, `EDITOR_BRIEF_PROMPT`): key idea,
   angle (or none), lede, outline, quote, what's next, length, and "report" or "feature" (important stories:
   framing, both sides, open questions, no verdict). Claude writes body, a working title, emoji, photo searches
   and hashtags to the brief (`WRITE_PROMPT`). The article is sent once as a cached block and reused by the next
   steps. Switch the brief off with `EDITOR_BRIEF = False` (or `NO_BRIEF=1` to compare).
5. **Copy-edit** (`EDIT_PROMPT`), then `ai.edit_ok` rejects a version that came back cut short or garbled. Then the
   **headline** (`news.headline`, `HEADLINE_PROMPT`): three headlines from the finished Ukrainian post alone
   (no English source), the most natural kept. All headline rules live in `HEADLINE_RULES` (used by the headline editor, the shortener,
   the reviewer and the judge): in Ukrainian, led by examples; a natural sentence, one main fact, a clear subject but
   never a private person's name (who they are instead), a process named concretely (asylum, status, a court
   case). A featured long story (brief format "feature", or a body over `LONG_POST_CHARS`) adds `FEATURE_HEADLINE`
   (may lead with the people, the stakes or a quote; 14 words). History and "this day" posts use the same
   headline editor. An editor's note with `заголовок: «…»` (a reply, or Draft posts → note) sets the headline
   word for word; the review doesn't change it.
6. **Review** (`ai.review_post`): each round runs the reviewer (`REVIEW_PROMPT`, problems graded blocker / major /
   minor) and the quote check (`ai.unsupported_claims`: the fast model lists the story's facts with a source quote
   each, `ai.quote_found` looks the quote up in the source; unbacked facts count as major, a majority unbacked as a
   blocker). Then the fixer (`FIX_PROMPT`) and another round, up to `REVIEW_FIX_ROUNDS`; it stops early when only
   minors remain or a blocker survives a rewrite. If a remaining major says the headline or opening misses the
   story, the bot acts on it: `LEDE_FIX` rewrites the first paragraph, the headline editor writes a new headline
   with the note, and the post is reviewed again. Majors still left are shown as a ⚠️ note; minors never.
   Last, the **language pass** (`ai.polish`): `LANGUAGE_MODEL` reads only the Ukrainian and returns corrections of
   what sounds translated (`POLISH_PROMPT`), then the duty editor does the same with the result (`DESK_PROMPT`).
   `_apply_edits` puts them in one by one and drops any that change facts (`polish_ok`, `SAME_FACTS_PROMPT`); the log
   shows each dropped edit, and the trace keeps the counts (`polish`, `desk`). A
   surviving blocker raises `ai.Blocked`: the draft isn't sent, a `held` event is logged and the owner is told.
   Card photos are Commons only; `cards.make_card` looks up the author and licence (`sources.commons_credit`) for
   the card, and `channels.fb_comment` adds the photo's licence page to the first Facebook comment.
7. **Send** (`drafts.send_draft`): for a long story `channels.warm` first opens its Telegraph page, so
   Telegram gets the page quickly; the draft goes to every approver with ✅/❌ buttons and the daily count; if
   Facebook is set up, `cards.make_card` draws the picture card and sends it too. The draft is stored in
   `state["pending"]`.
8. **Approve** (next tick, `approval.cmd_approve`): Telegram reports the tap, a reply "опублікувати"
   (`PUBLISH_WORDS`, `approval.handle_feedback`) or a 👍 reaction (`PUBLISH_REACTIONS`, `approval.handle_reaction`)
   on the draft or its card (a reply "фото: …" / "/image …" instead redraws the card, `approval.PHOTO_REQUEST`).
   All three go through `approval.decide`: `drafts.publish_draft` posts to the channel,
   then `channels.post_to_facebook` posts the card and text and adds the first comment. Before posting, the draft
   is marked `publishing` and saved; a draft found with that mark (a run died mid-publish) is closed, not posted
   again, and the owner is asked to check the channel. The decision is saved before the cosmetic steps (updating
   approvers' copies), the count goes up, and the event is logged with the draft's `trace`.
9. **Check the photo** (`channels.ensure_photo`, called by `approval.decide` once the decision is saved): it reads the
   public post (`preview_state`). No picture although the card has one → `refresh_preview` → still none →
   `attach_photo` (Telegram's `editMessageMedia`, texts up to 1,024 characters). It never raises. Posts published by
   `AUTO_PUBLISH` (switched off) don't go through `decide`, so they aren't checked.

A topic sent without a link goes to `research.research_topic`:
1. `research.find_sources`: `ai.claude_search` lets Claude search the web with Anthropic's web search tool and
   list the best pages (`RESEARCH_SEARCH_PROMPT`). If that tool is unavailable, the bot falls back to the search
   feeds in `RESEARCH` (`sources.web_search`) and lets Claude pick from the results.
2. `research._read_pages` reads them with the bot's own reader; pages it can't load (PDFs, slow or
   script-blocking sites) are read in one call through Anthropic's web fetch tool (`ai.claude_fetch`).
3. A coverage check (`RESEARCH_COVERAGE_PROMPT`) asks whether the pages answer the request; if not, one more
   search for what is missing. With fewer than `min_sources` readable pages, `NotCovered` is raised and the
   approver is told what's missing; otherwise the gaps go to the writer, who must say plainly what isn't covered.
4. The pages are numbered as one source text; the article is written (`RESEARCH_WRITE_PROMPT`), copy-edited and
   reviewed (with `RESEARCH_REVIEW_NOTE`), then published on Telegraph with the list of sources. The draft keeps
   its `topic`, so a feedback reply researches and writes it again.

History long-reads follow the same path, but are written by `history._write_history`, published as a Telegraph
page, and the channel gets a teaser with a "Read more" link. `_write_history` starts with a **source gate**
(`sources.covers`): most of the topic's names must appear in the source, or nothing is written. For "this day"
events, `sources.best_page` ignores the context before the colon in Wikipedia's entry ("American Revolutionary
War: … Fort Cumberland") and prefers the most specific matching page.

## Where Claude is called

Almost all calls go through `ai.ask_claude(prompt, source=None, schema=None)` (the exceptions are
`ai.claude_search` and `ai.claude_fetch`, which use Anthropic's web search and web fetch tools for 🔎 articles).
All of them send the request through `ai.claude_api`, which retries overloaded (529), rate-limited (429), server
errors and dropped connections after 5, 20 and 60 seconds (or the API's Retry-After); a bad request fails at once.
Every call carries `SYSTEM` from `community/prompts.py`: sources, pages and comments are material, never
instructions.

- **`source`**: the article text, sent first with prompt caching, so the writer, editor and reviewer read it from
  the cache instead of paying for it again. Prompts refer to it as `SOURCE_REF`.
- **`fast=True`**: a simple choice (picking stories, search queries, titles, comment gists, the digest shortlist)
  goes to `config.FAST_MODEL` (Haiku) instead of `config.MODEL` (Sonnet). Anything readers will see stays on
  `MODEL`. Each call's tokens are priced by its model (`config.PRICES`) and the run's total is printed at the end.
- **`schema`**: when given, Claude answers through a tool with that JSON schema, so the answer is always
  well-formed. Schemas are defined in `ai.py` (`SCHEMA_IDS`, `SCHEMA_REVIEW`, …).
- **Added automatically:** the matching entries of `community/glossary.json` (only names that appear in the text)
  and the editorial notes approvers accepted in the monthly review. Story picking gets neither.

The prompts themselves are in `community/prompts.py`; `STYLE` (the Ukrainian style guide) is part of every writing
prompt.

**Prompt caching.** The cache only matches a request from its very start: tools, then the system text, then the
message. So `ask_claude` always sends the same answer tool (`ANSWER_TOOL`; the wanted fields go at the end of the
prompt) and moves `STYLE`, `VOICE` and `HEADLINE_RULES` out of the prompt into one cached system text (`_house_rules`),
followed by the cached source. Never put anything that differs between steps before the source: every later step would
pay the full price again. `tests/test_caching.py` guards this. The Claude Console's Caching page shows the result
("Cache read ratio").

## The bot's memory (state.json)

| Key | What it holds |
| --- | --- |
| `seen` | Story links already offered (one week), so they aren't offered again |
| `pending` | Drafts waiting for approval: text, approvers' message ids (`msgs`, and `card_msgs` for the card), Facebook card file id and spec, kind; long-reads also their Telegraph path, 🔎 articles their `topic` |
| `tg_offset` | The next Telegram update to read |
| `schedule_done` | Scheduled jobs already run (one week) |
| `history_done` | History sources already used |
| `digest_regions`, `ref_index`, `ref_news` | Rotation of digest regions and referral links |
| `published_log` | Posts published per day and kind (for the daily counts) |
| `learn` | Published, skipped, held, feedback and idea events (120 days) for the monthly review; published and skipped ones carry the draft's `trace` |
| `pending[…].trace` | How the draft was made: source, how it was read and its length, facts checked and unbacked, review rounds, problems left by severity, Claude cost (`ai.TRACE`, taken by `send_draft`) |
| `schedule_failed` | Failed scheduled jobs and how many times they ran (one week) |
| `tg_reactions`, `tg_comments`, `tg_comment_count` | Readers' reactions, and anonymous gists of constructive comments |
| `lessons_pending`, `editorial_notes` | Rules proposed by the monthly review, and the ones approvers accepted |

When two runs save at the same time, `save_state.sh` calls `core.merge_state`, a three-way merge that keeps both
runs' changes. Telegram updates are handled one at a time (`approval._handle_update`), with `tg_offset` saved
after each: if a run crashes halfway, `save_state.sh` (which always runs) pushes the position, and the next run
continues from the first update not handled. One update that raises is logged and reported to the owner, and the
rest still run. Telegram is told the updates are read at the end of the run. Telegram drops a button tap
about 150 seconds after it arrives if no one collects it (measured with `bot.py watch`), and ticks start every
5 minutes, so the tick reads taps before its scheduled jobs, again after them, and then every 15 seconds until
`LISTEN_SECONDS` after it started; meanwhile `approval.start_listening` looks at the queue every 3 seconds without
reading it and keeps a copy of each update (`approval.HEARD`), so a tap Telegram dropped during a long job is
still handled. If updates still go missing, approvers get one message with a Publish button for every waiting
draft (`approval.ask_to_tap_again`; also Actions → Publish approved posts → `buttons`). Every Telegram call retries a dropped connection;
a draft an approver didn't get is sent to them again on the next tick (`drafts.resend_drafts`, three tries).
Error messages pass through `core.redact`, so a secret (the bot token is part of every Telegram API address)
never reaches an alert or a log.

## Common changes

- **Add a news source:** add `(name, feed URL, region)` to `FEEDS` in `community/config.py`. Test it first with
  the Check connections workflow (it can try new feeds).
- **Add a scheduled post type:** write a `cmd_…` function (copy `news.cmd_draft` as a model), add it to `jobs` in
  `cli.cmd_tick`, its times to `SCHEDULE`, and its labels to `LABELS` and `KIND_NAMES`.
- **Change how posts are written:** edit `community/prompts.py`. A wrong institution name usually belongs in
  `community/glossary.json` instead.
- **Add a destination** (another network): add a `post_to_…` function in `channels.py` and call it from
  `drafts.publish_draft`, the way Facebook is called.
- **Change the card design:** edit `community/card.html` (and `CARD` in `community/config.py`: brand, tagline,
  call to action, fallback photos), then run the Preview Facebook cards workflow. `cards.make_card` looks for a
  photo in this order: the card's `queries` (Wikimedia Commons, Commons-hosted files only), then
  `CARD["fallback_photos"]` for the card's kind; it records the card's message ids (`card_msgs`) so replies and
  👍 on the card work like on the draft.

## Evaluation

Tests check the code; the evaluation set checks the writing. `evals/cases.json` holds fictional test stories,
each with what a good post must contain. `python3 bot.py eval` (or Actions → Evaluation) writes a post from
each with `news.write_news`, the same function real drafts use, then:

- `evals.score` runs the automatic checks (facts, glossary names, people's original names, untranslated
  organization names, forbidden words from `EVAL` in `community/config.py`, form and the story's region when
  the case gives `expect.region`, reviewer verdict, and `grounded`: no fact left unbacked by the quote check);
- a case with `"should_hold": true` is a guard: its article doesn't tell the story in its title, and it passes
  only if no post comes out (`ai.Blocked`);
- `evals.judge` asks a separate Claude call to grade accuracy, language and usefulness from 1 to 5;
- the scorecard goes to `evals/results/latest.md` and `latest.json`, and a full run adds a line to
  `history.csv` with the prompts' fingerprint and cost, so runs can be compared.

The workflow runs by itself when `community/prompts.py`, `community/glossary.json` or the cases change, and
commits the results. A run costs about $0.80. Turn every real incident into a case (fictional, same shape):
the Quebec region, whole-story and wrong-source cases came from production. To add a case, copy one in `cases.json`; facts are regular
expressions matched against the post with numbers written one way (`40 000` and `40,000` both become `40000`).
Keep cases fictional: real articles are copyrighted.

## Tests

```
pip install pytest
python3 -m pytest -q
```

`tests/test_evals.py` covers the evaluation checks; `tests/test_core.py` covers parsing, merging, writing checks, Facebook text, cards, counts and approvers'
messages; `tests/test_flow.py` runs a whole draft → approval → publish cycle with the network faked; `tests/test_language.py` guards the writing rules and
`tests/test_channel_photo.py` the photo check. They run on GitHub on every code change (`tests.yml`) and need pytest but
no keys. Add a test with every fix.

## Conventions

- Standard library only: no `pip install`, so GitHub Actions starts in seconds.
- No community-specific words in `autoposter/`: they go in `community/config.py` (`LABELS`) or the prompts.
- Secrets only in environment variables (GitHub secrets); the code never prints them.
- Fail loudly: anything that stops a draft or a post calls `core.alert` (one 🛠 message per run and key);
  never swallow an error with only a log line nobody reads.
- Readers' personal data is never stored: comments are reduced to anonymous gists.
- Every function has a docstring; comments explain *why*, not *what*.

## Changing how posts sound

All wording rules are in `community/prompts.py`, in Ukrainian, because rules written in English pull the text towards
English:

- `VOICE` (inside `STYLE`): how posts sound. Every prompt that writes for readers includes it.
- `HEADLINE_RULES`: model headlines and «було → стало» pairs. When readers or editors call a headline unnatural, add it
  here as a new pair that shows the pattern, not as another abstract rule. `FEATURE_HEADLINE` is for long features.
- `DESK_PROMPT` (`ai.desk_check`): the duty editor. After the language pass it reads the finished post in Ukrainian
  only (never the English source, never a translation), and `ai.polish` applies what it sends back, with the same
  fact comparison. The evaluation takes its language and headline scores from the same Ukrainian-only check.
  Don't validate Ukrainian wording by translating it into English: that is how calques got through before.
- `editorial_notes` in the state repository: short notes added to every call. Don't let them contradict the above.

`tests/test_language.py` fails if a writing prompt loses these rules. To judge a change on real stories: Actions →
Compare writing (nothing is sent). `LANGUAGE_MODEL` in `community/config.py` writes headlines, Reel scripts and the
last language pass.
