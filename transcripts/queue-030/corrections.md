# Corrections Log — Queue 30: DIMENSIONS OF PRAYER

Speaker: Apostle Borngreat Clement · Video: https://www.youtube.com/watch?v=sgkvMIomeRc
Uploaded 2020-11-20 · Preaching: 00:37 – 01:30:00 · Corrected file: `transcript.txt`
Source: **Whisper only — no YouTube captions exist for this video** (retried 2026-12-11, "There are no subtitles for the requested languages"). Audio transcribed locally with faster-whisper **base** (int8, beam 3, VAD, sermon-vocabulary initial prompt, 10-minute chunks; av.open patch for av 19). Raw output preserved as `transcript_raw_whisper.txt` (6,678 raw words in range).
Method: sentence-by-sentence correction against sermon context. Nothing else was touched: no other queue folder, no transcribed.json, no site/, no dist/.

## Word count

- Corrected transcript (preaching body, excluding header): **6,153 words**
- Paragraphs: 53 (88–148 words each, split at sentence boundaries).
- `[unclear]` tokens: **77**.
- Hallucinated Whisper sentences were deleted or replaced with `[unclear]`; repeated hallucination loops (e.g. "Let's go!" ×12, "I'm a [unclear]" loops, "chain of money" repetitions) were collapsed. No names, dates, Scripture references or prophetic lines were invented.

## Honest quality assessment — WEAKEST SO FAR, needs re-transcription

This is the weakest transcript in the archive. There are no captions to correct against, the hall audio is echoing with the congregation praying over the teaching, and Whisper base mishears a large fraction of sentences. Only the opening "layers" teaching, the dimensions/rules illustration, "power is not given, power is taken", the invest-in-prayer and four-faces passages, "pass through the limit", "you are Kings", and the recurring "structure / God's infrastructure" theme are recovered with reasonable confidence. Much of the middle (roughly 30:00–90:00) is best-effort: sentences are grammatical and follow the heard fragments, but individual word choices cannot be verified. **Recommend re-transcribing with a larger Whisper model (small/medium) or a human listen before publishing or quoting.** A larger model was not downloaded per task instructions (largest cached was tiny; base was downloaded as the permitted step up).

## Specific decodes and removals

- Opening line "the things in the realm of the Spirit are in layers" — Whisper heard "the days in the room of the Spirit"; decoded by context (title: Dimensions of Prayer) and the repeated "is in layers" refrain. The main run's VAD dropped 00:20–00:50; the line comes from a no-prompt test run on 00:00–05:00.
- "Enugu" in the excluded opening prayer — Whisper "Inugu".
- Games illustration (~05:37–06:41): Whisper's journalist/teeth/video-games hallucination replaced with [unclear] plus the recoverable sense (different ball games, different rules; handball vs football hand-touch). "Competitions" is a bracketed-sense decode of "petitions", flagged uncertain.
- Four faces (~16:15–18:10): "the gentleman has four faces" kept as heard; the symbol/face details are partly [unclear]. No Ezekiel/Revelation citation claimed — none was heard.
- "Ox" (~22:00) kept as heard (may belong to the four-faces teaching); following sentences largely [unclear] in sense though words were heard.
- "Structure / infrastructure" (~48:20, 54:50, 63:46–64:21, 67:49–68:14): kept as heard; it recurs too often to be pure hallucination, but exact phrasing is uncertain.
- Removed as hallucination: journalist passage, teeth/airport passage (~50:55–51:13), doctor passage (~79:41–79:58), New York/tech-language passage (~82:40–82:53), film/movie lines (~85:09–85:17), saddle/metal passage (~88:34–88:51), Chinese-character token (~72:13), "James Sallard" / "Saraspa" names (→ [unclear], not guessed).
- Profanity heard by Whisper ("shit", ~31:xx/55:24/66:54) replaced with [unclear] — almost certainly mishearings, not attributed to the preacher.
- Prayer/tongues bursts marked [Praying in tongues.]; gap ranges listed in notes.md. A no-VAD test on 13:00–15:00 confirmed tongues/repetition, not lost teaching, in that gap.

## Confirmation

I read the full raw Whisper output for all 10 chunks and corrected every paragraph. The corrected text contains no remaining obvious hallucination sentences, but — as stated above — large parts are unverifiable best-effort and the [unclear] count (77) understates the uncertainty. This queue should be flagged weak wherever it is listed.
