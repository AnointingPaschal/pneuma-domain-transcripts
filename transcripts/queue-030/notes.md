# Notes — Queue 30: (Video) Pastor Borngreat Clement - DIMENSIONS OF PRAYER

- Video: https://www.youtube.com/watch?v=sgkvMIomeRc
- Speaker: Apostle Borngreat Clement
- Upload date (yt-dlp metadata): 2020-11-20
- Video duration: 01:36:58 (5818s)
- Preaching start: 00:37
- Preaching end: 01:30:00
- Transcribed words (preaching segment, corrected): 6153
- Source: NO YouTube captions exist for this video (retried 2026-12-11: "There are no subtitles for the requested languages"; metadata subtitles/automatic_captions both empty). Transcribed from downloaded audio with local faster-whisper **base** model (int8, beam 3, VAD, 10-minute chunks, av.open patch applied), then corrected sentence by sentence.
- Audio file: work-b3/q030_audio.m4a (90 MB); chunk outputs work-b3/q030_whisper_chunk00–09.json/.txt; raw text preserved as transcript_raw_whisper.txt.

## How the preaching start was identified

00:00–00:37 is a closing prayer/declaration from what precedes ("...that you will bear fruit, and that your fruit will abound... we shall be a major voice in the land, in the town of Enugu"). Teaching begins at 00:37: "Now, prayer — the things in the realm of the Spirit are in layers." (This line was recovered in a no-prompt test run; the main prompted run's VAD dropped 00:20–00:50, so the start line is taken from that test and flagged in corrections.md.)

## How the preaching end was identified

Teaching/prayer bursts run to about 01:29:03 ("Here we go"), then "Hallelujah" repeated at 01:30:00. After that: long prayer/music (01:30:00–01:35:30, no recoverable speech), then closing prayer/song fragments 01:35:59–01:36:53. Preaching end is therefore set at 01:30:00; the closing ministration is excluded.

## Caption / audio quality — POOR, weakest in the archive so far

There are no captions at all, and the audio itself is difficult: echoing hall, distant microphone, congregation praying aloud over the teaching, and long bursts of prayer in tongues (marked [Praying in tongues.] where Whisper returned nothing or hallucinated). Whisper base garbles Nigerian English heavily here — it hallucinates whole sentences (e.g. about journalists, teeth, a doctor) which were removed or replaced with [unclear], never kept as the preacher's words. 77 [unclear] tokens remain. Many sentences are best-effort decodes of partly-heard speech and should be re-checked against the audio with a larger model or a human listen before being quoted.

## Gaps / uncertainties

- Long gaps with no recoverable speech (prayer/tongues/music): approx. 02:09–03:10, 03:37–04:09, 06:41–07:15, 12:48–14:50, 16:41–17:43, 20:00–22:00, 25:19–28:32, 60:30–63:20, 70:50–71:55, 76:39–79:41, 86:31–88:34, 90:00–95:30. Gap audio is loud (mean ≈ −18 dB, same as speech sections), so these are prayer/tongues, not silence or missing audio.
- No Scripture reference could be recovered with confidence; none is claimed in points.md.
- Names heard by Whisper in garbled passages (e.g. "James Sallard", "Saraspa") were not guessed; those passages are [unclear].
- One Whisper run was OOM-killed mid-batch (two Whisper processes at once); it resumed from saved chunks with no loss.

## Cleanup 2026-12-12 (retroactive, user 2026-12-12 rules)
- Removed: audience interjections (5x "yes sir", 10x standalone amen, praise-God/hallelujah exclamations, applause marker, yeah/yes/let's-go/come-on shouts); prayer-in-tongues markers (39 standalone, 7 embedded); standalone [unclear] sentences and clear incomplete fragment lines (repeated "I'm being", "Ox", trailing shout fragments). No identifiable prophecy-to-individual segment could be distinguished in this weak Whisper transcript, so none was removed on guesswork. Teaching wording otherwise unchanged; [unclear] markers inside sentences kept.
- Words (wc -w): 6,205 before → 5,900 after.
