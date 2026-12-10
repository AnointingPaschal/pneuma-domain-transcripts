# Pneuma DomainTV — Transcriptions

Messages of Apostle Borngreat Clement, from the Pneuma DomainTV YouTube channel
(@pneumadomaintv), transcribed in full — oldest first.

Live site: https://pneuma-domain-transcripts.pages.dev/

## The archive

- **1,360 videos** found on the channel
- **860 to transcribe** — videos over 1 hour
- **500 skipped** — videos under 1 hour, including 40 Days Gymtonguing prayer
  videos under 1 hour
- Batches of **10 in the morning, 10 in the afternoon, 10 in the evening**

## Rules

- Start from the very first video in the channel, oldest first.
- Only videos over 1 hour. Do not transcribe 40 Days Gymtonguing prayer
  videos under 1 hour.
- Include Healing & Prophetic meetings, Higher Realm Apostolic Network (HIRAN),
  Sunday services, IGC / Gym-Tonguing Conference over 1 hour, and any other
  teaching video over 1 hour.
- When watching, skip opening prayers, praises and worship and go straight to
  when the preacher starts preaching/teaching. Stop when the teaching ends.
- Transcribe the full message, then bring out the notable points from it.
- Each message page shows, in order: the embedded YouTube video first, then
  Notable Points, then the Full Transcription.

## How it is built

- `site/build.py` — builds the static site from `queue.json` into `dist/`
- `dist/` — the built site that is deployed to Cloudflare Pages
  (project `pneuma-domain-transcripts`)
- `queue.json` / `queue_repaired.json` — the full channel queue, oldest first,
  with eligible / skipped flags
- `messages.json` (in `dist/`) — the 860-message queue the site reads for
  search and filtering

## Workflow for each batch

1. Transcribe the next 10 queued messages (preaching only).
2. Update their detail pages in `dist/messages/` and `dist/messages.json`
   (status `queued` → `transcribed`).
3. Push to GitHub first.
4. Deploy the updated `dist/` to Cloudflare Pages, and verify live.
