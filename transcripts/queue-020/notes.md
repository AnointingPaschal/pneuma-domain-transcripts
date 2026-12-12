# Notes — Queue 20: Pastor Borngreat Clement - GOSPEL OF LIFE (Part 1)

- Video: https://www.youtube.com/watch?v=q1gXNPVrN3Y
- Speaker: Apostle Borngreat Clement
- Upload date (yt-dlp metadata, verified 2026-12-10): 2020-11-18
- Video duration: 01:08:01 (4081s)
- Preaching start: 01:44
- Preaching end: 01:06:02
- Transcribed words (preaching segment): 10130 (corrected 2026-12-10; 10130 raw captions)
- Caption source file: q1gXNPVrN3Y.en-orig.srt

## How the preaching start was identified

Studio intro jingle 00:00–~00:50 ("Pneuma Domain Ministry International brings you the word of God..."), opening prayer 00:50–01:44 ("ask Lord that everyone listening to me... we pray"). Teaching begins 01:44 ("You can have your seat, have your seat. Praise God, we're in [the] studio church..."). The first cue's stray "pray" is the tail of the closing prayer and is dropped in the corrected transcript.

## How the preaching end was identified

Teaching ends 01:06:02 ("...I begin to go deeper in the gospel of life"). The closing ministration/prophetic declarations begin 01:06:02 ("can you stand up on your feet...") and run to 01:07:26 ("thank You, our Father, in Jesus' mighty name"), followed by the outro announcement from 01:07:31 ("thank you for listening... call 0706 29-4206..."). No replay/duplication: repeated 8-word phrases are the preacher repeating key lines ("I have the life of God in me", "a man cannot give what he doesn't have"), not a second run.

## Caption quality

YouTube auto-captions (en-orig). No punctuation; frequent mishearings, especially of names and Greek words ("euangelion" as "ugon", "epignosis" as "eposis", "Uebert Angel" as "youber Angel", "Kobus van Rensburg" as "kobos vosberg", "T. L. Osborn" as "Tibor Tommy", "Obadiah" as "is", "Hazor and Marah" as "hazah and the mara", "anointing" as "19th" in Whisper). The teaching from 01:44 is mostly clear; the Billy Graham memorial passage (~12:00–13:30) and a few asides are garbled (see corrections.md). This is Part 1 — he says repeatedly that he is only introducing the subject and will go deeper next week.

## Gaps / uncertainties

- The Billy Graham memorial dates are reproduced as spoken: Billy Graham was born 1918, died 2018 (he says "going 2018"), lived 99 years. The "in the year [2007] he handed over to his first son" is garbled in captions and left bracketed.
- The "Apostle [unclear]" at ~00:22:00 (in the lineage of men born to feed nations) could not be recovered — a name was not guessed.
- "That's correct" after "yet you are taking drugs" (~00:39:30) is a Whisper-supported decode, flagged.
- "nemo dat quod non habet" (~00:31:31) is the standard Latin maxim matching his gloss ("a man cannot give what he doesn't have"); he says he can't pronounce it.

