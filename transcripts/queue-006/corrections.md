# Corrections Log — Queue 6: Manipulating the Spiritual System (Part 3)

Speaker: Apostle Borngreat Clement · Video: https://www.youtube.com/watch?v=ZUMOLmlGT5o
Preaching: 04:03 – 01:22:54 · Corrected file: `transcript.txt` (edited in place)
Source: raw YouTube auto-captions (`transcript_raw_autocaption.txt`, 11,732 words) + SRT `ZUMOLmlGT5o.en-orig.srt`
Method: sentence-by-sentence correction against sermon context and the Bible passages cited
(Genesis 18–19, KJV wording he reads aloud). Nothing was published, deployed, or overwritten
outside this folder. `transcribed.json`, `site/`, `dist/` untouched.

## Word count

- Corrected transcript (preaching body, excluding header): **11,751 words**
- Original captions: 11,732 words. The count rose slightly (+19) rather than falling: the raw
  file had almost no echoed/duplicated fragments to remove, while the correction added a few
  bracketed clarifying words (e.g. "[the]", "[unclear]") and restored the dropped ending
  "secondary school" (see § Ending). No teaching content was cut and none was added.
- `[unclear]` tokens: **25**, grouped into roughly **20 passages** (listed in §B below).
  No nonsense words were left in; no names, places, dates, or prophecies were invented.
  Bracketed decodes (e.g. "[the] venison", "[a] JAMB form") are flagged in §C where uncertain.

## Ending restored

The on-disk transcript ended mid-sentence, "...imagine if I CAU this call in". The SRT shows
the next cue (01:22:54,040–01:23:03,489) is "secondary" and the following cue (01:23:04,719)
begins "school thank you Lord stand up on your feet". The notes.md end identification quotes
the sentence as "imagine if I caught this call in secondary school", so the ending was
restored as "...imagine if I caught this call in secondary school." Nothing after 01:22:54
was added — the closing announcement/prayer from 01:23:04 is excluded, per notes.md.

## Audio verification — NOT possible for this queue

- `yt-dlp` full-audio download failed: YouTube returned HTTP 403 on the player API
  ("Unable to download API page: HTTP Error 403: Forbidden", only images available).
- Retried with `--extractor-args youtube:player_client=android` and with
  `--download-sections` for short clips (19:30–21:00): same 403. No audio could be
  obtained, so **no Whisper verification was done for Queue 6**. Every garbled passage
  was therefore decoded from context only, or marked `[unclear]` where the meaning
  could not be recovered. This is the main difference from Queues 1–2.

## (a) Systematic corrections table (before → after, with reason)

