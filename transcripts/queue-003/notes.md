# Notes — Queue 3: power of the spirit part 6

- Video: https://www.youtube.com/watch?v=xqHej2one60
- Speaker: Apostle Borngreat Clement
- Upload date (yt-dlp metadata): 2019-09-19
- Video duration: 01:01:15
- Preaching start: 02:12
- Preaching end: 56:52
- Transcribed words (preaching segment): 6592
- Source: faster-whisper (tiny model, English) transcription of the downloaded audio (q003_full.mp3, 62,486,445 bytes). No caption files exist for this video on this machine.

## How the preaching start was identified

Studio intro jingle 00:02–00:42 (garbled by Whisper: "we bring you the Word of God... Borngreat Clement brings the voice of God"), then opening prayer 00:42–02:11 ("thank you Jesus! ... In the name of the Lord Jesus..."). Teaching begins 02:12 ("God bless you, God bless you, God bless you... Thank you for coming around tonight..."). The prayer tail ("In the name of the Lord Jesus", 02:09–02:11) is excluded.

## How the preaching end was identified

Teaching ends 56:52 ("Can you stand upon your feet?"). What follows is prayer/tongues (56:54–57:20), then a long tongues/prayer stretch 57:20–59:56 (Whisper merged it into one 156-second segment, "Take a [portion] of the Word"), then closing prayer 01:00:00–01:00:45 ("...I command every storm to be [still] in the mighty name of the Lord Jesus. Thank you, our Father"), then outro announcement 01:00:45–01:01:15 (phone numbers "0690... 206 8680", "worship with us at Pneuma Domain Ministry International, [Salem City], Nsukka, Nigeria. Thanks.").

## Whisper quality

faster-whisper 1.2.1, tiny model, English, beam 1, int8, VAD filter, run 2026-12-10 ~14:44–15:00 WAT (902 segments, 3,674.9s). The tiny model mishears Nigerian English heavily — worse than YouTube auto-captions in Batch 1: "Word" as "water/world", "God" as "dogs", "Borngreat Clement" as "with climate", "Pneuma" as "Numa", "Nsukka" as "Suken Augustates", "knew" as "new", "glory" as "glory" (mostly right). Long non-speech stretches (singing, tongues, music) are merged into single segments or dropped entirely. Per-minute word counts show the preaching is dense (130–220 words/min) except for two interludes: a "Jesus! Jesus!" chant with tongues ~24:39–26:14 (rendered as a compressed chant + [Tongues]) and a singing interlude ~46:34–48:42 (rendered as [Singing]).

## Gaps / uncertainties

