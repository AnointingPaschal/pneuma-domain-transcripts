# Notes — Queue 19: (Video) Pastor Mathias - The Mystery of Acceptance

- Video: https://www.youtube.com/watch?v=ZNqNvIU_ZOg
- Speaker: Pastor Mathias Okoh (Guest Minister)
- Upload date (yt-dlp metadata, verified 2026-12-10): 2020-11-17
- Video duration: 01:18:26 (4706s)
- Preaching start: 04:55
- Preaching end: 01:18:12
- Transcribed words (preaching segment): 8404 (corrected 2026-12-10; was 8445 raw captions)
- Caption source file: ZNqNvIU_ZOg.en-orig.srt

## How the preaching start was identified

Opening worship/music 00:00–04:55 ([Music]/[Applause] cues only, no spoken prayer captured). Teaching begins 04:55 ("Hallelujah, I have one assignment today. I came here to silence every voice of accusation and every voice of betrayal"). The short prayer at 05:43 and the reading of 2 Samuel 9 from ~05:58 are inside the message introduction, so they are included.

## How the preaching end was identified

Teaching runs to the end of the video: last teaching cue 01:18:07 ("an acceptance, start to your pitch"), then [Music] from 01:18:12 ("Lord, You reign forever"). No outro announcement on this video. No replay/duplication: repeated 8-word phrases in the segment are the preacher repeating key lines ("you are going to eat at my table", "you will never be a victim of deception"), not a second run of the message.

## Caption quality

YouTube auto-captions (en-orig). No punctuation; frequent mishearings of names ("Ziba" as "zebra", "Mephibosheth" as "my feeble shed"/"my fiboce", "Machir" as "who makya", "Lo-debar" as "ludiban", "Shimei" as "shema", "Trophimus" as "trophy mosque"). The teaching from 04:55 is mostly clear; a few illustrations are garbled (see corrections.md). Speaker is the guest minister Pastor Mathias Okoh, not Apostle Borngreat Clement.

## Gaps / uncertainties

- The opening "shots / yes, Andrew" aside at ~05:19 could not be recovered (see corrections.md U1).
- The "every [unclear]" phrase at ~00:24:55 and the "this is [unclear]" bridge at ~00:38:53 could not be recovered from captions or Whisper.
- The "Pastor Borngreat" decode at ~01:01:11 (Luke 16 paraphrase) is a context decode, flagged for a later audio check.
- The 3,000 vs 30,000 figure for Exodus 32:28 is flagged (captions say 3,000; Whisper heard 30,000).

## Proofread correction pass 2026-12-10
- Full sentence-by-sentence intelligent correction of transcript.txt (8,445 raw words → 8,404 corrected words; drop is removed caption echoes/duplicated fragments and garbled syllables collapsed to [unclear], partly offset by bracketed editorial words added to make sentences grammatical — no teaching cut).
- Raw auto-captions preserved as transcript_raw_autocaption.txt for audit; transcript.txt is now the corrected version. Full log in corrections.md (22 [unclear] tokens).
- Systematic corrections: Ziba (not "zebra"), Mephibosheth (not "my feeble shed"/"my fiboce"), Machir son of Ammiel in Lo-debar (not "who makya... in ludiban", 2 Sam 9:4), Shimei (not "shema", 2 Sam 19:23), "trimmed his beard" (not "bird", 2 Sam 19:24), Trophimus an Ephesian (not "trophy mosque", Acts 21:29), "persecutor" (not "prosecutor"), "the whole city of Jerusalem was in an uproar" (not "wasn't an opera", Acts 21:31), "was in an uproar", "thine are all that pertained unto Mephibosheth" (not "dying are all that patented unto mexico", 2 Sam 16:4), "house of Saul" (not "house of salt"/"house of soul"), "animosity" (not "animalis"), "your pay did not increase" (not "your pain"), "shipwreck" (not "break", Acts 27), "if righteousness can be obtained by the law, then the death of Jesus is in vain" (Gal 2:21), Asher (Deut 33:24, not "new mother men"), "let him dip his foot in oil".
- Scripture passages he reads aloud (2 Samuel 9:1–4, 2 Samuel 5:8, 2 Samuel 16:1–4, 2 Samuel 19:23–30, Acts 21:19–26, Acts 21:26–31, Deuteronomy 33:24, Romans 15:30–31) are rendered in the King James wording he uses, with his modern-translation ("simpler version") readings kept as read.
- Audio verification: PARTIAL. The full-audio download worked (YouTube block lifted), and faster-whisper tiny was run on 15 targeted 45–60s clips around the garbled passages (see corrections.md §A). Whisper tiny garbles Nigerian English heavily, but it confirmed several decodes (2 Samuel 9 reading, "don't be labouring", "sack the person", "your pay did not increase", "30,000 vs 3,000" flagged, "Pastor Borngreat" structure). It could NOT resolve the [unclear] passages listed in §B. A full Whisper run was attempted but died when the VM was replaced mid-task; the clip checks are the audio evidence on file (work-q19q20/whisper_clips.txt).

## Retry log (earlier block, now resolved)
- 2026-12-10 ~15:00 WAT: this queue was marked NOT TRANSCRIBED — YouTube returned HTTP 403 / bot-check on the player API from this VM for all clients; timedtext empty; audio blocked. Same block hit all of Batch 2 and the Queue 3 retry.
- 2026-12-10 ~15:20–15:30 WAT: the block lifted. Captions re-downloaded (byte-identical to the /tmp/caps2 files supplied with the task: q019.en-orig.srt 98,620 bytes) and full audio downloaded (q019_audio.mp3, 45.6 MB, 4705s). Upload date/title/duration re-verified from yt-dlp metadata the same day.
- Note: the VM was replaced mid-task (~15:29 WAT), which wiped /tmp (including the supplied /tmp/caps2 and the first Whisper run). Captions and audio were re-downloaded into ~/workspace/pneuma-transcripts/work-q19q20/ (persistent), and yt-dlp was reinstalled (pip --user). The faster-whisper venv survived; its av 19 incompatibility was patched (audio.py: dropped the removed `metadata_errors` kwarg) so clip verification could run.

## Cleanup 2026-12-12 (retroactive, user 2026-12-12 rules)
- Removed: pre-teaching reader/prayer talk at the start (keeping the assignment statement and teaching background); audience/background interjections and markers ([Applause]/[Music]/[Laughter]/[Singing] and a sung line, standalone hallelujah, seat/sit-down directions); response prompts (everybody/somebody-say prompts); prophecy/personal-declaration segments (voice-of-Ziba/plan-of-God declarations, never-a-victim-of-deception declarations including the word to Pneuma Domain, wisdom/above-custom declaration, personal acceptance declaration); reader/version-direction asides; incomplete fragment lines and standalone [unclear] sentences. Teaching wording otherwise unchanged; [unclear] markers inside sentences kept.
- Words (wc -w): 8438 before → 7771 after.