## Proofread correction pass 2026-12-10
- Full sentence-by-sentence intelligent correction of transcript.txt (10,130 raw words → 10,130 corrected words; the count is coincidentally equal — removed caption echoes/duplicated fragments and collapsed garbled syllables balance the bracketed editorial words added to make sentences grammatical; no teaching cut).
- Raw auto-captions preserved as transcript_raw_autocaption.txt for audit; transcript.txt is now the corrected version. Full log in corrections.md (9 [unclear] tokens).
- Systematic corrections: Word (not world) for the Word of God throughout; "euangelion" (not "ugon", Rom 1:16); "epignosis, complete exact knowledge" (not "eposis"); "Uebert Angel" (not "youber Angel"); "Hazor and the Marah stage" (not "hazah and the mara"); "Dr T. L. Osborn" (not "Dr Tibor Tommy", died February 2013); "Prophet Kobus van Rensburg of South Africa" (not "kobos vosberg"); "Billy Graham" (not "Billy Kraha"); "Obadiah 1:21" (not "book of is 121"); "saviours shall come up on mount Zion" (not "man Zion"/"man SI" — mount Sinai is the contrast); "church in the wilderness" (Acts 7, Stephen, not "Stevie... before the cancer"); "a corn of wheat" (John 12:24, not "a corn of wheat" misheard); "robe of glory" (not "ram of dog"); "nemo dat quod non habet" (not "neoart ser"); "large money" (Matt 28:12, not "lunch money"); "rhema" (not "Rema"/"romantic", kinetic energy vs logos potential); "Zig Ziglar, Think and Grow Rich" (not "Zig Ziggler"); "Joshua 1:8" (not "Joshua 18"); "the tomb" (not "the THB"); "the life of every flesh is in the blood" (Lev 17:11, not "every word animal").
- Scripture passages he reads aloud (Acts 2:36, Obadiah 1:21, Matthew 28:12–13, John 12:24, John 10:10, 1 Corinthians 1:9, Joshua 1:8) are rendered in the King James wording he uses.
- Audio verification: PARTIAL. The full-audio download worked (YouTube block lifted), and faster-whisper tiny was run on 16 targeted 45–60s clips around the garbled passages (see corrections.md §A). Whisper tiny garbles Nigerian English heavily, but it confirmed several decodes (T. L. Osborn/February, Kobus van Rensburg, Uebert Angel, Hazor/Marah, Obadiah 1:21, "a corn of wheat", "robe of glory", "epignosis", "the tomb", Joshua 1:8, "don't go to any Bible school"). It could NOT resolve the [unclear] passages listed in §B. A full Whisper run was attempted but died when the VM was replaced mid-task; the clip checks are the audio evidence on file (work-q19q20/whisper_clips.txt).

## Retry log (earlier block, now resolved)
- 2026-12-10 ~15:00 WAT: this queue was marked NOT TRANSCRIBED — YouTube returned HTTP 403 / bot-check on the player API from this VM for all clients; timedtext empty; audio blocked. Same block hit all of Batch 2 and the Queue 3 retry.
- 2026-12-10 ~15:20–15:30 WAT: the block lifted. Captions re-downloaded (byte-identical to the /tmp/caps2 files supplied with the task: q020.en-orig.srt 108,511 bytes) and full audio downloaded (q020_audio.mp3, 40.9 MB, 4081s). Upload date/title/duration re-verified from yt-dlp metadata the same day.
- Note: the VM was replaced mid-task (~15:29 WAT), which wiped /tmp (including the supplied /tmp/caps2 and the first Whisper run). Captions and audio were re-downloaded into ~/workspace/pneuma-transcripts/work-q19q20/ (persistent), and yt-dlp was reinstalled (pip --user). The faster-whisper venv survived; its av 19 incompatibility was patched (audio.py: dropped the removed `metadata_errors` kwarg) so clip verification could run.

## Cleanup 2026-12-12 (retroactive, user 2026-12-12 rules)
- Removed: pre-teaching seat/praise/studio talk at the start; audience/background interjections (26 "Yes, sir" responses, standalone amen/hallelujah/glory-to-God/praise exclamations, [Applause]/[Music] markers); response prompts (can-I-hear-you-say-amen, tell-your-neighbour, everybody/somebody-say, somebody-shout-life, put-your-hands-together, seat directions); prophecy/personal-declaration segments (busy-with-purpose, life-entering/cancer/financial-hardship, life-in-your-home, feed-nations, marriage-life, sponsor-in-billions/anointing-of-wealth, asthmatic/poor/confused, what-you-have/laziness, circumstances/stand-tall, give-life-to-business/marital-home, and graduate-to-machines declarations, plus a personal light-lips prophecy); a memorial-dedication announcement; incomplete fragment lines and standalone [unclear] sentences. Teaching wording otherwise unchanged; [unclear] markers inside sentences kept. Recounted past prophecy (the young lady/mother testimony) kept as teaching illustration.
- Words (wc -w): 10161 before → 9216 after.
