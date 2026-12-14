# Pneuma DomainTV — Transcriptions

Messages of Apostle Borngreat Clement, from the Pneuma DomainTV YouTube channel
(@pneumadomaintv), transcribed in full — oldest first.

Live site: https://pneuma-domain-transcripts.pages.dev/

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
- Transcribe the full message, then bring out the notable points from it.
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
  2026-12-12); message pages keep only the plain reference list.
- Each message page shows, in order: the embedded YouTube video first, then
  Notable Points, then the message text with a switch between the
  **Refined Message** (default) and the **Full Transcription**.
- Refined Message (user instruction 2026-12-14: "Its too raw, even when he
  sanctioning people.. I just want the messages to be clean.. Keep both the
  cleaned up message and the raw transcription, so users can be able to
  switch, cleaned up us default.. Use another word for the cleaned up.."):
  a filtered, readable version of the teaching made FROM the transcript,
  in `transcripts/queue-NNN/refined.txt` (plain paragraphs only, no
  header, paragraphs split at sentence boundaries, more than 5
  paragraphs). Remove worship/prayer-leading, sanctioning/rebuking/
  scolding of people, crowd management ("blast in tongues", "lift your
  voice", "pay attention", sit/stand instructions), announcements,
  testimonies admin, repetitions for emphasis where they add nothing, and
  any remaining non-teaching talk. Keep ALL the actual teaching —
  doctrine, scripture exposition, illustrations, applications — in the
  preacher's own words and order. Do not add new teaching, do not
  summarise away substance, do not soften doctrine; only remove the
  raw/non-teaching material so it reads as a clean message. Every
  sentence complete and meaningful. Where a transcript is already clean
  teaching, the refined text may be near-identical minus openings/closings
  admin. The builder shows the toggle with Refined Message as the default
  when refined.txt exists and is non-trivial; until a message has one,
  its page shows the Full Transcription only. Find-in-message and
  text-size controls work on whichever version is shown. Retroactive
  generation runs in waves (`pneuma-transcripts-refined`, oldest first)
  until every message has one; each new batch message gets refined.txt
  with the rest of its files.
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
  preaching-only text; metadata header, then body — shown as the Full
  Transcription), `refined.txt` (the Refined Message; see Rules),
  `points.md`
  (Notable Points as `- ` bullets and a `## Scripture references` list),
  `scriptures.md` (every scripture used, complete
  KJV verse text + the preacher's explanation; see Rules), `notes.md`
  (preaching start/end, source, caption quality), `corrections.md`.
- `site/verse_lookup.py` — complete KJV verse text by reference (ranges and
  `--chapter` supported); text cached in `kjv.json` beside the project root
  (re-downloaded automatically if missing).
- `site/static/app.js` — global behaviour incl. the Ctrl/Cmd+K full-text search palette
  (reads `dist/search.json`, built from titles, excerpts, notable points and scripture).
  `index.js` = home archive/rail; `reader.js` = message page reader tools
  (incl. the Refined Message / Full Transcription switch).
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
- Pagination: 10 messages per page, with page numbers, Prev/Next, and
  "Showing X–Y of Z messages". Search and category filter work over
  transcribed messages only.
- Detail page order: title, date below title, speaker/duration/category,
  embedded YouTube video first, then Notable Points, then the Refined
  Message (default) / Full Transcription switch. No Key Quotes section;
  no homepage quote band; no homepage "How it works" section (all removed
  2026-12-14).
- Design: navy #0B1E3A, Pneuma blue #2D72B7, flame red #E21D24, white /
  soft warm background. No gold in the design.

## Workflow for each batch

1. Transcribe the next 10 queued messages (preaching only) and write each
   message's `refined.txt` (Refined Message; see Rules).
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
Whisper wording on any page. The one approved exception (user instruction 2026-12-14) is the exact label
**"Full Transcription"** for the raw text beside the default **"Refined Message"**. `site/build.py` strips
bracketed prep notes from message text and **fails the build** if any other such wording reaches `dist/`
(the site's own domain name and the exact "Full Transcription" label are excluded from the check).
