# Notes — Sunday Service 20 December 2026 (Queue 866, PENDING)

- Video: https://www.youtube.com/watch?v=IyLEGZLMybE
- Uploaded: 20 December 2026
- Video duration: 01:37:28 (5848s) — over 1 hour, eligible
- Video title: SUNDAY SECOND SERVICE WITH APOSTLE BORNGREAT CLEMENT II 20-DEC.-2026
- Status: PENDING, not published. No transcript, sermon, points, scriptures or manifest entry yet — nothing invented.
- Found: daily new-messages check 2026-12-20 ~09:54 WAT, newest uploads enumerated from the channel uploads playlist. This stream had already ended (live_status was_live/post_live) while a second stream with the same title (KnAumDwMogM, queue 867) was still live, so this may be the earlier Sunday service carrying the "Second Service" title; confirm from the teaching/introductions when processed.
- Captions: none. yt-dlp reported Post-Live Manifestless mode ("Livestream has ended and is being processed by YouTube") and "has no automatic captions" (only a live_chat track); the timedtext API list was empty. Rechecked ~10:07 WAT, still none.
- Audio: failed. Default/android/tv/ios/mweb clients intermittently returned "Sign in to confirm you're not a bot" or "This live event has ended"; the visionos client listed DASH audio formats 139/140 but fragment downloads returned HTTP 403 after the first fragments (both with and without --js-runtimes node --remote-components ejs:github), and a 10-minute section download failed in ffmpeg (moov atom not found, live-broadcast source). No usable audio was obtained, so Whisper could not be run.
- Next step: picked up by the next daily check (2026-12-21) once YouTube processing completes — fetch en-orig captions, or audio format 139 + Whisper in 10-minute pieces if captions are still absent (the queue 864 route), then full pipeline: teaching-only Raw Transcript, points.md, scriptures.md (KJV via site/verse_lookup.py), sermon.md Prepared Transcript, thumbnail rule, publish and verify live. Queue number 866 is reserved for this video; display order by date (20 Dec 2026, newest) unless queue 867's teaching is later the same day, in which case 867 sits above 866.