| # | Before (captions) | After | Reason |
|---|---|---|---|
| 1 | "the at" / "atan" / "the ATM" (throughout) | "the earth" | Systematic mishearing of "earth" — e.g. "what is in the earth", "the sacrifice of a product of the earth", "the problem of Sarah is in the earth". |
| 2 | "my world" (of God) | "my Word" | "If you can make a choice around my Word, if you can allow my Word to lord it over you" — Word, not world. |
| 3 | "mule of bread" / "moosel of bread" | "morsel of bread" | Genesis 18:5, KJV: "I will fetch a morsel of bread". |
| 4 | "Isaiah 53 and verse number 18" | "Isaiah 43, verse 18" | The quote ("Remember not the former things… behold, I will do a new thing") is Isaiah 43:18–19. |
| 5 | "Proverbs chapter 10 and verse number 27" | "Proverbs chapter 10, verse 7" | "The memory of the just is blessed" is Proverbs 10:7. points.md corrected the same way. |
| 6 | "second Corinthians 5:1 17" | "2 Corinthians 5:17" | "If any man be in Christ, he is a new creature." |
| 7 | "Mana" | "manna" | "Manna is angelic food" — the wilderness food (Acts 7). |
| 8 | "three measures of me KNE it" | "three measures of meal, knead it, and make cakes upon the hearth" | Genesis 18:6, KJV. |
| 9 | "cal T and good" | "a calf tender and good" | Genesis 18:7, KJV. |
| 10 | "butter and milk and the Cal which had dressed" | "butter and milk, and the calf which he had dressed" | Genesis 18:8, KJV. |
| 11 | "the three shielding them" / "chist the three days" | "the tree shielding them" / "Christ the tree" | The tree (Gen 18:8) as a symbol of Christ, bringing "a shadow of the Almighty". |
| 12 | "the venison is speaking" | "the visitor is speaking" | "venison" = "visitor" (the guests at Abraham's tent); later "the venison was louder than his senses" IS venison (Gen 27, Isaac eating Jacob's savoury meat) and was kept. |
| 13 | "stricking in age" | "stricken in age" | Genesis 18:11, KJV. |
| 14 | "wherefore they saidah laugh" | "Wherefore did Sarah laugh, saying, 'Shall I of a surety bear a child, which am old?'" | Genesis 18:13, KJV. |
| 15 | "my song is there anything too hard" | "Is there anything too hard for the Lord?" | Genesis 18:14, KJV ("my song" = "my son" address). |
| 16 | "Touch Your Number" | "Touch your neighbour" | His call-and-response to the congregation. |
| 17 | "many bears were not bringing food for Elijah" | "Many ravens were not bringing food for Elijah" | 1 Kings 17:6 — ravens fed Elijah; "bears" = "ravens". |
| 18 | "Sarah didy say I laugh not" | "Then Sarah denied, saying, 'I laughed not'" | Genesis 18:15, KJV. |
| 19 | "kill Bell" | "[He] killed Abel" | Cain and Abel (Genesis 4). |
| 20 | "Eola / AA / a baller came" | "Ebola" (throughout) | His aside on the Ebola outbreak vs HIV and church offerings in Lagos; "Ebola" is the only reading that fits all three mishearings. |
| 21 | "the law of Moses talk us down" / "spiritual assistant" | kept / "spiritual system" | "assistant" = "system" (his recurring phrase: a spiritual system running from the garden). |
| 22 | "Lord sat in the gate of Sodom" (Gen 19 section) | "Lot sat in the gate of Sodom" | "Lord" throughout Genesis 19 is Lot — the captions systematically mishear "Lot" as "Lord". "Lot's wife turned to [a] pillar of salt" (not "pillar of son"). |
| 23 | "at ail" | "at even" | Genesis 19:1, KJV: "there came two angels to Sodom at even". |
| 24 | "a winch of Endor" | "[the] witch of Endor" | 1 Samuel 28 — Saul and the witch of Endor. |
| 25 | "on living bread" | "unleavened bread" | Genesis 19:3, KJV. |
| 26 | "dust and arches" | "dust and ashes" | Genesis 18:27, KJV. |
| 27 | "I will nothing nothing" / "I will not disrupt" | "I will not do it, if I find thirty [there]" / "I will not destroy [it]" | Genesis 18:30–32, KJV bargaining sequence (50 → 45 → 40 → 30 → 20 → 10). |
| 28 | "he that is join to the living is one Spirit" | "He that is joined unto the Lord is one spirit" | 1 Corinthians 6:17, KJV. |
| 29 | "give yourself holy to the word of God" | "Give yourself wholly to the Word of God" | "holy" = "wholly". |
| 30 | "the Earth does not grow for Sons" | "The earth does not groan for sons" | Romans 8:19–22 — creation groaning for the manifestation of the sons of God. |
| 31 | "sons are already B" | "sons are already born" | "As many as received Him, to them gave He power to become sons" (John 1:12). |
| 32 | "manifestations of ss" | "manifestation of [the sons]" | Romans 8:19. |
| 33 | "betting of songs" | "begetting of sons" | "God is not interested in the begetting of sons. We get people born again daily" — the point is manifestation, not more sons. |
| 34 | "K gol with stone" / "other walls" / "jaine" | "[David] killed Goliath with [a] stone" / "other wars" / "javelin" | David's weapons differed by battle (1 Samuel 17). |
| 35 | "the FLH faith" | "The [first] faith" | Flagged uncertain — the faith that brought salvation, contrasted with higher faiths. |
| 36 | "Rhoda" (captions: "Ro") | "Rhoda" | Acts 12:13–15 — the young lady at the door after Peter's release. |
| 37 | "he's next change" | "He's the exchange" | Flagged uncertain — the divine exchange: He partook of human nature, we partake of divine nature (2 Peter 1:4). |
| 38 | "the female pint are disappearing" | "the female pants are disappearing" | His aside on ritual use of women's pants; "five [cases] of female [pants]" later in the same passage. |
| 39 | "Shan will catch fire" | "shrine will catch fire" | Flagged uncertain — "when he gets to that shrine, that shrine will catch fire". |
| 40 | "Deep want to collect onto the Deep" | "Deep calleth unto the deep" | Psalm 42:7 — the inner bargain. |
| 41 | "s santus" | "sanctus" | Flagged uncertain — "a certain reverend father calls it sanctus" (the inner, inner place). |
| 42 | "the sons of bers are here" / "it's a b City" | "The sons of [Sodom] are here" / "It's a bad city" | Genesis 19:4–5 — the men of Sodom compassing the house. |
| 43 | "what Abraham B actually walked" | "what Abraham bargained actually worked" | Flagged uncertain — the bargaining saved Lot. |
| 44 | "the choice of not wife turned her to peel out sword" | "the choice of Lot's wife turned her to [a] pillar of salt" | Genesis 19:26. |
| 45 | "zoa" / "lord said no" | "Zoar" / "Lot said, 'No'" | Genesis 19:18–23 — Lot pleading for Zoar instead of the mountain/cave. |
| 46 | "I CAU this call in" | "I caught this call in" | Restored ending (see above). |

