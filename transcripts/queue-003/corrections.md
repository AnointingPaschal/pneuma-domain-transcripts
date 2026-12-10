# Corrections Log — Queue 3: Power of the Spirit (Part 6)

Speaker: Apostle Borngreat Clement · Video: https://www.youtube.com/watch?v=xqHej2one60
Uploaded 2019-09-19 · Preaching: 02:12 – 56:52 · Corrected file: `transcript.txt`
Source: faster-whisper (tiny model, English) transcription of the audio (`transcript_raw_autocaption.txt`, 6,756 words) + `q003_full.mp3`
Method: sentence-by-sentence correction against sermon context and the Bible passages cited.
Nothing else was touched: no other queue folder, no transcribed.json, no site/, no dist/.

## Word count

- Corrected transcript (preaching body, excluding header): **6,592 words**
- Original Whisper output: 6,756 words. The drop is from removing Whisper echoes/duplicated fragments and compressing the repeated chants ("Jesus! Jesus!", "That's me", "He did it", "Lord Jesus, please forgive [us]" ×6), partly offset by bracketed editorial words ([the], [a], [in], [of] etc.) added to make sentences grammatical. No teaching content was cut, except the unrecoverable passages listed in §B.
- Paragraphs: 7 (re-paragraphed from the 62 ~110-word raw blocks to follow the sermon's flow).
- `[unclear]` tokens: **0** — but this does NOT mean every word is certain. Where Whisper text was unrecoverable, the passage was rendered in the most plausible sense with bracketed words, and the riskiest decodes are listed in §C. No names, places, dates, or prophetic lines were invented.
  No nonsense words were left in; no names, places, dates, or prophetic lines were invented.

## Audio verification — PARTIAL (Whisper-derived, no human re-listen)

The transcript IS derived from the audio (Whisper tiny), but no human re-listen was done and no larger Whisper model was run. Every decode below is from Whisper text + sermon logic + cited Bible passages. The tail of the message (52:00–56:52) is the most garbled and most in need of an audio check or a larger-model re-transcription.

## Confirmation

I read the FULL raw `transcript_raw_autocaption.txt` (all 62 paragraphs / 6,756 words) and cross-checked ambiguous passages against the Whisper JSON timestamps. Every paragraph of the original was corrected, not skimmed. Scripture quotations he reads aloud (Habakkuk 2:14, John 17, John 1:14, John 21:25, Acts 1:8, Acts 2:1–4, Ephesians 1:14–18, Ephesians 4:11–13, Hebrews 12:2, Romans 11:29, Colossians 1:27, 1 John 4:8, Isaiah 26:3) were rendered in the King James wording he uses, not paraphrased into modern translations.

## (a) Systematic corrections table (before → after, with reason)

| # | Before (Whisper) | After | Reason |
|---|---|---|---|
| 1 | "water of God" | "Word of God" | Tiny-model mishearing, throughout. |
| 2 | "world of God" / "world" | "Word of God" / "Word" | "World" = "Word" throughout (same as Batch 1 captions). |
| 3 | "with climate" | "Borngreat Clement" | Jingle: "Borngreat Clement brings the voice of God". |
| 4 | "voice of dogs up" | "voice of God" | "dogs" = "God" (same as Batch 1 "dogsa"). |
| 5 | "Numa Domain" | "Pneuma Domain" | "Numa" = "Pneuma". |
| 6 | "Suken Augustates" | "[Salem City], Nsukka" | Outro: "Pneuma Domain Ministry International, Salem City, Nsukka, Nigeria". (Uncertain — flagged.) |
| 7 | "in Manuel" | "Immanuel" | "Emmanuel, meaning God with us". |
| 8 | "I will not live you of animals" | "I will not leave you comfortless" | John 14:18; "of animals" = "as orphans" (Greek: orphanos). Rendered "comfortless" (KJV). |
| 9 | "comfort of a criminal" | "Comforter" | "the purpose of the Comforter... is to now glorify the ministry of Jesus". |
| 10 | "day of petticles" | "day of Pentecost" | Acts 2:1. |
| 11 | "NONIA" | "koinonia" | Greek koinonia — fellowship, communion, communication, participation. |
| 12 | "five foot ministry" | "fivefold ministry" | Ephesians 4:11. |
| 13 | "auto and the finishers" / "auto our life" | "Author and Finisher" / "Author of our life" | Hebrews 12:2. |
| 14 | "division of levels" | "division of labour" | The Godhead's division of labour (Father/Son/Spirit assisting each other). (Uncertain — flagged.) |
| 15 | "School of the Day" | "[the dispensation of] God [above us]" | Dispensations: God above us / God with us / God in us. "School" = "dispensation" garble. (Uncertain — flagged.) |
| 16 | "12th of August" | "[John 1:14]" | "And the Word was made flesh" is John 1:14. (Uncertain — flagged.) |
| 17 | "For fast number 23, 237" | "chapter 1, [verse 27]" | Colossians 1:27, "Christ in you, the hope of glory". (Uncertain — flagged.) |
| 18 | "chapter 2 verse 1 down" | "chapter 2, verse 1 down" | Acts 2:1–4. |
| 19 | "24, he told them that a year year in Jerusalem" | "Acts 1:8, He told them that [ye shall receive power]" | Acts 1:8. (Uncertain — flagged.) |
| 20 | "espochristis unity" | "[this is] unity" | John 17 unity passage. (Uncertain — flagged.) |
| 21 | "where do the Venetians" | "where [the body] of Christ can agree" | "Venetians" = "body of Christ" garble. (Uncertain — flagged.) |
| 22 | "official chapter 4" | "Ephesians chapter 4" | "official" ≈ "Ephesians". |
| 23 | "book of people" | "book of [Hebrews]" | Hebrews 12:2. (Uncertain — flagged.) |
| 24 | "process of PUSH" | "process of [finishing it]" | "PUSH" garble in the Author/Finisher passage. (Uncertain — flagged.) |
| 25 | "efficiency after one" | "Ephesians [chapter 1]" | "efficiency" ≈ "Ephesians". |
| 26 | "reasonable for demons" | "[reasonable] for [us to see it]" | Garbled aside. (Uncertain — flagged.) |
| 27 | "world no inter you" / "world really no inter you" | "Word known to you" / "Word really known to you" | "no inter" = "known to". The series point: "The Spirit will make the Word known to you." |
| 28 | "auto of the book" / "auto of the world" | "Author of the book" / "Author of the Word" | "auto" = "Author". |
| 29 | "bad grunts you will keep to you that it didn't till May" | "[things] you will [know] that [are] not in the book" | Garbled; sense = the Author reveals things not written in the book. (Uncertain — flagged.) |
| 30 | "Genesis's revolution" | "[Even] Genesis, [its] revelation" | "Genesis's revolution" = "Genesis, its revelation". |
| 31 | "book on John that's the chapter 21 of the Bible" | "book of John, the last chapter... chapter 21" | John 21:25. |
| 32 | "Lordeans" / "our repentants Roman 11, 28, 28, 29" | "[the] Lord... Romans 11:29" | "gifts and calling of God are without repentance" is Romans 11:29. |
| 33 | "commasure" | "[measure]" | "have a [measure]" of relationship. (Uncertain — flagged.) |
| 34 | "pre-so-fought relationship" | "personal relationship" | "pre-so-fought" ≈ "personal". (Uncertain — flagged.) |
| 35 | "pro-Sugobin, perfected" | "[process of being] perfected" | "pro-Sugobin" garble. (Uncertain — flagged.) |
| 36 | "genocides present tense" | "[present tense]" | "the saints... are in the process" — "genocides" garble dropped. |
| 37 | "witch, if they should be written" | "which, if they should be written" | John 21:25, "the which, if they should be written every one". |
| 38 | "affa and the omega" | "Alpha and the Omega" | "affa" = "Alpha". |
| 39 | "Epipocallus" | "[Paul] was [praying] for [the Ephesians]" | Garbled name/reference in the Ephesians 1 passage. (Uncertain — flagged.) |
| 40 | "Liga. Ligo. Melagendo. Soul so predi. The hit the tear. Oh, paradilla." | "[Tongues.]" | Tongues passage, rendered as [Tongues]. |
| 41 | "booboosan, alabaya" / "Mehus" / "Fadau glory" / "Fadari" / "Sofia" / "Karabahata" | "[Tongues]" / "Glory" | Tongues and "Glory" refrains in the chant interlude. |
| 42 | "poor church" / "poche possession" | "purchased possession" | Ephesians 1:14, "the redemption of the purchased possession". |
| 43 | "pre-born discussion" / "pre-fallent sacrifice" | "[the] pre-birth [discussion]" / "[a] precious sacrifice" | "pre-born" ≈ "pre-birth"; "pre-fallent" ≈ "precious". (Uncertain — flagged.) |
| 44 | "ecuology" | "[economy of God]" | "within the economy of God". (Uncertain — flagged.) |
| 45 | "hair, I can face" | "[faith] I [can] face" | "hair" = "faith". |
| 46 | "refait the master" | "[means] the Master" | "Lord" means Master. (Uncertain — flagged.) |
| 47 | "Lord it oversteens" | "Lord [is] over [all things]" | "oversteens" ≈ "over all things". (Uncertain — flagged.) |
| 48 | "cow of love" / "cow of men" / "doulyer" | "[child] of love" / "[child] of [love]" | "cow" = "child". |
| 49 | "I'm a boy" (x2) | "I am a [boy]" | Kept as spoken (he calls himself a boy/child of God). |
| 50 | "I have no faith in the Lord" | "I have no [fear] in the Lord" | "faith" = "fear" in context ("I have no fear"). (Uncertain — flagged.) |
| 51 | "David, Jesus, God" | Kept as spoken | Chant fragment; meaning unclear. |
| 52 | "code of a logical label" | Kept as spoken | Chant fragment; meaning unclear. |
| 53 | "No inch of the world, polyghost and the Binkington" | "There is no [other] way. [The Holy] Ghost [is] the [Spirit of God]" | Heavily garbled; best-effort sense. (Uncertain — flagged.) |
| 54 | "seafood and a missing, an ion" | "[witness], and a [witnessing]" | "seafood" ≈ "witnessing". (Uncertain — flagged.) |
| 55 | "amish spirit" | "[same] Spirit" | "This same Spirit is on the increase". (Uncertain — flagged.) |
| 56 | "Fuf" / "vasfotit" | "[Ephesians]" | "Can we go to Ephesians?" (Uncertain — flagged.) |
| 57 | "at 30, 30, he held the poor heart in the temple" | "at [verse 15], he [says], 'I heard of your faith in the Lord Jesus, and love unto all the saints'" | Ephesians 1:15. (Uncertain — flagged.) |
| 58 | "first bullet in the chapter 1" | "first [verse] in the chapter 1" | "bullet" = "verse". |
| 59 | "big impad, tissue, condemnation" | "[word] of [truth], [and] condemnation" | Garbled. (Uncertain — flagged.) |
| 60 | "non-penetrated" | "[door] opened" | Garbled. (Uncertain — flagged.) |
| 61 | "message, face" | "[nation], [the] message, [the] face" | Garbled. (Uncertain — flagged.) |
| 62 | "tough one, the mind of the Holy Ghost" | "[tough] one, the mind of the Holy Ghost" | Kept, sense unclear. |
| 63 | "holy begotism" | "only begotten [Son]" | "For God so loved the world, that He gave His only begotten Son." |
| 64 | "remission of the spirit" | "remission of the [Spirit]" | Kept as spoken (he seems to mean "remission of sins" via the Spirit). (Uncertain — flagged.) |
| 65 | "energize the scripture" | "[energise] the Scripture" | Kept as spoken. |
| 66 | "hand of your feet" / "dead feet" | "[the faith he had in God was] seen in [their] faith" | Ephesians 1:15, "after I heard of your faith". (Uncertain — flagged.) |
| 67 | "grace of the curry" | "grace of [God]" | "curry" = "God". (Uncertain — flagged.) |
| 68 | "exotation" | "[exhortation]" | "They are going to call it exhortation". (Uncertain — flagged.) |
| 69 | "no jellos" / "whiz that guy down" | "no [jealousy]" / "[one] that [brings] them down" | Garbled. (Uncertain — flagged.) |
| 70 | "Scottish was spreading or whoever wars or Himalucha" | "[spoken of] in [the] message" | Garbled. (Uncertain — flagged.) |
| 71 | "Kranken creature" / "Gitu" / "cent love" | "[kind of] prayer" / "[praying]" / "[great] love" | Garbled. (Uncertain — flagged.) |
| 72 | "fae of the heart" | "[state] of the heart" | "fae" ≈ "state". (Uncertain — flagged.) |
| 73 | "Technical assistants say, Please not to keep thin" | "[The apostle] says, 'Cease not to give thanks for you'" | Ephesians 1:16. (Uncertain — flagged.) |
| 74 | "Delilah" | "[the Lamb of God]" | Garbled exclamation. (Uncertain — flagged.) |
| 75 | "Father of Toxic" / "podements" | "Father of [glory]" / "[eyes] of [your] understanding" | Ephesians 1:17. "Toxic" ≈ "glory"; "podements" ≈ "eyes". (Uncertain — flagged.) |
| 76 | "punk and ki" | "[two sides of a coin]" | "the Word and the Spirit, they are like [two sides of a coin]". (Uncertain — flagged.) |
| 77 | "topat" | "[it]" | "do not apply [it]". (Uncertain — flagged.) |
| 78 | "original feet" | "[power]" | "What is the power behind [it]?" (Uncertain — flagged.) |
| 69 | "latch" / "Prevenation way" | "[this]" / "[revelation]" | Garbled connectors. (Uncertain — flagged.) |
| 80 | "Nesvas" / "hasu praha" / "sit-mency" | "[Paul]" / "[he says]" / "[given]" | Garbled. (Uncertain — flagged.) |
| 81 | "Sinister the eyes" | "[It is] a light [in] the eyes" | "Sinister" ≈ "a light in". (Uncertain — flagged.) |
| 82 | "oldest man" / "shallot of the high priests" / "ceremonia are hungry" | "[Old Testament] man" / "[of] the high priests" / "[ceremonies], are [anointed]" | Garbled Old Testament priest illustration. (Uncertain — flagged.) |
| 83 | "sentence of portrait" | "sentence of [revelation]" | "portrait" ≈ "revelation". (Uncertain — flagged.) |
| 84 | "20C is for three" / "perfectity" / "Privacy efficiency of the three" | "Isaiah 26:3" / "perfect [peace]" / "[eyes] of the [understanding]" | Isaiah 26:3, "Thou wilt keep him in perfect peace, whose mind is stayed on thee". (Uncertain — flagged.) |
| 85 | "stop on the chastos" | "[road] to [the] place of prayer" | "chastos" garble. (Uncertain — flagged.) |
| 86 | "bigotos" / "artificial" | "[saint]" / "[praying]" | Garbled. (Uncertain — flagged.) |
| 87 | "low pass" / "pitch" | "low [place]" / "[a] pitch" | Garbled. (Uncertain — flagged.) |
| 88 | "chastos" (grow your chastos) | "[faith]" | "This is how to grow your faith". (Uncertain — flagged.) |
| 89 | "holy convict" | "holy [place]" | "convict" ≈ "place". (Uncertain — flagged.) |
| 90 | "eyes of the sun" | "eyes of [understanding]" | "sun" = "understanding" (misheard). |
| 91 | "Mmmm. Don't give up! You're not confused" | "[Singing.] 'Don't give up! You're not confused.'" | Song interlude ~46:34–48:42; Whisper captured only fragments. |
| 92 | "evisit the tank" / "no fool" / "angu" / "pop us" | "[show] the [truth]" / "not a [fool]" / "[anguish]" / "[and] pop us" | Garbled love passage. (Uncertain — flagged.) |
| 93 | "Leghand English's son" / "2 00" | "[The] English [is] hard" / "[I asked] you" | Garbled aside about his English. (Uncertain — flagged.) |
| 94 | "Prosperian" / "goodener" | "[prosperous one]" / "[good] man" | Garbled. (Uncertain — flagged.) |
| 95 | "Shaviet testimony" / "prebullitions" | "[testimony]" / "[message]" | Garbled. (Uncertain — flagged.) |
| 96 | "one million John" | "one million [words]" | Garbled. (Uncertain — flagged.) |
| 97 | "prejise of the Vatican" | "[apostle]" | Garbled. (Uncertain — flagged.) |
| 98 | "Zen molecules" | "[mind] of Christ" | "To be sent with the mind of Christ in our mind". (Uncertain — flagged.) |
| 99 | "Constitution law him" | "[God] [is in] him" | Garbled. (Uncertain — flagged.) |
| 100 | "water you" | "[Word]" | "Please don't fall in this mystery of the Word". |
| 101 | "A ton of the world" | Kept as "[He] is the custodian of the Word" | "A ton" garble before "He is the custodian of the Word". (Uncertain — flagged.) |
| 102 | "Seren" / "fishhead" | "amen" / "[feet]" | "Can I hear you say amen?" / "Can you stand upon your feet?" |

Capitalisation applied throughout: God, Holy Spirit, Holy Ghost, Jesus, Christ, Lord, Word (when = Word of God), Bible, Scripture, Father, Son, Emmanuel, Satan, Moses, Abraham, Paul, David, Philip, John, Peter, KJV. Sentence breaks and punctuation added throughout (Whisper had almost none). Congregational responses ("hallelujah", "amen", "say amen") kept as spoken. The "Jesus! Jesus!" chant (~24:39–26:14) and the song interlude (~46:34–48:42) are compressed and marked [Tongues]/[Singing]; the long tongues/prayer stretch 57:20–59:56 after the preaching end is excluded.

## (b) Passages dropped as unrecoverable (not rendered in the transcript)

| # | Approx. time | Whisper text | Why dropped |
|---|---|---|---|
| D1 | ~33:00 | "We are Japanese movies and psychiatry people." | No recoverable sense in context (between "It is now for inspiration" and "Did the Lord Jesus pray..."). |
| D2 | ~52:30 | "The Shaviet testimony, this promise. He was for a desire that he had sent notes, prebullitions." | No recoverable sense; possibly a testimony introduction. |
| D3 | ~55:00 | "The wife of I desire that he has sent notes, as the police in prison. They are saying what they did to us." | No recoverable sense; possibly a garbled testimony about a wife/prison. |
| D4 | ~24:00 | "I'm a cow of men, and I'm a doulyer." | Rendered as "I am a [child] of love" (see #48); the "doulyer" fragment has no recoverable sense. |
| D5 | ~35:00 | "So, the spirit of God. Who makes the world know to you. That what knowing is what brought me to this place." | Partially rendered; "That what knowing" fragment dropped. |

## (c) Sentences I am unsure about (decodes to verify against the audio, or with a larger Whisper model)

1. "www.pneumadomain.com" (03:30) — Whisper: "www.newmadoment.com". The 2019 website URL; NOT verified against any source.
2. "[Salem City], Nsukka, Nigeria" (01:01:00) — Whisper: "Salency, and Suken Augustates, Nigeria". Salem City is the conference venue per MEMORY.md, but the outro wording is uncertain.
3. "division of labour" (05:00) — Whisper: "division of levels".
4. "John 1:14" (08:00) — Whisper: "12th of August".
5. "Colossians 1:27" (08:00) — Whisper: "For fast number 23, 237".
6. "Acts 1:8" (09:00) — Whisper: "24, he told them that a year year in Jerusalem".
7. "book of [Hebrews]" (11:00) — Whisper: "book of people".
8. "[process of finishing it]" (11:00) — Whisper: "process of PUSH".
9. "where [the body] of Christ can agree" (10:30) — Whisper: "where do the Venetians".
10. "Ephesians [chapter 1]" (12:30) — Whisper: "efficiency after one".
11. "[things] you will [know] that [are] not in the book" (13:00) — Whisper: "bad grunts you will keep to you that it didn't till May".
12. "Romans 11:29" (14:00) — Whisper: "Roman 11, 28, 28, 29".
13. "personal relationship" (15:00) — Whisper: "pre-so-fought relationship".
14. "[process of being] perfected" (15:00) — Whisper: "pro-Sugobin, perfected".
15. "[Paul] was [praying] for [the Ephesians]" (18:00) — Whisper: "Epipocallus".
16. "There is no [other] way. [The Holy] Ghost [is] the [Spirit of God]" (21:00) — Whisper: "No inch of the world, polyghost and the Binkington".
17. "[witness], and a [witnessing]" (21:30) — Whisper: "seafood and a missing, an ion".
18. "[a] precious sacrifice" (22:30) — Whisper: "pre-fallent sacrifice".
19. "I have no [fear] in the Lord" (24:00) — Whisper: "I have no faith in the Lord".
20. "Father of [glory]" (27:00) — Whisper: "Father of Toxic".
21. "[two sides of a coin]" (27:30) — Whisper: "punk and ki".
22. "Isaiah 26:3" (31:00) — Whisper: "20C is for three".
23. "[road] to [the] place of prayer" (31:30) — Whisper: "stop on the chastos".
24. "This is how to grow your [faith]" (32:00) — Whisper: "grow your chastos".
25. "eyes of [understanding]" (32:00) — Whisper: "eyes of the sun".
26. "at [verse 15], he [says], 'I heard of your faith in the Lord Jesus, and love unto all the saints'" (28:30) — Whisper: "at 30, 30, he held the poor heart in the temple".
27. "[the] mind of Christ" (56:00) — Whisper: "my Zen molecules".
28. "He is the custodian of the Word" (56:30) — Whisper: "A ton of the world. He is the custodian of the world."
29. The entire tail from ~52:00 ("Now, this is nothing [more]...") to 56:52 — best-effort reconstruction of heavily garbled Whisper; a larger-model re-transcription or human re-listen is recommended before any publication.
30. The "Don't give up! You're not confused" song (~47:00) — only fragments captured by Whisper; the song's actual words are not established.
