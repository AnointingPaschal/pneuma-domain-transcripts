# Pneuma DomainTV — Transcriptions

Messages of Apostle Borngreat Clement, from the Pneuma DomainTV YouTube channel
(@pneumadomaintv), transcribed in full — oldest first.

Live site: https://pdm-messages.pages.dev/ (old domain https://pneuma-domain-transcripts.pages.dev/ still serves the same site; canonicals point to pdm-messages)

## The archive

- **1,360 videos** found on the channel
- **860 to transcribe** — videos over 1 hour
- **500 skipped** — videos under 1 hour, including 40 Days Gymtonguing prayer
  videos under 1 hour
- Batches of **10, non-stop** — batch after batch until all 860 are done
  (pace changed by the user 2026-12-12; no more morning/afternoon/evening)

## Rules

- Start from the very first video in the channel, oldest first.
- Only videos over 1 hour. Do not transcribe 40 Days Gymtonguing prayer
  videos under 1 hour.
- Include Healing & Prophetic meetings, Higher Realm Apostolic Network (HIRAN),
  Sunday services, IGC / Gym-Tonguing Conference over 1 hour, and any other
  teaching video over 1 hour.
- When watching, skip opening prayers, praises and worship and go straight to
  when the preacher starts preaching/teaching. Stop when the teaching ends.
  Detect the teaching start accurately: he may talk from the beginning
  (greetings, announcements, testimonies, general talk) before he actually
  starts teaching — that pre-teaching talk is NOT transcribed. Transcribe
  only the man of God's teaching.
- No background/audience sounds in the transcription: no "yes sir", "amen",
  applause or congregation responses. Only the preacher's own words.
- When he is prophesying to any individual, do NOT transcribe the prophecy.
  Skip those segments entirely and resume when the teaching resumes.
- Every sentence and word written must be complete and have meaning — no
  fragments, no half-sentences, no cryptic lines that need context.
- Key quotes are no longer displayed (user instruction 2026-12-14:
  "remove this quotes") — the Key Quotes section on message pages and the
  homepage quote band were removed. Existing `## Key quotes` data in
  points.md stays in the repo but is not rendered or searched; new
  messages do not need a Key quotes section.
- Transcribe the full message, then bring out the points from it
  (`points.md` — working/search data only; since 2026-12-17 there is
  NO points section on message pages, and none in the page contents
  list. The points text may still feed the search index.)
- Scriptures used (user instruction 2026-12-12): every message also gets a
  `scriptures.md` integrating every scripture the preacher used in the
  teaching — the reference, the COMPLETE verse text (King James Version,
  via `python3 site/verse_lookup.py "Book C:V"`; never type verse text from
  memory), and what the verse is talking about from the preacher's own
  explanation in that message (2–4 complete sentences, faithful to the
  transcript; no generic commentary, no invented theology). Format:
  `## Book C:V` heading, verse in `> ` lines (ranges: every verse, numbered),
  then the explanation paragraph. Rules: only scriptures used in the
  teaching (not skipped prayer/ministration segments); "quoted in substance"
  is stated in the explanation; a chapter-only reference is narrowed to the
  verse(s) he actually used; a misquoted reference keeps the true reference
  with the discrepancy noted; duplicates merged into one entry. These are
  gathered onto the SEPARATE page `/scriptures.html` — "Scriptures used by
  Apostle Borngreat Clement", grouped by book in Bible order, each verse
  shown once with every message he used it in and his explanation there.
  Overlapping references are merged by the builder into one card covering
  the union range, so no verse text repeats on the page (user instruction
  2026-12-12: Genesis 1:1, 1:1-2, 1:1-3, 1:2 became one Genesis 1:1-4 card).
  They are NOT rendered inside the message pages (user correction
  2026-12-12); the plain reference list that used to sit under the
  points section was removed with that section on 2026-12-17.
- Each message page shows, in order: the embedded YouTube video first,
  then the message text with a switch between the **Prepared Transcript**
  (default) and the **Raw Transcript**. There is no points section.