Capitalisation applied throughout: God, Holy Spirit, Holy Ghost, Jesus, Christ, Lord, Word (when =
Word of God), Bible, Scripture, Father, Son, Moses, Abraham, Isaac, Jacob, Sarah, Lot, Sodom,
Gomorrah, Zoar, Cain, Abel, David, Goliath, Elijah, Rhoda, Michael, Peter, James, Herod, Samuel,
Saul, Lagos, Abuja, Nigeria, Romans, Corinthians, Psalm. Sentence breaks and punctuation added
throughout (the captions had almost none). Congregational responses ("yes, sir", "have your
seat", "touch your neighbour") kept as spoken. Scripture quotations he reads aloud (Genesis
18:5–8, 11, 13–15, 17–19, 21–22, 25–27, 30–33; Genesis 19:1–5; 2 Corinthians 5:17; Isaiah
43:18; Proverbs 10:7; 1 Corinthians 6:17; Psalm 103:20; John 1:12) rendered in the King James
wording he uses, not paraphrased into modern translations.

## (b) Passages left [unclear], with approximate SRT timestamps and why

Grouped passages (25 `[unclear]` tokens in total). Times are SRT cue starts. None could be
checked against audio (YouTube 403 — see above).

| # | Approx. time | Passage | Why unrecoverable |
|---|---|---|---|
| U1 | 00:04:30 | "The Bible said it [unclear] on them" ("beon") | One verb garbled; the sense (the Bible leans on / rests on them) is not certain. |
| U2 | 00:06:40 | "this is one of the testimonies. [unclear] you are hearing it" ("at Le") | Lead-in fragment garbled. |
| U3 | 00:08:44 | "the [unclear] mind is the one you share with WhatsApp, Facebook…" ("Benjo") | The contrasting mind-name is unintelligible; "sound mind" (2 Tim 1:7) is the clear half. |
| U4 | 00:13:30 | "[unclear] was the flour, the [unclear], the product of the earth" ("n was the fla the whatever") | Two fragments about the bread/water symbols garbled. |
| U5 | 00:20:00 | "I'm a [unclear] product" ("gasu") | The word before "product" is unintelligible; NOT guessed (could be a person's name — see §C). |
| U6 | 00:20:00 | "you don't pray to be a prophet… [unclear]" / spiritual-DNA aside | The "spiritual DNA" aside at ~20:00 (notes.md) is largely clear; only the "gasu product" phrase is unclear. |
| U7 | 00:26:00 | "you also give him headache, and he starts talking the other thing. [unclear]" | Trailing clause after the seed/talking illustration garbled. |
| U8 | 00:27:30 | "something was [unclear], [and it] began to walk towards that" | The fulfilment-timing clause is garbled. |
| U9 | 00:29:30 | "You can [unclear] in that miracle" ("you can H in that Miracle") | One verb garbled in the seed/manipulation illustration. |
| U10 | 00:33:00 | "You would have [had] [unclear] to meet [Him]" ("ch to meet you mean") | Clause in the Sarah-denial aside garbled. |
| U11 | 00:38:00 | "By this time, God cannot leave [unclear] inside man" | One phrase garbled in the angels-excused passage. |
| U12 | 00:45:00–00:46:00 | "So it is [unclear]. There is a system in you first" ("it is a betting") | The giving-system sentence at ~45:00 garbled; sense (grace to give must be in you first) kept. |
| U13 | 00:52:00 | "Angels went [knocking] at the door, and it was a young lady, Rhoda, who was [there]. [unclear]" ("Dam") | One interjection after "Rhoda" unintelligible. |
| U14 | 00:56:00 | "Tell your neighbour, '[unclear], manipulation is about to start'" ("Bain") | The word before "manipulation" is garbled; likely a name/title, not guessed. |
| U15 | 01:01:00 | "the [unclear] mind" — see U3 | Same passage; counted once. |
| U16 | 01:04:00 | "I'm going [to] be the voice in the family… [unclear]. I command both of them to reconcile" ("as see as you strike") | Connective words in the strike prophecy garbled; the prophecy itself ("I call off that strike… I command both of them to reconcile") is clear. |
| U17 | 01:08:00 | "It's beyond [unclear]" ("beyond a home of fear") | The phrase after "the real walk is on the mission" is unintelligible. |
| U18 | 01:14:00 | "That's the [unclear]" ("that's the so") | Closing word of the grace-is-not-licence rebuke garbled. |
| U19 | 01:17:00 | "These diabolic people are succeeding. [unclear] men, they [are] on this thing" ("orotic men") | One adjective garbled. |
| U20 | 01:18:00 | "Imagine taking it from your [unclear], who [is] the temple of the Holy Ghost" ("from your a") | One word garbled in the pants/shrine illustration. |

## (c) Sentences I am unsure about (decodes to verify against the audio when it becomes available)

1. "I'm a [unclear] product" (~00:20:00) — "gasu" could be a name (e.g. Gaksu); left unclear rather than guessed.
2. "the visitor is speaking" (~00:16:00) — "venison" for "visitor" is plausible but not certain.
3. "He's the exchange" (~00:35:00) — "next change" for "the exchange" fits the divine-exchange theology but is a decode.
4. "she did not buy [a] JAMB form" (~00:42:00) — "Jam form" for "JAMB form" fits Nigerian usage (no formalities, direct access to God) but is a decode.
5. "somebody is in need of a shoe, clothing, school fees" (~00:44:00) — "scoofies" for "school fees" is plausible but not certain.
6. "the [bargain] is breaking it" (~00:58:00) — "the blood is breaking it" makes no sense in context; "bargain" is my best reading.
7. "So covenant is making God [agree]" (~00:59:00) — the sentence trails off in the captions ("to Covenant is making God").
8. "The [first] faith that brought salvation for you" (~00:59:30) — "FLH" is opaque; "first" is a guess at the contrast (faith of salvation vs higher faiths).
9. "she just looks [better] now than then" (~01:00:00) — "look a now than then" is garbled; "better" is a sense decode.
10. "Beer parlours are springing forth everywhere" (~01:07:00) — "be pal" for "beer parlours" fits the night-club/street-club list but is a decode.
11. "the sons of [Sodom] are here" (~01:19:00) — "sons of bers" is opaque; Sodom is the sense.
12. "what Abraham bargained actually worked" (~01:20:00) — "what Abraham B actually walked" is garbled; the bargaining-saving-Lot reading is the sense.
13. "Sicknesses and diseases are coming to [an end]" (~00:57:00) — "cing to the RO" is opaque; "to an end" is a sense decode.
14. "He is teaching [us] to dress it" (~00:14:00) — "He hting to dress it" is garbled; the dress-the-revelation reading is the sense.
15. "sanctus" (~01:07:30) — "s santus" could be "sanctus" or "sanctum sanctorum"; rendered as "sanctus" and flagged.
16. "Yoruba or Igbo" (~00:52:00) — "IU orala" for two Nigerian languages is plausible but not certain.
17. "I break the [yoke]" (~00:56:30) — "I break the ex" is opaque; "yoke" fits the preceding "that yoke is broken".
18. "they will make a [report]" (~00:40:00) — "they will make a fun" is opaque; "report" fits the fatherhood-accountability context.
19. "There are departments of faith, classes of faith, [scales]" (~00:59:30) — "classes of f scar" is opaque; "scales" (levels) is a guess.
20. "a tenth man is possible" (~01:12:00) — kept as captioned; the phrase in the Abuja aside is unclear.

## (d) points.md — fixes made

`points.md` was already largely clean — written from a corrected reading, not raw captions.
One fix made:

1. Scripture list cited "Proverbs 10:27 ('the memory of the just is blessed', as cited)" —
   corrected to **Proverbs 10:7**, with a note that he cites it as 10:27 on the tape.
   All other points and both key quotes checked against the corrected transcript — no garbled
   wording remained in them.
