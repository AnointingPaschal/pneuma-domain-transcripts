# Corrections Log — Queue 16: GOSPEL OF LIFE (PART 2)

- Corrected transcript: `transcript.txt` — 8,375 words (`wc -w`, preaching segment only)
- Raw auto-caption text: `transcript_raw_autocaption.txt` — 8,332 words (`wc -w`)
- Net change: +43 words (bracketed editorial words added for grammar; garbled fragments collapsed to `[unclear]`)
- `[unclear]` count: 34 tokens
- Paragraphs: 77

## (a) What was systematically corrected

| Raw caption | Corrected | Why |
|---|---|---|
| world | Word | The Word of God, throughout |
| the earth / ethereum | the earth | Misheard in the creation passage |
| the thief / "the thief cometh not, but for to steal" | "The thief cometh not, but for to steal, and to kill, and to destroy" | John 10:10 KJV wording |
| harry scream | Hare Krishna | The religion named in the list of religions |
| an important | omnipotent | "the omnipotent God" |
| human domain / newma | Pneuma Domain | The ministry name |
| B clate / "B" | Borngreat | The preacher's name |
| dogsa (jingle) | God | Opening jingle |
| siva and gold | silver and gold | Acts 3:6, "Silver and gold have I none" |
| 409 | 419 | The Nigerian fraud reference |
| pomp | pomp | Kept as spoken |
| why were yes sinners | while we were yet sinners | Romans 5:8 |
| John 1:16 / John 5:26 | John 1:16 / John 5:26 | Rendered in KJV wording |
| Christologist | Christologist | Confirmed by Whisper (clip E) |
| euangelion | euangelion | The Greek word for gospel |
| Great Grace | Great Grace | Theme of the year, Acts 4:33 |
| [Music] / [Applause] repeats | Collapsed | Repeated caption artefacts |

## (b) Audio verification (Whisper tiny, 8 clips)

The full audio downloaded cleanly (yt-dlp `-x`, 67 MB opus, `work-b2/q016_audio.opus`). Faster-whisper tiny was run on 8 short clips around the worst garbled passages (results in `work-b2/whisper_q016.txt`):

- **Clip A (~00:22:35)** — "you go this way the reasonably is / i was shipping": unresolved by both systems. Three `[unclear]` marks in that passage.
- **Clip B (~00:29:15)** — online-banking aside: Whisper confirms "transferring money to the oil"; the surrounding clause stays `[unclear]`.
- **Clip C (~00:33:50)** — "pokestop" (Simon the sorcerer passage, Acts 8): Whisper also garbles it as "pox stove" — word unrecovered, left `[unclear]`.
- **Clip D (~00:37:55)** — confirms "The Father is dependent of the life that is the life of Himself. So he empty himself into his soul" — kept as spoken (both systems agree), flagged as his own phrasing.
- **Clip E (~00:08:00)** — confirms "your eyes open to the Christ's friend" and "Christologist"; "legislature"/"beyonce" passages unresolved → `[unclear]`; "higher depths" used (context) though both systems heard "deaths".
- **Clip F (~00:13:55)** — "This is trying to introduce this" supported; "call of a hustle" unresolved → `[unclear]`; Whisper heard "part three of the tape" where captions say "Part B" — kept "Part B", discrepancy noted.
- **Clip G (~00:09:15)** — Whisper "I'm just putting it [out] and talking" used for "disreputing"; "to overflow" confirmed.
- **Clip H (~00:12:15)** — both systems heard "staring/standing" where sense demands "stirring" — used "stirring", flagged; "canonizing" unresolved → `[unclear]`.

## (c) `[unclear]` passages (in transcript order)

1. "They did not bargain for [unclear]" — the Israelites' commission, early in the message.
2. "the children of Israel were baptized unto Moses in the wilderness. [unclear]." — single garbled sentence.
3. "a depth will be rushing you to [unclear], until you navigate to see" — ~00:08:00, the "higher depths" passage (clip E).
4. "As [in] the [unclear] system I've taught it." — God not in competition with the devil.
5. "Something is firing it. [unclear]. We are firing the realm of light and life in you." — ~00:12:15, the "stirring" passage (clip H).
6. "you have it to the fullness. [unclear]. Can we have another translation of John 10:10?" — ~00:13:55 (clip F).
7. "we were given another [unclear] that the interview is in Benin" — the promotion testimony.
8. "It's very rare. [unclear]. She is asking God for promotion" — same testimony.
9. "the prophet, from the [realm] of the Spirit, is seeing [her]. [unclear]. One realm is higher than the other" — same testimony.
10. "When you're following [me] by [unclear], you understand the progressive revelation." — before John 5:26.
11. "I was on online banking, transferring money to the oil. So [unclear] to the capacity, and the oil [unclear] of our life" — ~00:29:15 (clip B).
12. "Simon came to offer [him] money to receive the Holy Ghost. By this time he was already [unclear]." — ~00:33:50, the "pokestop" passage (clip C).
13. "Begin to talk at the level of [this] man, this [unclear] man." — the manifestation passage.
14. "There are times we [unclear] ourselves." — the spirit of the prophet passage.
15. "Can I just show you [these] two realms of life? Verse one and two. [unclear]." — before Romans 8:1–2.
16. "If I love God, I will not [take] my neighbour's wife, or [unclear]." and "Oh, you must know [unclear] of Scripture." — the love passage.
17. "[unclear] 'look up to me'." — the "complicated thing I'm preaching" passage.
18. "Jesus preached Himself, the dimension of [the] Lord, the [unclear] against [Him]." — "How can God have [a Son]?"
19. "how God created heaven and earth, down to [unclear]." — the beginning passage.
20. "You respond to your [unclear] — your mind and your consciousness begin to pick that life" — the sickness/symptoms passage.
21. Three `[unclear]` marks in the ~00:22:35 passage ("you go this way...") — clip A, unrecovered.

## (d) Uncertain decodes still needing audio verification

- "stirring" (~00:12:15) — both systems heard "staring/standing"; sense demands "stirring". Flagged.
- "higher depths" (~00:08:00) — both systems heard "deaths"; context supports "depths". Flagged.
- "Part B" (~00:13:55) — Whisper heard "part three of the tape"; captions say "Part B". Kept "Part B".
- "Hare Krishna" — decoded from "harry scream" by context (list of religions); not audio-verified.
- "The Father is dependent of the life that is the life of Himself" (~00:37:55) — both systems agree, but it is his own phrasing; kept as spoken.
- The closing confessional run (~00:59:00–00:59:41) is fast and partly garbled; several `[unclear]` marks remain there.
