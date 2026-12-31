# Community AI Autoposter

**An AI editorial assistant for community news channels**, reusable for any community or language. It runs the Telegram channel
"Ukrainian Canada" ([@UkrainianCanada](https://t.me/UkrainianCanada)), about 17,000 Ukrainians living in
Canada: every day it finds the news and history that matter to this community, writes posts in literary
Ukrainian with Claude, and sends each one to human editors for one-tap approval before anything is published.
Any other community can run its own channel by changing two settings files (see
[Reusable for any community](#reusable-for-any-community)).

The channel itself is in Ukrainian; this README is in English. Ukrainian words appear below only where they are
literally what the bot writes, with a translation. The post types are called here by English names:

| In this README | In the channel |
|---|---|
| News | (topic emoji + headline) |
| 🗞 Morning digest ("Yesterday in Canada") | 🗞 Головне в Канаді за вчора |
| 💡 Good to Know (a practical story with tips) | 💡 Варто знати |
| 📅 This Day in Canadian History | 📅 Цей день в історії Канади |
| 🍁 Canadian History (long-read) | 🍁 Історія Канади |
| 🔎 Explainer (on request, from web research) | 🔎 Розбираємося |

**Live demo:** [t.me/UkrainianCanada](https://t.me/UkrainianCanada)

**Approving posts?** Start with the [guide for approvers](docs/USER_GUIDE.md): drafts, replies with feedback, sending your own links and ideas. **Changing the code?** See the [developer guide](docs/DEVELOPER_GUIDE.md).

### What it does

**Canada first.** The channel covers Canadian news, history and events, and the Ukrainian-Canadian community's
news, history and events. News from Ukraine or elsewhere abroad goes in only with a Canadian angle (Canada's aid
or decisions, Canadian politicians, Ukrainian Canadians involved): feeds from abroad pass only stories that
mention Canada (`REGIONS_NEED_CANADA`), and the story picker is told the same.

- **News, 5 times a day.** Reads ~50 Canadian feeds (CBC, Global News and CTV News for every province and territory,
  Postmedia papers, Ukrainian-Canadian outlets, community organizations and churches, plus news searches that
  find Ukrainian-Canadian stories in any outlet), puts Ukrainian-community stories first, and writes a short,
  self-contained post in Ukrainian from the full article.
- **💡 Good to Know, daily.** One practical story readers can learn from (scams, surprise charges, children's
  spending online, banking, tenant and consumer rights) with 3-5 steps on what to do; the reviewer checks the
  steps for accuracy and invented specifics.
- **Morning digest.** Yesterday's key national stories, rotating provincial highlights, community news and
  "what happens today", each item linked to its source, with a mix of outlets.
- **Canadian history.** A daily "This day in Canadian history" post and a history long-read, published as
  Telegraph articles (Instant View in Telegram), grounded in Canadian archives and encyclopedias.
- **Articles on request.** An editor can send the bot a topic in plain words; it searches the web (official
  sites first, then media and forums), reads the best pages and writes a 🔎 Explainer long-read with its
  list of sources, checked like every other post.
- **Human in the loop.** Every draft goes to the editors in Telegram with ✅ / ❌ (or a reply "опублікувати" ("publish") /
  a 👍 reaction if a tap doesn't get through); nothing is published without approval (optional timed
  auto-publish per post type). Approved posts also go to the Facebook Page.

### Engineering highlights

- **Writer, copy editor, reviewer.** Claude (Anthropic's AI model, used through the Claude API) writes; a separate
  "copy editor" pass checks language and verifies every name, number and date against the source; then a
  "reviewer" agent checks the result against the source (on topic, facts, repetition, completeness, language),
  fixes it with its own notes and checks again. Problems are graded: **blockers** (wrong topic, an invented
  central claim) stop the draft from being sent at all, **majors** are shown to the editors, **minors** are fixed
  quietly. Output that comes back cut off or garbled is rejected and regenerated. A Ukrainian style guide (no
  russianisms or calques, Canadian terminology, typography) is part of every prompt.
- **Written like a newsroom.** Before anything is written, a desk-editor step makes the editor's brief: the
  story's key idea (the tension, stakes or human reaction that made it news), an honest angle for the readers (or
  none), the lede, the order, the quote that carries it, what's next, and whether it deserves a short or a full
  post. The writer writes to the brief, a headline editor writes three headlines from its key idea and keeps the
  best, and the reviewer checks the headline and opening tell that story. Headline rules live in one place
  (`HEADLINE_RULES`): written in Ukrainian and led by examples: one natural sentence, one main fact, a finished thought (no «X, але Y», no label with a colon;
  never a private person's name, a process such as asylum named concretely). When the reviewer says the headline or
  opening misses the story, the bot rewrites them with its note and reviews again.
  Featured long stories (a feature, or long enough for Instant View) get a stronger headline (`FEATURE_HEADLINE`):
  it may lead with the people, the stakes or a quote, and is still a complete statement. Measured on the evaluation set (same code, with and without the brief): headline 3.08 → 3.25,
  story 3.25 → 3.42, usefulness 3.58 → 3.67, language 4.00 → 4.08 (judge, out of 5), about 3 cents more per post.
- **Natural Ukrainian: a last reader who never sees the English.** Every earlier step works with the English
  article in view, and the text drifts towards it. So a finished post (news, history, topic articles, digest lines)
  goes to a literary editor (`ai.polish`, `POLISH_PROMPT`, the stronger `LANGUAGE_MODEL`) that sees only the
  Ukrainian text and corrects what sounds translated. Headlines are also written from the Ukrainian post alone.
  Then a duty editor (`desk_check`) reads the result, again in Ukrainian only: verb aspect, the news in the first
  sentence, calques. Both return only corrections ("this phrase → that one"), and code puts them in one by one
  (`_apply_edits`): an edit with a new number or name (`polish_ok`), or one that a comparison finds changes the
  meaning, is dropped, and the others stay. Retyping the whole post for a few phrases cost a third more per post.
  `LANGUAGE_MODEL = ""` turns it off; Actions → Compare writing shows real articles with and without it.
- **Facts checked by code, not only by a model.** A model reviewing a model shares its blind spots, so each fact
  about the story must come with the source sentence that says it, and plain code checks that the sentence really
  is in the source. Unbacked facts go back to the fixer; when most of them are unbacked, the post isn't telling
  this source's story and is held back. Before writing, a **source gate** checks the page covers the topic at all
  (a general "American Revolutionary War" page can't tell the story of one siege).
- **Structured outputs through tool use.** Every answer the code relies on (picks, posts, review verdicts, the
  digest) comes back through Claude's tool use with a JSON schema, so it is always well-formed: no text parsing
  guesswork and no retries for broken JSON.
- **Token-efficient.** The source article is sent once as a cached block and reused by the writer, copy editor,
  reviewer and fixer (prompt caching), and headline lists for story picking are trimmed. Each run's log ends with
  a "Claude usage" line (input, cache write, cache read, output tokens).
- **Source-grounded content.** Posts use only facts from the fetched article (read in full; a story whose
  article can't be read is skipped rather than written from its headline). When the story is about the Ukrainian
  community or the article is short, Claude searches the web for other reports of the same event (organizers'
  pages, other outlets, Ukrainian media) and the post tells the whole story from all of them, each linked under
  the post (`MORE_COVERAGE`). A news post longer than `LONG_POST_CHARS` (1,300 characters) goes to Telegram as a
  teaser with "Read more" (the whole story on a Telegraph page, opened in Instant View) and to Facebook in full; history prefers Canadian
  institutions (Dictionary of Canadian Biography, Library and Archives Canada, CBC Archives, provincial
  societies), with Wikipedia only as a fallback. Images are checked to be real photos (not logos or banners),
  with freely licensed Wikimedia Commons photos as a fallback.
- **Serverless and free to run.** GitHub Actions jobs started every 5 minutes by a free external timer, Telegram
  Bot API, Telegraph API and the Facebook Graph API. The bot's memory is a JSON file in a separate private
  repository (drafts and reader data stay private), with a three-way merge so overlapping runs never lose a
  draft. No servers, no third-party Python packages.
- **Fails loudly, recovers by itself.** Claude API calls retry with backoff on overload or rate limits (honouring
  Retry-After); a failed scheduled job runs again on the next tick. Telegram updates are handled one at a time with
  the read position saved after each, so a crash loses no approval and repeats none; a draft is marked while it is
  being published, so it can never go out twice. Job errors, publishing failures and held-back drafts send the
  owner a Telegram message. Articles, pages and comments are treated as material, never as instructions (system
  prompt).
- **Traceable.** Each draft carries a trace: source and how it was read, facts checked, review rounds, cost.
  The monthly results report averages them.
- **Modular and tested.** A small package with one job per module (below) and layered imports with no cycles;
  unit tests plus an end-to-end test (draft → approval → publish with the network faked) run on every push.
- **Measured, not guessed.** An evaluation set of test stories runs whenever the prompts or glossary change:
  automatic checks plus an independent Claude judge, with cost per post (see [Results](#results)).
- **Configurable, not hard-coded.** Sources, schedules, approvers, referral offers and publishing rules live in
  `community/config.py`; all editorial instructions live in `community/prompts.py`, so the same code can serve another community.

## Results

**Evaluation** ([full scorecard](evals/results/latest.md), [history of runs](evals/results/history.csv)).
Fourteen fictional test stories (`evals/cases.json`: news, community and 💡 Good to Know, each built around the
rules that are easy to break, plus regression cases rewritten from real incidents) go through the same editor's
brief → write → copy-edit → headline → review pipeline as real drafts. Each post is then
checked automatically and graded by a separate Claude call acting as a judge:

| Automatic check | What it verifies |
|---|---|
| facts | Key numbers, dates and places from the story are in the post (in any grammatical form) |
| glossary | Every institution in the story uses its established Ukrainian name (any grammatical case) |
| people | People's names keep the original spelling in brackets |
| names_kept | Organization names follow the naming rule (original name kept where it must be); known wrong forms don't appear |
| language | No russianisms or calques from the style guide's list; no letters of other alphabets |
| form | Headline length, post length, no broken words or stray links, ends with a full sentence |
| reviewer | The reviewer agent found nothing left to show the editors |
| grounded | Every fact about the story is backed by a sentence found in the source |

Regression cases from production: a story set in Quebec reported by a Saskatchewan outlet (the card tag must
follow the story), a long article whose key facts come at the end (the post must tell the whole story), and a
**guard case** whose article doesn't tell the story in its headline (like the Fort Cumberland post written from a
general war overview): the only correct result is that no draft is sent.

The judge scores accuracy, language, usefulness, headline (does it state the story's key idea) and story (told
like a good newsroom would) from 1 to 5 (5 = would publish unchanged). A regression case from 5 December (a
company offering landowners money, modelled on the Alto story) checks the headline carries the conflict and an
unfamiliar company name is described.

What the evaluation changed. The first runs passed 4-5 of 9 posts on every check. The judge's notes showed that
the 💡 Good to Know "what to do" lists repeated the story and added specifics not in the source, that some
headlines ran over 12 words, and that the naming rule left museums ambiguous. Fixes: advice moved out of the story
into the tips, a tips check that sees the article, a one-call headline shortener, short forms after an
institution's first mention, and a clear rule for public institutions. Latest run (29 November 2026, model
`claude-sonnet-5-5`, with the quote check and graded review): **all automatic checks 100%** including
grounded, the guard case held back, 6 of 12 passing everything (the others only scored 3 from the judge,
mostly for usefulness), judge average 3.8 accuracy, 3.9 language, 3.7 usefulness, about **$0.07 per post** for
the whole pipeline. Every run is in [history.csv](evals/results/history.csv); with twelve cases, one post moves a
rate by about 7 points, so compare trends rather than single runs. Latest comparison (6 December, same code,
with and without the editor's brief): headline 3.08 → 3.25, story 3.25 → 3.42, 2 → 3 of 13 posts passing
everything. Run it yourself: `python3 bot.py eval`, or Actions → Evaluation.

**In production** ([monthly numbers](docs/RESULTS.md)). Posts published per type, the share of drafts editors
approve, how often they ask for a rewrite, and reader reactions per post on Telegram and Facebook, refreshed
monthly by the Results workflow from the bot's learning log (which started on 26 November 2026). The channel
has about 17,000 subscribers; single Facebook posts have reached about 5,000 views.

### Reusable for any community

Nothing specific to this channel is hard-coded: the code (`autoposter/`) contains no names, sources, languages, countries or
time zones. Everything specific to a community lives in one folder, `community/`. Anyone with the same use case
(a community channel on Telegram and/or a Facebook Page) can fork the repo and change only that folder:

| Change | In |
|---|---|
| Telegram channel, bot name, time zone, approvers' auto-publish rules, model, limits | `community/config.py` |
| News feeds and regions; which stories count as community news (`COMMUNITY_WORDS`, `COMMUNITY_REGIONS`) | `community/config.py` |
| History sources, "people of the day" page, community-history day and sources, Wikipedia language | `community/config.py` |
| Fixed words in posts (headers, "Source", "Read more", month names) and the language of the channel | `community/config.py` → `LABELS`, `MONTHS` |
| Referral offers | `community/config.py` → `REFERRALS` |
| Audience, what counts as important, length and structure of posts, style guide for the language | `community/prompts.py` |
| Run times (local time zone, `TIMEZONE`) | `community/config.py` → `SCHEDULE` |
| Established names in the channel's language (institutions, organizations, peoples) | `community/glossary.json` |
| Facebook card design | `community/card.html` |
| Bot token, approvers, API and Facebook keys | GitHub secrets |

Examples: a Polish- or Filipino-Canadian channel, a city news channel for newcomers, a diaspora in another
country, a university or church community, a professional association. Facebook is optional; the history
columns can use any country's archives, or be switched off by removing their schedules.

**Stack:** Python 3 (standard library only) · Claude API (Claude Sonnet 5.5 writes; Claude Haiku 5.5 picks) · GitHub Actions · Telegram Bot API ·
Telegraph API · Facebook Graph API · RSS/Atom

## How it works

```mermaid
flowchart LR
    T["⏱ cron-job.org<br/>every 5 min<br/>(+ GitHub schedule as backup)"]
    subgraph Sources
        N["News feeds<br/>CBC · Global News · CTV · Postmedia<br/>New Pathway · UCC · CUF · churches · news search"]
        H["History sources<br/>CBC Archives · LAC · DCB<br/>provincial sites · Wikipedia"]
    end
    subgraph GH["GitHub Actions"]
        K["tick.yml → autoposter (cli)<br/>runs what's due by SCHEDULE<br/>(local time, catches up late runs)"]
        D["news · Good to Know · digest<br/>this day · history · explainers · monthly review"]
        P["approvals: taps, feedback,<br/>ideas → publish"]
        S[("state.json in a private<br/>-state repo: seen stories,<br/>drafts, learning log")]
    end
    C["Claude API<br/>pick → editor's brief → write → copy-edit<br/>→ headline → review (fix, flag or hold)<br/>+ glossary, editorial notes"]
    TG["Telegraph<br/>long-read articles"]
    A["Approvers in Telegram<br/>✅ Publish / ❌ Skip"]
    CH["Telegram channel<br/>@UkrainianCanada"]
    FB["Facebook Page (optional)<br/>card + full text,<br/>links in first comment"]

    T -- "workflow_dispatch" --> K
    K --> D
    K --> P
    N --> D
    H --> D
    D <--> C
    D --> TG
    D -- draft --> A
    D <--> S
    A -- "tap · reply · idea" --> P
    CH -. "reactions, comments" .-> S
    FB -. "reactions, comments" .-> D
    P <--> S
    P --> CH
    P --> FB
```

### Life of a post

```mermaid
sequenceDiagram
    participant Tm as Timer (every 5 min)
    participant GA as GitHub Actions (tick)
    participant Src as News / history sources
    participant Cl as Claude
    participant Ap as Approvers (Telegram)
    participant Ch as Channel + Facebook
    Tm->>GA: start tick
    Note over GA: a job is due by SCHEDULE (e.g. news at 12:00)
    GA->>Src: read feeds / pages
    GA->>Cl: pick the best story
    GA->>Cl: write the post in Ukrainian
    GA->>Cl: copy-edit (language + facts)
    GA->>Cl: review against the source, fix if needed
    Note over GA: reject cut-off or garbled text, retry
    GA->>Ap: draft with ✅ / ❌
    Ap-->>GA: tap ✅, or reply with feedback (→ rewritten draft)
    Tm->>GA: next tick (≤ 5 min)
    GA->>Ch: publish
    GA->>Ap: mark draft "✅ Published by …"
```

### Workflows (Actions tab)

| Workflow | File | What it does |
|---|---|---|
| Tick (every 5 minutes) | `tick.yml` | The engine: runs whatever is due by `SCHEDULE`, then publishes approved posts. Started by cron-job.org (and GitHub's schedule as a backup). |
| Publish approved posts | `approve.yml` | Right now: publish approved posts and handle replies (feedback) and ideas sent to the bot; `draft` publishes one waiting draft (its link or id), `buttons` sends a ✅ button for every waiting draft |
| Draft posts | `draft.yml` | Make a news draft now (tick "Варто знати" for a 💡 Good to Know practical story); `link` drafts that article, `note` gives the editor's instructions (`заголовок: «…»` sets the headline word for word) |
| Draft morning digest | `digest.yml` | Make the digest now |
| Draft this-day post | `thisday.yml` | Make a "This day" draft now |
| Draft an article on a topic | `research.yml` | A 🔎 Explainer on a topic you type, written from web sources (the same as sending the bot a topic) |
| Draft history story | `history.yml` | Make a history long-read now (tick "Community-history story" for a Ukrainian-Canadian one), or from a source you give (a page or `wiki:Article_title`, optionally as "this day") |
| Rewrite a published long-read | `rewrite.yml` | Rewrite a published Telegraph article in place from a source you give; or `photo` (+ `credit`) to only replace its photo |
| Preview Facebook cards | `cards.yml` | Draw the sample cards in `community/samples/cards.json`, one card from JSON, or redraw a waiting draft's card |
| Draft from your own text | `post.yml` | Your own text (and optional source link) as a draft with its Facebook card; publish it with ✅ |
| Edit a published post | `edit.yml` | Replace the text of a channel post (link, new text, optional source link); or tick `preview_only` to bring back a missing or outdated photo in the channel (one or more post links from the last 3 days; Telegram only, Facebook untouched) |
| Monthly review | `review.yml` | Report on the last month and proposed rules (runs by itself on the 1st) |
| Tests | `tests.yml` | Runs by itself on every code change: unit tests and an end-to-end test |
| Reel | `reel.yml` | `daily`: the daily Reels now, for approval; or a private prototype from a waiting draft or an article link |
| Evaluation | `eval.yml` | Write and score posts from the test stories in `evals/` (runs by itself when the prompts or glossary change) |
| Results | `stats.yml` | Production numbers for the last 30 days into `docs/RESULTS.md` (monthly) |
| Check connections | `check.yml` | Test the Telegram and Facebook tokens and every news feed without posting; optionally try new feeds |
| Watch taps (diagnostic) | `watch.yml` | Watch the bot's Telegram queue for a few minutes without reading it: shows each tap as it arrives and when it disappears |

All of them except Tick, Tests and Results are for running something by hand: Actions → pick it → Run workflow.

## Daily schedule (Toronto time)

| Time | Draft |
|---|---|
| 6:30 | 🗞 Morning digest: yesterday's news, regions, Ukrainian community, what happens today, a referral link |
| 8:30 | 📅 This Day in Canadian History: an event or a person on today's date (alternating) |
| 9:00, 12:00, 15:00, 18:00, 21:00 | 📰 News post (Ukrainian-community stories first) |
| 11:30 | 🍁 Canadian History long-read (Sundays: a Ukrainian-Canadian story) |
| 19:30 | 💡 Good to Know: a practical story with what readers can do |
| 1st of the month, 10:00 | 📈 Monthly review: report and proposed rules for the approvers |
| every 5 min, around the clock | Publisher: posts what was approved, rewrites drafts from feedback, drafts ideas sent to the bot; drafts not tapped expire after 24 hours |

Times are local (`TIMEZONE` in `community/config.py`), daylight saving time included. GitHub sometimes starts scheduled
runs late; a job that is late by less than `CATCH_UP_HOURS` still runs.

## What each post looks like

**News.** Claude picks the most relevant story from the feeds, reads the full article and writes 2-3 short
paragraphs (what happened, key details, why it matters for Ukrainians in Canada). A "copy editor" pass checks the
Ukrainian and the facts, and the reviewer agent checks the post against the article (see below). The post ends
with the source link; Telegram shows the article's picture. When an offer clearly fits the story, one referral
line can be added (see Referral links).

**Ukrainian community.** Stories in the Canadian feeds that mention Ukraine or Ukrainians, plus everything from
New Pathway and UCC Manitoba, are always passed to the picker (even when older than a feed's newest 8) and get
top priority: churches, organizations, events, newcomers, incidents such as vandalism at a church.

**💡 Good to Know.** One practical story a day (scams, surprise charges, children online, banking, consumer and
tenant rights): two short paragraphs from the article, then "Що можна зробити:" ("What you can do:") with 3-4 one-line tips that a
separate check keeps accurate and free of invented details.

**On Facebook.** The full text (no links: Meta blocks Canadian news links), sources named in plain text, a
picture card, and the Telegram and Telegraph links in an automatic first comment.

**Morning digest** ("Yesterday in Canada"): the 3-5 most important national stories from yesterday; 1-2
stories from 3-4 provinces or territories (rotating so every region is featured over the week);
a Ukrainian-community section when there is community news; "📌 Today": up to 3 things the news says happen
today (left out when there are none). A key phrase in each item links to the source, outlets are mixed
(CBC, Global News, CTV News, Postmedia papers), and it ends with the list of outlets used and a referral link.
Its Facebook card lists the top 4 stories as complete one-sentence versions Claude writes for the card (at most
80 characters each), never cut off.

**🔎 Explainer** (on request). An approver sends the bot a topic or a task in plain words, with no link
(Actions → "Draft an article on a topic" does the same). Claude searches the web with Anthropic's web search tool
and lists the best pages: official sources first (canada.ca, laws, the IRB, court decisions), then lawyers,
settlement agencies and media, and forum threads when the request asks for people's experiences. The bot reads
them (pages it can't load, such as PDFs or sites that refuse scripts, are read through Anthropic's web fetch
tool), checks that they cover the request and searches once more for what's missing. It needs at least 3
readable pages (`RESEARCH` in `community/config.py`); with fewer it tells the approver what is missing instead
of writing. The article (Telegraph, like the long-reads below) states what the sources don't cover, presents
forum stories as individual experiences without names, and ends with the list of sources. It goes through the
same copy editor and reviewer, with reviewer rules for this kind of article. A feedback reply researches and
writes it again. Cost: about $1-1.50 per article, mostly for reading the pages.

**History long-reads.** Written as Telegraph articles (telegra.ph, open inside Telegram with Instant View),
with photo, subheadings and the source credited at the end. The channel gets a teaser with one bold
"📖 Read in full →" link. A skipped or expired draft's Telegraph page is blanked.
- 📅 *This Day*: people from the Dictionary of Canadian Biography (`PEOPLE_OF_THE_DAY`); events from
  Wikipedia "On this day" (entries matching `THISDAY_WORDS`), because the Canadian sites with dated events
  block automated access.
- 🍁 *Canadian History*: Canadian sources first (`HISTORY_SOURCES`: CBC Archives, Library and Archives Canada,
  Ontario Heritage Trust, Quebec Anglophone Heritage Network, Manitoba Historical Society, Encyclopedia of
  Saskatchewan, RETROactive Alberta). Wikipedia (`WIKI_REGIONAL_TOPICS`) is the fallback and covers BC, the
  Atlantic provinces and the North, whose history sites can't be read automatically.
- Sundays (`COMMUNITY_HISTORY_DAY`): Ukrainian-Canadian stories (`COMMUNITY_HISTORY_SOURCES`; fallback
  `COMMUNITY_HISTORY_TOPICS`). For one on another day: Actions → "Draft history story" → tick
  "Community-history story".
- To fix a published long-read: Actions → "Rewrite a published long-read" → give the page (the part after
  `telegra.ph/`) and a source (URL or `wiki:Title`). The article is rewritten in place with the current
  prompts, copy edit, reviewer and photo search; the link stays the same. Only the Telegraph article changes:
  the teaser already posted in the channel can't be edited by the bot. The run's log shows the new title,
  teaser and anything the reviewer still flagged.
- Photos: the source's own picture if it is a real photo (logos and banners are rejected), otherwise a freely
  licensed photo of the subject from Wikimedia Commons.
- Facebook: when the connection drops, the bot looks whether the post got through and, if not, tries again (3 tries,
  `channels._send_to_facebook`). Only after that, or when Facebook refuses the post, do approvers get the 🔁 button.
- A photo on every channel post. Short posts preview the source article (the outlet's own picture); long ones preview
  their Telegraph page, so the big preview opens the Ukrainian text. That second kind of preview sometimes fails:
  a new page can take 20 seconds to answer its first visitor, and at times Telegram shows nothing even when the page
  is quick (the exact cause isn't known). So the bot opens the page itself first (`channels.warm`), and after an
  approver publishes it looks at the public post (`channels.ensure_photo`): no picture → the preview is fetched
  again → still none → the card's photo is attached to the post (no Instant View button then; the "Читати повністю"
  link stays). Texts over 1,024 characters can't take an attached photo (Telegram's caption limit).
  To repair older posts (up to 3 days): Actions → "Edit a published post", one or more links, `preview_only`.
- To replace the photo of a published long-read (a wrong photo, or one the subject sent): put the photo in
  `community/photos/` (it is public there) and run Actions → "Rewrite a published long-read" with the page,
  `photo` = its raw.githubusercontent.com link and `credit` (e.g. «з архіву Лу Сахно»), source empty
  (`channels.swap_photo`). The text stays. Then Actions → "Edit a published post" with the channel post's link and
  `preview_only` ticked (`channels.refresh_preview`): Telegram keeps its own copy of a link preview, so this adds a
  harmless `?v=…` to the post's long-read link and the channel shows the new photo. A Facebook post's picture can't
  be changed: delete it there and post it again by hand.

**Reviewer agent.** Before a news post or long-read reaches the approvers, a separate Claude call checks it
against its source: on topic (not mainly about something the source only mentions), every fact supported,
no repetition or padding, no remarks about sources, complete, good Ukrainian. Alongside it, a quote check (fast
model) lists the facts with their source sentences and code looks each sentence up in the source. Each problem
is graded:

| Severity | Examples | What happens |
| --- | --- | --- |
| blocker | Wrong topic; the source doesn't cover it; an invented or contradicted headline claim; most facts unbacked | Fixed if possible; if it survives, the draft is **not sent** and the owner gets a message |
| major | A wrong or unbacked fact; a key part of the story missing; a misleading headline | Fixed, then shown under the draft as "⚠️ The check found problems, review carefully:" if still there |
| minor | Wording, calques, repetition, length | Fixed quietly; never shown |

Up to `REVIEW_FIX_ROUNDS` (2) fix rounds; it stops early when only minors are left, or when a blocker survives a
rewrite (the source can't tell the story). Warnings are shown to approvers only, never published. The digest is not reviewed this way (it is built from
headlines and summaries only).

**Language.** Every post follows the style guide in `community/prompts.py` (literary Ukrainian, no russianisms or
calques, Canadian terms, original English names in brackets on first mention, Ukrainian typography) and goes
through the copy-edit pass and the reviewer. Look-alike Latin letters inside Ukrainian words (a common AI slip)
are corrected automatically. Still read drafts before approving; add recurring mistakes to the style guide.

## Reels (switched off)

The daily Reels are switched off since December 23, 2026: `SCHEDULE["reel"]` is empty. To bring them back, set it to
`["20:30"]`. `autoposter/reels.py` stays: the picture cards use its photo check. When switched on, the bot takes the published post of the last 30 hours with the most reader
reactions (not the digest; published posts are kept 3 days in `published_posts`) and makes 30-45 second vertical
videos (1080×1920), one in Ukrainian and one in English (`REEL_LANGUAGES`: same story, same photos, texts written
for each audience in one Claude call). Each goes to the approvers with **✅ Telegram + Facebook** and ❌: the tap
posts the video to the channel and to the Facebook Page as a Reel (`channels.post_reel_to_facebook`; an ordinary
Page video if the Reels API is refused), with a caption linking back to the post. A Reel waits 2 days.
Voiceover: each scene's text is read aloud by an Azure neural voice (`autoposter/voice.py`, `REEL_VOICES`:
Ukrainian Ostap, English Liam), and a scene lasts until its words are said. It needs the secrets
`AZURE_SPEECH_KEY` and `AZURE_SPEECH_REGION` (Azure's free F0 tier, about 500,000 characters a month, is plenty);
without them Reels are silent.
Actions → **Reel** with `daily` makes the daily Reel now; with a waiting draft or an article link it makes a
private prototype for the owner.
`autoposter/reels.py`: Claude turns the checked post into a script (`REEL_PROMPT`: a hook of at most 9 words, 4-5
one-fact lines with the key number in yellow, the English Wikipedia subject of each line); each scene gets its
own freely licensed photo from Wikimedia Commons (the subject's lead photo, then other Commons files of it; a
line without a subject takes another photo of the story, never a news outlet's); the text layer is drawn from
`community/reel.html` with headless Chrome and laid over the photo moving slowly (pan and zoom) with ffmpeg,
with cross-fades and a closing card with the Telegram link. Text stays clear of the bottom of the screen, where
Facebook shows the caption and buttons. Cost: one Claude call (about 1-2 cents) and about a minute of Actions time.

## Referral links

The morning digest ends with one link from `REFERRALS` in `community/config.py`, a different one each day. A news post
gets one only when an offer clearly fits the story (e.g. interest rates → investing, money to Ukraine → Wise),
never on tragedies, war or crime, and at most `REFERRALS_IN_NEWS_PER_DAY` (1) per day. History posts never
carry referral links. `REFERRAL_DISCLOSURE` can add a line under the link (empty = none). Update the bonus
amounts in `REFERRALS` when an offer changes.

## Approvers and publishing

- Everyone listed in the `TELEGRAM_ADMIN_ID` secret gets each draft; whoever taps first decides, and every
  copy then shows "✅ Published by …" or "❌ Skipped by …".
- **Rewrite by feedback:** reply (Reply) to a draft with what to change, e.g. "shorter" or "don't translate the
  organization's name" (in Ukrainian or English). Within one publish cycle (about 5 minutes) the bot rewrites it and sends the new version with
  new buttons; the old one is marked "rewritten". News, practical stories and the digest are revised in place
  (same links, facts checked against the source); long-reads are written again from their source, with a new
  Telegraph page. The Facebook card follows the new headline.
- **Send your own link or idea** to the bot (a normal message, not a reply): a link becomes a news draft;
  "історія …" ("history …") with a topic or link becomes a long-read; "варто знати …" ("good to know …") with a link becomes a
  practical story; a topic or task with no link becomes a 🔎 Explainer. Any words besides the link are followed as
  instructions (e.g. "focus on Ukrainians"). /help shows this.
- **Daily counts:** each draft shows how many posts of its kind went out today against the plan, e.g.
  "📊 news published today: 4 of 5" (`DAILY_LIMITS` in `community/config.py`;
  other kinds use their number of times in `SCHEDULE`). Going over is allowed and marked ⚠️.
- A draft may carry notes for approvers only (never published): the reviewer's warning, or the time it will
  be published automatically when auto-publish is on.
- **Card photos that fit the story.** The writer's photo searches plus four more from the fast model (the exact
  subject, then something that illustrates the topic: banknotes for cash, a citizenship ceremony for citizenship)
  give up to 10 Commons candidates; Claude looks at them and picks the one that fits the headline
  (`cards.pick_card_photo`, the same check as for Reels). When nothing fits, a Canadian landmark for news and
  history, and for community posts the plain blue-and-yellow card, and no photo
  is used again within the last `CARD_PHOTO_MEMORY` cards.
- **People in photos.** Places, buildings, objects and events come first. A photo with a recognisable person is used
  only if it is the person the story is about, and code checks it, not only the model: the photo check reports
  whether a person is in the photo and whom the file names (`people`, `named`), and `reels.person_ok` keeps it
  only if that name also appears in the post (posts give names in Latin letters in brackets). Someone else of the
  same kind (another artist, politician, student) is never used, and searches never ask for a kind of person
  ("Ukrainian artist"), only a public figure's name, a work, a place or a topic (the Lu Sakhno story once got
  another artist's photo that way). If the photo check can't run, Reels get no photos rather than unchecked ones.
- **Photo credits.** Card photos come only from Wikimedia Commons; the card and the Telegraph caption name the
  author and licence (`sources.commons_credit`), and the first Facebook comment links to the photo's licence page,
  as CC BY and CC BY-SA ask.
- **Facebook-only retry.** If Facebook refuses an approved post, it is still in the channel and approvers get a
  🔁 Facebook button (`drafts.offer_facebook_retry`) that posts it to Facebook only, for 3 days.
- **Changing the card photo.** A reply to a draft "фото: …" or "/image …" redraws its card with a photo of that
  subject ("фото без" = no photo); the text stays (`drafts.change_photo`).
- **Taps and Telegram's 150-second limit.** Telegram drops a button tap about 150 seconds after it arrives if
  the bot hasn't collected it (measured with Actions → "Watch taps (diagnostic)"), but runs start only every
  5 minutes. So each tick keeps collecting taps until shortly before the next one (`LISTEN_SECONDS`), and a
  background listener copies every update as it arrives, so a tap made while a draft is being written isn't
  lost either. A tapped post goes out within about 15 seconds.
- To publish an approved post right away: Actions → "Publish approved posts" → Run workflow. If taps don't
  arrive, put the draft's id or part of its link in the "draft" box: it is published from GitHub directly.
- If the bot reports missing updates (🛠 "…не дійшли…"), taps expired before a run collected them (usually a
  run delayed on GitHub). Approvers get a message with a Publish button for every waiting draft: tap again.
- **Messages to the owner (🛠).** The first ID in `TELEGRAM_ADMIN_ID` is told when a scheduled job fails (and
  whether it will run again), when publishing to Telegram or Facebook fails, when a draft was held back by the
  checks (with the reason and the source link), and when an update couldn't be handled. Nothing to do unless the
  same message keeps coming.
- **Publishing without approval** is off. In `community/config.py`, `AUTO_PUBLISH` can switch it on per kind of post
  (news, digest, thisday, history): such drafts show when they will go out and are published after
  `AUTO_PUBLISH_AFTER_MINUTES` (60) unless someone taps ❌.

## Facebook Page

When the secrets `FACEBOOK_PAGE_ID` and `FACEBOOK_PAGE_TOKEN` are set, every published post also goes to the
Facebook Page, built for Facebook readers:
- **Picture card** (`community/card.html`, drawn with headless Chrome): the photo on top and the headline on a panel
  below it, the brand with the line "Canadian news in Ukrainian" at the top, and "Subscribe: t.me/UkrainianCanada"
  as a call to action at the bottom. Photos come from Wikimedia Commons or, for history posts, the archive the
  story comes from; when nothing of the subject exists, a Canadian landmark (see How the picture cards are made).
  Approvers see the card with each draft. Try design changes with the **Preview Facebook cards** workflow
  (`community/samples/cards.json`).
- **Full text, no links.** In Canada Meta blocks links to news outlets (Online News Act), even in comments,
  and link posts reach fewer people. Sources stay named in plain text; long-reads go in whole.
- **First comment** with the links Facebook allows: the Telegram channel and, for long-reads, the Telegraph
  version (`FB_COMMENT`, `FB_COMMENT_READ_MORE`). Needs the `pages_manage_engagement` permission.
- Referral links stay off Facebook (`FB_REFERRALS`).
If Facebook fails, the Telegram post still goes out and the draft says "Facebook failed".

### Learning from feedback and readers

The bot keeps a log of what was published, skipped, rewritten (with the feedback) and suggested, plus
readers' reactions: Telegram reaction counts on channel posts, comments in the channel's discussion group (if
the bot is a member there with privacy mode off), and Facebook reactions, comments and shares. On
`REVIEW_DAY` (the 1st of each month, 10:00) Claude reads the last 30 days and sends the approvers a short report
in Ukrainian plus 2-6 proposed rules, ignoring emotional, abusive and off-topic comments. Rules are used only if
an approver taps ✅; they then guide the writers and story pickers (`editorial_notes` in `state.json`, at most
`MAX_EDITORIAL_NOTES`). Run it any time: Actions → "Monthly review".

### Glossary of names

`community/glossary.json` lists established Ukrainian names (e.g. CSIS = «Канадська служба безпеки й розвідки», the form Ukrainian media use). Before each
writing, editing or review step, the bot finds which entries' English names appear in the source and passes only
those to Claude as required names, so a post costs a few extra tokens at most; the reviewer flags any other
version. When a name comes out wrong, add a line to the file.

### How the picture cards are made

1. **Content.** When a draft is written, the bot fills in a card: the final, edited headline, a tag (the
   province, "Ukrainian community", "Canadian History"…, in Ukrainian on the card) and, for the digest, the top 4 headlines.
2. **Photo.** The writer (Claude) suggests up to 4 searches for a meaningful picture, best first: a monument,
   building, place or object (never a person in news). The bot looks each one up on Wikipedia/Wikimedia
   Commons (history posts first use the article's own archival photo) and takes the first real photo: big enough, not a banner, not a map, flag, chart or logo. News
   falls back to a photo of the province's legislature (`REGIONS` in `community/config.py`). If there is still
   nothing (for example no free photo of a person exists), a Canadian landmark goes on the card instead:
   `CARD["fallback_photos"]` lists them per card kind (Library and Archives Canada for history, Pier 21 for
   🔎 Explainers, Parliament Hill for news…), chosen by the headline so they vary. Only Wikimedia Commons
   files and archival photos from the history sources are used (`CARD["photo_domains"]`): news outlets' photos
   are copyrighted, and so can be images uploaded to Wikipedia itself under "fair use". The source is credited
   on the card's edge.
3. **Drawing.** `community/card.html` is an ordinary web page with placeholders (`{{title}}`, `{{tag}}`…). The bot
   fills them in, embeds the photo, and takes a 1080×1350 screenshot with headless Chrome (already on GitHub's
   machines). Headlines start large (72 px on photo cards) and a small script in the page shrinks them until they
   fit in at most four lines. Without a photo (the digest, or no photo at all), the page switches to the centred
   large-text layout with the ornament band.
4. **Approval and storage.** The PNG goes to the approvers in Telegram with the draft; Telegram keeps the
   file. When the post is approved, the bot fetches it back and uploads it to Facebook with the text.

To change the look, edit `community/card.html` (layout, fonts, colours) and `CARD` in `community/config.py` (size, brand,
tagline, call to action, colours, fallback photos), then run **Preview Facebook cards**. To redraw a waiting
draft's card (after a design change, or to get a photo), run the same workflow with part of the draft's link. Cost: free (no image-generation service).

Getting the keys (you must be an admin of the Page):
1. developers.facebook.com/apps → Create App. Use case: Content management → **Manage everything on your
   Page**. Business portfolio: "I don't want to connect a business portfolio yet".
2. App → Use cases → Manage everything on your Page → Customize: add `pages_manage_posts` and
   `pages_read_engagement` (no App Review needed for your own Page).
3. developers.facebook.com/tools/explorer: select the app; permissions `pages_show_list`,
   `pages_read_engagement`, `pages_manage_posts`, `pages_manage_engagement` (plus `pages_read_user_content`, which
   it needs, added in the use case first) and, if the Page belongs to a business portfolio,
   `business_management`. Generate Access Token; in the pop-up tick the business and the Page.
4. developers.facebook.com/tools/debug/accesstoken: paste the token → Debug → Extend Access Token; copy it.
5. Back in the Explorer, paste the extended token and GET `me/accounts?fields=id,name,access_token`.
   If `data` is empty, the Page wasn't granted (see step 3). Copy the Page's `id` and its `access_token`
   (the Page token, not your user token; the debug tool should show Type: Page, Expires: Never).
6. Save them as the secrets `FACEBOOK_PAGE_ID` and `FACEBOOK_PAGE_TOKEN`, then run **Check connections**
   (`check.yml`) in the Actions tab: it shows the Page name and token expiry and posts nothing.
If posts don't appear publicly, switch the Meta app to Live (it asks for a privacy policy URL).

## Setup from scratch

Optional but recommended: create an empty **private** repository named like this one plus `-state`, a
fine-grained token with Contents read/write on just that repository, and save it as the secret `STATE_TOKEN`.

1. GitHub repo with these files (keep the `.github/workflows` folder). Public is fine: no keys are stored in
   files, and GitHub Actions is free for public repos.
2. Telegram: create a bot with @BotFather; each approver opens the bot and presses Start; make the bot an
   admin of the channel with "Post messages". Approver IDs: message @userinfobot.
3. Secrets (Settings → Secrets and variables → Actions):
   - `ANTHROPIC_API_KEY`: from console.anthropic.com (API usage is billed separately from a Claude plan)
   - `TELEGRAM_BOT_TOKEN`: from @BotFather
   - `TELEGRAM_ADMIN_ID`: approver IDs separated by commas, e.g. `456360947,522929986`
   - `TELEGRAPH_TOKEN`: Telegraph account key (without it, each run uses a temporary account)
   - optional: `FACEBOOK_PAGE_ID`, `FACEBOOK_PAGE_TOKEN`
4. Timer: GitHub's own schedule can be unreliable (it never fired for this repo), so an external timer starts
   the tick:
   - GitHub → Settings → Developer settings → Fine-grained tokens → new token for this repository only,
     permission **Actions: Read and write**.
   - cron-job.org → Create cronjob: URL
     `https://api.github.com/repos/OWNER/REPO/actions/workflows/tick.yml/dispatches`, every 5 minutes,
     method POST, headers `Authorization: Bearer <token>` and `Accept: application/vnd.github+json`,
     body `{"ref":"main"}`. A test run returns 204 and a "Tick" run appears in Actions.
5. Test: Actions → "Draft posts" → Run workflow; a draft should arrive in Telegram within a minute.

## Code layout

`bot.py` only starts the command line; the code is the `autoposter` package. Each layer uses only the ones above it:

| Module | Job |
|---|---|
| `core.py` | Settings from the environment, time, HTTP, the bot's memory, Telegram calls, owner alerts |
| `sources.py` | News feeds and news searches, article pages, photos, Wikipedia |
| `ai.py` | Claude calls (retries, caching, structured answers, system prompt), glossary, editorial notes, copy-edit checks, graded reviewer and quote check, draft traces |
| `cards.py` | Facebook picture cards (`community/card.html` + headless Chrome) |
| `channels.py` | Telegraph long-reads, Facebook Page posts and comments, Telegram post format |
| `drafts.py` | Drafts for approval, daily counts, learning log, publishing |
| `news.py` | News, 💡 Good to Know and the morning digest |
| `history.py` | 📅 This Day and 🍁 Canadian History long-reads |
| `research.py` | 🔎 Explainers: articles on a topic an approver sends, from web search |
| `learning.py` | Reader comments and reactions, the monthly review, production numbers |
| `evals.py` | The evaluation set: test posts, automatic checks, judge, scorecard |
| `approval.py` | Taps, feedback replies, ideas and links sent to the bot |
| `cli.py` | The 5-minute tick and the other commands |

## Where things are

| What you want to change | Where |
|---|---|
| Channel, time zone, fixed words in posts, news and history sources, referral links, auto-publish, model, limits | `community/config.py` |
| Tone, Ukrainian style guide, what to pick, length and structure of each post | `community/prompts.py` |
| Established Ukrainian names of institutions and organizations (CSIS, RCMP, IRCC, the Ukrainian Canadian Congress…) | `community/glossary.json` |
| Facebook card design | `community/card.html` (+ `CARD` in `community/config.py`) |
| Run times (local time) | `community/config.py` → `SCHEDULE` |
| API keys, bot token, approver IDs, Telegraph and Facebook keys | GitHub → Settings → Secrets and variables → Actions |
| The program itself | `autoposter/` (no settings inside); `bot.py` is the command line |
| Tests | `tests/` (`python3 -m pytest -q`) |
| Evaluation set (test stories) and its results | `evals/cases.json`, `evals/results/`; settings in `community/config.py` → `EVAL` |
| Production numbers | `docs/RESULTS.md` (written by the Results workflow) |
| Guide for approvers | `docs/USER_GUIDE.md` |
| Plan B: the bot on a small server instead of GitHub Actions | `docs/BACKUP_SERVER.md` |
| How the code works (for developers) | `docs/DEVELOPER_GUIDE.md` |
| What the bot remembers (seen stories, drafts, learning log) | `state.json` in the private `<this repo>-state` repository when the `STATE_TOKEN` secret is set (recommended: keeps drafts and reader data private and this repo free of bot commits); otherwise `state.json` here. Automatic; don't edit by hand |

The timer is cron-job.org (see Setup, step 4); the `cron:` line in `tick.yml` is a backup. GitHub runs its
own schedules on behalf of the person who last changed a `cron:` line, so after forking, edit that line
yourself on github.com. Either way the tick never does the same job twice.
`save_state.sh` saves `state.json` after every run and
merges safely when two runs finish at the same time.

## Cost per post

**December 30, 2026:** a news draft cost about 52 cents after the Ukrainian language checks were added (about 6-8 a
day: $105-125 a month). Returning corrections instead of retyping the post, and two web searches instead of up to
four, brought three real articles from $1.48 to $0.99 (49 → 33 cents each). Biggest steps now: the two Ukrainian
editors 27%, writing and copy-editing 23%, the review rounds 19%. Fixing prompt caching the same day brought them to $0.68
(23 cents each): the article and the writing rules are now paid for once per post and then read at a twentieth of the
price. That test wrote three articles in a row, so they shared the cached rules; the first
live draft, with a web search for more sources, cost 32 cents. A reviewer test with four planted errors found all four in 6 of 6 runs, before and after. Every run's log ends with "cost by step". The figures
below are from November, before these checks.

Claude API cost of writing one draft (pick, write, copy-edit, review, fix), measured from the bot's runs on
24-26 November 2026 with Claude Sonnet 5.5 ($2 per million input tokens, $10 output, $0.10 cached input).
Each run's log ends with a "Claude usage" line; `PRICES` in `community/config.py` turns it into dollars.

| Post | Per draft | Per day | Why |
| --- | --- | --- | --- |
| News | $0.06-0.13 (usually ~$0.09) | ~$0.45 (5 a day) | Article read once and cached; 5-7 calls |
| 💡 Good to Know | $0.09-0.14 | ~$0.11 | Plus a separate check of the tips |
| 🗞 Digest | ~$0.23 | ~$0.23 | Reads every headline since yesterday (40-60 thousand tokens) |
| 📅 This Day | $0.13-0.22 | ~$0.18 | A Telegraph long-read |
| 🍁 Canadian History | $0.15-0.35 | ~$0.25 | Longer source and article |
| 🔎 Explainer (on request) | $1.00-1.50 | — | Web search and reading 6-9 whole pages |
| Rewrite after feedback | a few cents | — | One call (long-reads and 🔎: as much as a new one) |
| Monthly review | a few cents | — | One call a month |
| Evaluation run (14 test posts) | ~$1.80 | — | Only when prompts or the glossary change |

The daily schedule came to about **$1.20 a day, $35-40 a month**. Facebook cards, Telegram, Telegraph,
GitHub Actions and cron-job.org cost nothing.

**Two models since 27 November.** Simple choices (picking stories, search queries, Wikipedia titles, referral
matches, comment gists) and the digest's shortlist now go to Claude Haiku 5.5 (`FAST_MODEL`, $0.10/$0.50 per
million tokens, 20 times cheaper); everything readers see is still written, edited and reviewed by Sonnet
(`MODEL`). The digest writer reads a shortlist of 150 headlines (`DIGEST_SHORTLIST`) instead of all of them.
The quote check (29 November) adds one Haiku call per review round, about half a cent per draft.
Expected: about **$0.95-1.00 a day, $28-30 a month**; the table above will be re-measured after a week. Every
run's log now ends with its cost ("about $…"), and Actions → Check connections tests both models.

## Notes

- Sources that couldn't be used: National Post (no readable feed for automated requests), The Canadian
  Encyclopedia (blocks automated access), Canada's History (needs JavaScript), several provincial history
  sites (BC, Atlantic, North).
- If a feed breaks, the run log shows `FEED ERROR` and the other feeds still work.
- Costs: Claude API about $50-75/month at 6-8 posts a day (an estimate; see "Cost per post"), plus 🔎 Explainers and
  evaluation runs on demand. When the API credit runs out, every job stops with "credit balance is too low": top it
  up in the Claude Console (Plans & Billing);
  GitHub Actions free (public repo); cron-job.org, Telegram and Telegraph free.
- GitHub pauses its own scheduled workflows in a repo with no commits for 60 days (the bot's memory is saved in
  the private repo now). The bot itself keeps running, since cron-job.org starts the tick; if you also want
  GitHub's backup schedule, re-enable it in the Actions tab when GitHub asks.