- Prepared Transcript (user instruction 2026-12-17, replacing the old
  "Refined Message" of 2026-12-14): a COMPLETE SERMON prepared for
  teaching from the full transcript, in the user's sermon format (his
  THE NEW CREATION format; approved samples
  `work-sermon-sample/sermon-859-v2.md` and `sermon-860-v2.md`).
  It is not a filtered or shortened transcript and must never be
  described that way. Structure: CAPS title line, main verse line
  (`Reference - "verse"`), intro paragraphs, CAPS section headings
  (WHAT IS... / WHO... / HOW TO...), numbered points
  (`1. Point Title`) each followed by an indented
  `- Reference - "verse"` line and a `- explanation` line (or an
  explanation paragraph), then the closing and a PRAYER section.
  Every scripture verse quoted is the complete verse text (KJV, via
  `site/verse_lookup.py`; never from memory). Stored per message in
  `transcripts/queue-NNN/sermon.md`, starting with header lines
  exactly:
  ```
  Title: <display_title>
  Teacher: <speaker>
  Texts: <main text references, e.g. Amos 9:13>
  ```
  then a blank line, then the sermon body starting with the CAPS
  title. The builder parses the header into a sermon header block
  (Title / Teacher / Texts) at the top of the Prepared Transcript and
  renders the body formatted (headings, numbered points, verse
  blocks) — no literal markdown reaches the page. The builder shows
  the toggle with Prepared Transcript as the default ONLY when
  `sermon.md` exists and is non-trivial; until a message has one, its
  page shows the Raw Transcript only, with no toggle, and the
  old `refined.txt` is NOT shown at all (it stays in the repo as
  working data only). Find-in-message, text-size and paragraph
  anchors work in both views. The sermon rebuild runs
  NEWEST-TO-OLDEST (Q860, Q859, ... down to the first message) until
  every message has a `sermon.md`; each new batch message gets its
  `sermon.md` with the rest of its files.
- Thumbnails (user instructions 2026-12-13): a message whose YouTube
  thumbnail is correct/unique KEEPS that original thumbnail. Only a message
  whose YouTube thumbnail is the SAME image as another message's (shared,
  e.g. the whole "MIGHTY SUPPLY 2026" run), or missing/a placeholder, gets
  a unique frame taken from inside its own video, during the teaching — so
  no two posts share the same image. `python3 site/make_thumbs.py` checks
  EVERY message: it hashes each YouTube thumbnail into
  `thumbs/yt-thumb-hashes.json`, writes the shared queue numbers to
  `thumbs/shared.json`, and extracts frames (`thumbs/queue-NNN.jpg`,
  resumable, md5-uniqueness checked, failures in `thumbs/failures.json`)
  only for shared/missing queues. If a new message duplicates a previously
  unique thumbnail, both get frames. `site/build.py` uses the local frame
  only for shared/missing queues (cards, hero, rails, series tiles,
  detail-page og_image and JSON-LD with absolute URL) and the original
  YouTube thumbnail everywhere else.

## How it is built

- `site/build.py` — builds the static site into `dist/`
- `transcribed.json` — the manifest: the ONLY source the site builds from.
  One entry per transcribed message, oldest first. A message appears on
  the site only when it is in this file.