- No replay/duplication: repeated 8-grams (47) are all legitimate sermon repetitions (Habakkuk 2:14 "the knowledge of the glory of the Lord shall cover the earth", "That's me" chant, "He did it" refrain). Single run, 02:12–56:52.
- 0 `[unclear]` tokens — but MANY bracketed decodes are uncertain (see corrections.md §C). The transcript was built by decoding Whisper's garbled text against sermon logic and the cited Bible passages; where Whisper text was unrecoverable, the passage was rendered in the most plausible sense with bracketed words, and the riskiest decodes are listed in §C. An audio re-listen (or a larger Whisper model) would improve the tail especially: the last ~5 minutes (52:00–56:52) are the most garbled, and several sentences there are best-effort reconstructions.
- Passages dropped as unrecoverable rather than rendered: a garbled aside about "Japanese movies and psychiatry people" (~33:00), the "Shaviet testimony" passage (~52:30), and the "wife of [a man] desired that he has sent notes, as the police in prison" passage (~55:00). These are noted in corrections.md §B.
- Scripture references he cites: Habakkuk 2:14, John 17 (unity prayer), John 1:14, John 16, Acts 1:8, Acts 2:1–4, Ephesians 4 (fivefold ministry), Hebrews 12:2, John 21:25, Romans 11:29, Colossians 1:27, Ephesians 1:14–18 (redemption of the purchased possession; spirit of wisdom and revelation; eyes of understanding enlightened; hope of His calling), 1 John 4:8, Isaiah 26:3, Mark 16:15 ("go ye into all the world" — implied, not quoted), Genesis (400 years in Egypt, Abraham's promise).
- The website he gives is rendered "www.pneumadomain.com" (Whisper: "www.newmadoment.com") — flagged uncertain; the current ministry site is pneuma-domain-ministry.pages.dev, so do not treat the 2019 URL as verified.

## Proofread correction pass 2026-12-10 (Batch 2)
- Full sentence-by-sentence intelligent correction of transcript.txt (6,756 raw Whisper words → 6,592 corrected words; the drop is removed Whisper echoes/duplicated fragments and compressed chants, partly offset by bracketed editorial words added to make sentences grammatical — no teaching cut).
- Raw Whisper output preserved as transcript_raw_autocaption.txt for audit (note: source is Whisper, NOT YouTube captions — no caption files exist for this video); transcript.txt is now the corrected version. Full log in corrections.md.
- Systematic corrections: "Word" not "water/world"; "God" not "dogs"; "Pneuma" not "Numa"; "Borngreat Clement" not "with climate"; "glory" not "glory" (kept); "Christ in you, the hope of glory" for "Christ in you" garble; "koinonia" for "NONIA"; "Pentecost" for "petticles"; "Immanuel" for "in Manuel"; "orphans" for "of animals"; "Comforter" for "comfort of a criminal".
- Audio verification: the transcript IS derived from the audio (Whisper), but no human re-listen was done and no larger Whisper model was run. Every decode is from Whisper text + sermon context + cited Bible passages. Names were never guessed: no person/place names were invented.

## Retry log — captions (2026-12-10, Batch 2)
1. ~15:22 WAT — `yt-dlp --skip-download --write-auto-subs --sub-langs en-orig --sub-format srt` → player API worked (no 403), but "There are no subtitles for the requested languages" for en-orig. `--list-subs` shows English auto-captions exist (en, no en-orig line).
2. ~15:23 WAT — retry with `--sub-langs en` → "Downloading subtitles: en" then HTTP Error 429: Too Many Requests on the timedtext subtitle download.
3. ~14:37 WAT (after the /tmp wipe, venv yt-dlp) — same 429 on en subtitles. Caption route still blocked (per-video/track 429, consistent with Batch 1).

## Audio route (2026-12-10, Batch 2)
- `yt-dlp -x --audio-format mp3` succeeded twice (first ~14:24, 62,486,445 bytes; again ~14:38 after the /tmp wipe, same size) → q003_full.mp3.
- Whisper: faster-whisper 1.2.1 in ~/workspace/pneuma-transcripts/whisper-venv (tiny model, English, beam 1, int8, VAD filter). First run failed with PyAV error `av.container.core.open() got an unexpected keyword argument 'metadata_errors'` (av 19.0.2 vs faster-whisper 1.2.1 passing `metadata_errors="ignore"` in `audio.py:46`) — fixed by monkeypatching `av.open` to drop that kwarg in the script (whisper_q003.py). First run was killed by the /tmp wipe. Second run started 14:44:26, finished ~15:00 WAT (902 segments, 3,674.9s, ~5× realtime).

## Recovery note (2026-12-10 ~14:33–14:34 WAT)
- The /tmp/caps2 working directory was wiped by a VM/tmpfs reset at ~14:33–14:34 WAT, destroying the first-downloaded SRTs, the raw-body extracts and the in-progress Q003 Whisper run. The Q011/Q012 caption files were re-downloaded the same afternoon into ~/workspace/pneuma-transcripts/work-b2/caps2/ (persistent) and verified byte-identical to the wiped copies. The Q003 audio was re-downloaded (same 62,486,445 bytes) and the Whisper run restarted from scratch. Also discovered: system yt-dlp at /usr/local/bin/yt-dlp is GONE (global installs do not survive VM replacement — see AGENTS.md lesson). Use ~/workspace/pneuma-transcripts/whisper-venv/bin/yt-dlp instead.

## Cleanup 2026-12-12
- Retroactive cleanup to the 2026-12-12 rules: removed pre-teaching greeting/series/download announcement talk, congregation chant and tongues/singing interludes, standalone praise interjections (hallelujah/amen/thank-you exclamations), response-eliciting prompts, media-direction talk, repeated closing prayer chant, and meaningless fragments. No prophecy-to-individual segment was present. Teaching wording otherwise unchanged.
- Word count (whole file, wc -w): 6638 before → 6083 after.