- `transcripts/queue-NNN/` — per message: `transcript.txt` (cleaned
  preaching-only text; metadata header, then body — shown as the
  Raw Transcript), `sermon.md` (the Prepared Transcript; see Rules),
  `refined.txt` (superseded 2026-12-17; kept as working data, never
  shown), `points.md`
  (points as `- ` bullets and a `## Scripture references` list;
  search/working data only, not rendered on the page),
  `scriptures.md` (every scripture used, complete
  KJV verse text + the preacher's explanation; see Rules), `notes.md`
  (preaching start/end, source, caption quality), `corrections.md`.
- `site/verse_lookup.py` — complete KJV verse text by reference (ranges and
  `--chapter` supported); text cached in `kjv.json` beside the project root
  (re-downloaded automatically if missing).
- `site/static/app.js` — global behaviour incl. the Ctrl/Cmd+K full-text search palette
  (reads `dist/search.json`, built from titles, excerpts, points text and scripture).
  `index.js` = home archive/rail; `reader.js` = message page reader tools
  (incl. the Prepared Transcript / Raw Transcript switch).
- `dist/` — the built site that is deployed to Cloudflare Pages
  (project `pneuma-domain-transcripts`). `dist/messages.json` contains
  ONLY transcribed messages. `dist/messages/` contains ONLY their
  detail pages — the builder deletes any stale page.
- `queue.json` / `queue_repaired.json` — the full channel queue, oldest
  first (1,360 videos). Working data only; it is NEVER rendered on the
  public site.

### Manifest entry format (`transcribed.json`)

```json
{
  "queue_no": 1,
  "video_id": "5ngr0ePdQE0",
  "title": "POWER OF THE SPIRIT PART TWO BY: PST. BORNGREAT CLEMENT",
  "display_title": "Power of the Spirit Part Two",
  "speaker": "Apostle Borngreat Clement",
  "category": "Teaching",
  "duration_sec": 3882,
  "upload_date": "2019-08-20",
  "youtube_url": "https://www.youtube.com/watch?v=5ngr0ePdQE0",
  "thumbnail": "https://i.ytimg.com/vi/5ngr0ePdQE0/hqdefault.jpg",
  "excerpt": "One-line summary of the message.",
  "preaching_start": "03:02",
  "preaching_end": "01:01:42",
  "transcript_file": "transcripts/queue-001/transcript.txt",
  "points_file": "transcripts/queue-001/points.md"
}
```

## Site rules (user instruction, Dec 2026)

- No stats boxes. The only count on the site is the number of transcribed
  messages ("2 messages transcribed").
- Only transcribed messages appear — no queued titles, no untranscribed
  counts, no "coming soon" titles anywhere.
- Blog layout: thumbnail beside the title, the message date directly
  below the title, then speaker, duration, category, excerpt.
- Public message numbers are sequential in published order — oldest
  published = 1, newest = the total message count — so the top number
  always tallies with the count (user instruction 2026-12-14:
  "Renumber the index 797 down to 1 so it tallies"). The builder
  computes `display_no` from `transcribed.json` order and uses it in
  the homepage Message index, cards, detail-page badge and
  `dist/messages.json`. `queue_no` is internal only (URLs/slugs,
  `transcripts/queue-NNN/`, thumbnails, tracking): some queues are
  unpublished (no teaching / blocked), so queue numbers have gaps and
  must not be shown as message numbers.
- Display order is by message date, newest first. A message found
  late (after newer ones are already published) must be placed in
  its date position, not first: give its `transcribed.json` entry a
  `sort_key` between its date neighbours (queue 865, IGC Day 4,
  10 Dec 2026, found 2026-12-18, has `sort_key: 860.5`, sitting
  after queue 860 and before the 13 Dec messages; user correction
  2026-12-18). The builder sorts by `sort_key` where present,
  else `queue_no`.
- Pagination: 10 messages per page, with page numbers, Prev/Next, and
  "Showing X–Y of Z messages". Search and category filter work over
  transcribed messages only.
- Detail page order: title, date below title, speaker/duration/category,
  embedded YouTube video first, then the Prepared Transcript (default,
  when `sermon.md` exists) / Raw Transcript switch; messages
  without a sermon show Raw Transcript only. No points section,
  no Key Quotes section;
  no homepage quote band; no homepage "How it works" section (all removed
  2026-12-14).
- Design: navy #0B1E3A, Pneuma blue #2D72B7, flame red #E21D24, white /
  soft warm background. No gold in the design.

## Workflow for each batch

1. Transcribe the next 10 queued messages (preaching only) and write each
   message's `sermon.md` (Prepared Transcript; see Rules). The sermon
   rebuild of the existing archive runs newest-to-oldest.
2. Add their entries to `transcribed.json` and their files under
   `transcripts/queue-NNN/`.
3. Run `python3 site/make_thumbs.py` — it checks every message's YouTube
   thumbnail, keeps the original where it is correct/unique, and extracts
   an in-video frame only for shared/missing thumbnails (see Thumbnails
   rule above; include any new `thumbs/*.jpg`, `thumbs/shared.json` and
   `thumbs/yt-thumb-hashes.json` in the push) — then run
   `python3 site/build.py`.
4. Push to GitHub first. The Cloudflare Pages project is linked to this
   repo — a push to `main` auto-deploys `dist/` to
   https://pneuma-domain-transcripts.pages.dev/ (linked 2026-12-10).
5. Verify the live site after the auto-deploy finishes.

## Keep the design from being overwritten

The site design lives in `site/build.py`, `site/templates.py` and
`site/static/`. Any other workspace or tool that syncs files to this repo must
`git pull` first and must NOT overwrite those files, nor hand-edit `dist/`.
Always regenerate `dist/` with `python3 site/build.py` before pushing.

## Public wording rule

The public site never reveals how messages are prepared: no "transcript", "transcribed", auto-caption or
Whisper wording on any page. The approved public labels (user instruction 2026-12-17) are
**"Prepared Transcript"** for the complete sermon prepared for teaching (the default view) and
**"Raw Transcript"** for the complete text exactly as preached (user instruction 2026-12-17,
superseding "Prepared Message" / "Message As Preached" the same day). Those two exact labels are
the only "transcript" wording allowed on the public site; ordinary sermon words like "prepared"
must not false-positive. The old labels "Refined Message" / "Full Transcription" and the
"Notable Points" section are gone from the public site. `site/build.py` strips bracketed prep
notes from message text and **fails the build** if any other banned preparation wording reaches
`dist/` (the site's own domain name and the two exact labels above are excluded from the check).

## New messages (standing rule, 2026-12-17)

- Check the channel EVERY DAY for new messages, especially Sunday services,
  Monday Healing & Prophetic meetings, and Thursday HIRAN. Daily schedule
  `pneuma-transcripts-new-messages` (~09:30 WAT) enumerates uploads, processes
  new eligible (>1 hour teaching) videos with the full pipeline (Raw Transcript,
  points, scriptures, Prepared Transcript sermon, thumbnail rule), publishes
  and verifies live.
- **Apostle Mathias Okoh** (user identification 2026-12-17 from screenshots):
  bald preacher with goatee in white native wear, involved in HIRAN. Wherever
  this preacher is involved, credit "Apostle Mathias Okoh". Do not
  retroactively rename unnamed speakers without evidence; never guess names.
- **Pastor Rhema Clement** (user identification 2026-12-18 from screenshots
  of Message 817 / Queue 843): wife of Apostle Borngreat Clement, Vice
  President of Pneuma Domain Ministry. Wherever she teaches, credit
  "Pastor Rhema Clement". She often calls the Apostle "our father" and
  celebrates him, so that alone does not exclude her; a speaker who
  celebrates Pastor Rhema / "our mother" / "my spiritual mother" in the
  third person is NOT her. Do not blanket-rename unnamed women ministers
  (others exist); rename only on real evidence (called "our Mommy"/
  mother of the house, wife/husband markers, pharmacy background,
  series continuity) and list ambiguous cases for the user.
- **Questions and answers** (user instruction 2026-12-17): wherever a
  message contains a Q&A segment (e.g. HIRAN questions sent in), integrate
  it as it is — Raw Transcript keeps questions and answers in place, clearly
  marked Question:/Answer: with who asked/answered where known; Prepared
  Transcript includes a QUESTIONS AND ANSWERS section preserving each
  question and answer faithfully. Q&A is teaching, never skipped (personal
  prophecies to individuals still excluded).
  **Q&A format convention (well organised and styled, 2026-12-17):** in
  sermon.md write the heading `QUESTIONS AND ANSWERS`, then each pair as
  `Question: <question text>` on its own line followed by
  `Answer (Name): <answer text>` (name of who answered; plain `Answer:`
  if unknown). Do not number them in the file — the site renderer numbers
  them (Question 1, Question 2, ...) and styles each pair as a card with
  a labelled answer. Answer continuation paragraphs may follow as plain
  paragraphs; the next `Question:` or heading ends the pair. The same
  `Question:` / `Answer (Name):` lines in the Raw Transcript are styled
  the same way. Rhetorical "Question:" lines outside a QUESTIONS AND
  ANSWERS section are not treated as Q&A.


## Speaker naming (user instructions 2026-12-18)
- Pastor Rhema Clement, wife of Apostle Borngreat Clement, is credited by name wherever she appears as a preacher (user-identified 2026-12-18).
- Pastor CJ is credited as "Pastor CJ" wherever he teaches (user-identified 2026-12-18); never just "CJ".
- Pastor Seyi is credited as "Pastor Seyi" wherever he appears as a preacher (user-identified 2026-12-24 from screenshot of Queue 866, "Growing Up: Trade With What God Has Given You").
- Unknown speakers: role descriptor only, name left blank — no "(name not stated in the captions)" or similar label anywhere public (speaker field, Teacher line, excerpt, points header). Do not invent names.
