# Corrections Log — Queue 19: The Mystery of Acceptance

Speaker: Pastor Mathias Okoh (Guest Minister) · Video: https://www.youtube.com/watch?v=ZNqNvIU_ZOg
Uploaded 2020-11-17 · Preaching: 04:55 – 01:18:12 · Corrected file: `transcript.txt`
Source: raw YouTube auto-captions (`transcript_raw_autocaption.txt`, 8,445 words) + SRT `ZNqNvIU_ZOg.en-orig.srt`
Method: sentence-by-sentence correction against sermon context and the Bible passages cited.
Nothing else was touched: no other queue folder, no transcribed.json, no site/, no dist/.

## Word count

- Corrected transcript (preaching body, excluding header): **8,404 words**
- Original captions: 8,445 words. The drop is from removing echoed/repeated caption
  fragments and collapsing garbled syllables into single `[unclear]` marks, partly offset
  by bracketed editorial words ([the], [a], [unclear] etc.) added to make sentences
  grammatical. No teaching content was cut.
- Paragraphs: 26.
- `[unclear]` tokens: **22** (listed in §B below).
  No nonsense words were left in; no names, places, dates, or prophetic lines were invented.

## Audio verification — PARTIAL (Whisper clips)

The full audio downloaded fine (YouTube block lifted; q019_audio.mp3, 45.6 MB, 4705s),
and faster-whisper **tiny** was run on **15 targeted 45–60s clips** around the garbled
passages (work-q19q20/whisper_clips.txt, clips q019_A–O). Whisper tiny garbles Nigerian
English heavily (it hears "anointing" as "19th", "Ziba" as "Zibapur"), so it is used
only as a second opinion, never as the sole source. It **confirmed**: the 2 Samuel 9
reading and "don't be labouring" (clip E), "sack the person" / "your pay did not
increase" (clip F), "even as what I'm saying is just too strange" and Shimei/beard
(clip G), "a corn of wheat"-style KJV readings elsewhere, and the "Pastor Borngreat /
Pastor Mathias" two-name structure (clip K). It **could not resolve** any §B passage.
A full-audio Whisper run was started but died when the VM was replaced mid-task
(~15:29 WAT); the clip checks are the audio evidence on file. The decodes flagged
"(uncertain)" below should be checked against the full audio if a better model
or a human listen becomes available.

## Confirmation

I read the FULL raw `transcript.txt` (all 8,445 words) and cross-checked ambiguous
passages against the SRT timestamps. Every paragraph of the original was corrected,
not skimmed. Scripture quotations he reads aloud (2 Samuel 9:1–4, 2 Samuel 5:8,
2 Samuel 16:1–4, 2 Samuel 19:23–30, Acts 21:19–26, Acts 21:26–31, Deuteronomy 33:24,
Romans 15:30–31) were rendered in the King James wording he uses, with his
"simpler version" (modern-translation) readings kept as read.

## (a) Systematic corrections table (before → after, with reason)

| # | Before (captions) | After | Reason |
|---|---|---|---|
| 1 | "second somewhere second summer 13" / "second summary 9" | "2 Samuel... 2 Samuel 9" | The passage read is 2 Samuel 9:1–3. |
| 2 | "saul sucks to kill david" | "Saul sought to kill David" | "sucks" = "sought". |
| 3 | "jonathan the son of david" | "Jonathan, the son of Saul" | Jonathan was Saul's son; the sermon itself says "his father" Saul. A caption error, corrected on the facts. |
| 4 | "house of food" / "house of salt" / "house of soul" | "house of Saul" | "food"/"salt"/"soul" = "Saul" throughout. |
| 5 | "zebra" / "biba" / "zivaki" | "Ziba" | The servant's name, 2 Samuel 9. |
| 6 | "who makya the son of anja in ludiban" | "Machir, the son of Ammiel, in Lo-debar" | 2 Samuel 9:4 KJV. |
| 7 | "he fell down from the nose" | "he fell down from the nurse" | 2 Samuel 4:4 — his nurse took him up and fled; he fell and became lame. |
| 8 | "five verse eighteen chapter five five verse eight" | "2 Samuel 5:8" | The gutter/Jebusites/lame-and-blind text he reads. |
| 9 | "the christians who waxing in the office" | "The Christians who are working in the office" | "waxing" = "working". |
| 10 | "my feeble checks" / "my fiboce" / "metric came" | "my Mephibosheth" / "Mephibosheth came" | The lame son's name throughout. |
| 11 | "dying are all that patented unto mexico" | "thine are all that pertained unto Mephibosheth" | 2 Samuel 16:4 KJV. |
| 12 | "you will refund me" | dropped; "You will be farming for him. You will be labouring for him" | 2 Samuel 9:10 — Ziba, his sons and servants till the land for Mephibosheth. "refund" is a garbled echo. |
| 13 | "see you don't be level" | "See, you don't be labouring!" | Whisper clip E heard "don't be laboring". (Uncertain — flagged.) |
| 14 | "wendy back in with another tree" | "went back in with another trick" | "wendy" = "went [back]"; "tree" = "trick" (Ziba's second deception). (Uncertain — flagged.) |
| 15 | "shema" / "trimmed his bird" / "dressed his mom" | "Shimei" / "trimmed his beard" / "dressed his feet" | 2 Samuel 19:23–24 KJV. |
| 16 | "for all of my father's house were bought dead men" | "were but dead men before my lord the king" | 2 Samuel 19:28 KJV. |
| 17 | "why speakers thou any more of thy matters" | "Why speakest thou any more of thy matters?" | 2 Samuel 19:29 KJV. |
| 18 | "yeah let him take all" | "Yea, let him take all" | 2 Samuel 19:30 KJV. |
| 19 | "read bible evil as what i'm saying" | "read [the] Bible, even as what I'm saying" | "evil" = "even". Whisper clip G confirms "even as what I'm saying is... strange". |
| 20 | "act up apostle chapter 21" / "trophy mosque and efficient" | "Acts of [the] Apostles, chapter 21" / "Trophimus an Ephesian" | Acts 21:29. |
| 21 | "the prosecutor of the church" | "the persecutor of the church" | Paul persecuted the church (Acts 8–9). |
| 22 | "he was arrested by god and the abandoned he forgot sent that brought him into the food" | "he was arrested by God, and he abandoned [unclear] that brought him into the fold" | Whisper clip I confirms "arrested by God" and "brought him into the food/fold". The middle clause is unrecoverable. |
| 23 | "3 000 people died on the day they brought my own message to a thousand souls" | "3,000 people died on the day they brought [it]. My own message, 3,000 souls were saved." | Exodus 32:28 (3,000 died) vs Acts 2:41 (3,000 souls added). BUT Whisper clip J heard "30,000" twice — flagged, see §C. |
| 24 | "brethren came great bro brethren" | "brethren came, great brethren" | Kept as spoken. |
| 25 | "during barrier" | "during burial" | Funerals, alongside marriage and child dedication, throughout. |
| 26 | "it is not a muscle" | "It is not a must" | "Is it a must? It is not a must." (Uncertain — flagged.) |
| 27 | "customer tradition" | "custom and tradition" | Repeated phrase in the message. |
| 28 | "external estana" / "holiness is sestana" | "external, external, external" / "holiness is external" | His point: the circumcision/holiness message of Moses is external. (Uncertain — flagged.) |
| 29 | "joshua remove your shield" | "Joshua, 'Remove your shoe'" | Joshua 5:15 (and Moses, Exodus 3:5). |
| 30 | "follow peace with all men then holiness" | "Follow peace with all men, and holiness" | Hebrews 12:14. |
| 31 | "he will see your feet the tablecloth will cover it" | "He will not see your feet — the tablecloth will cover it" | Sense demands "not" (nobody sees your leg at the table); both captions and Whisper lack it — flagged, see §C. |
| 32 | "i have a covenant father" | "I have a covenant [with your] father" | David to Mephibosheth: the covenant was with Jonathan his father. |
| 33 | "every animalis will keep you from thinking" | "Every animosity will keep you from thinking" | "animalis" ≈ "animosity". (Uncertain — flagged.) |
| 34 | "you increase your work and your pain did not increase" | "You increase your work, and your pay did not increase" | Whisper clip F confirms "you pay [did] no increase". |
| 35 | "if they saw the person with them with the money when they added to your own" | "If they sack the person, will they add the money to your own?" | Sense of the sack-others illustration; Whisper clip F confirms "suck/sack the messages". (Uncertain — flagged.) |
| 36 | "there was break everybody was about to die" | "there was a shipwreck, everybody was about to die" | Acts 27. |
| 37 | "he said if if and if righteousness can be obtained by the law then death of jesus is in vain" | "If righteousness can be obtained by the law, then [the] death of Jesus is in vain" | Galatians 2:21. |
| 38 | "let new mother men be blessed with children" | "Let Asher be blessed with children; let him be acceptable unto his brethren, and let him dip his foot in oil" | Deuteronomy 33:24 KJV. |
| 39 | "you find die you find die even without makeup you find" | "You [are] fine, you [are] fine, even without makeup, you [are] fine" | "find" = "fine" (Nigerian pronunciation); both captions and Whisper hear "find". (Uncertain — flagged.) |
| 40 | "is called a sentence it is a gift of an acceptance" | "is called acceptance. It is a gift, the gift of acceptance" | Whisper clip N confirms "Ascentance... Keeps of Anacetas" = acceptance / gift of acceptance. |
| 41 | "roman chapter 15 verse 13 and 31 also close romans 15 verse 13 21" | "Romans chapter 15, verse 13 and 31... Romans 15, verse 13, [verse] 30, 31" | He reads Romans 15:30–31 ("that my service... may be accepted of the saints"). |
| 42 | "that my certificates may be worth maybe accepted of this" | "that my service, that my business, that my preaching, that my marketing, that my certificates may be accepted of the saints" | Romans 15:31, with his own applications. |
| 43 | "you have the cheapest price i need to dump your owner give another person" | "You have the cheapest price, and they dump your own and give [it to] another person" | Sense of the proposals illustration. (Uncertain — flagged.) |
| 44 | "you give quotations... and add prizes on top" | "add prices on top" | "prizes" = "prices". Whisper clip O confirms "prizes on top". |
| 45 | "we have pastor boundaries we have pastor matthias" | "We have Pastor Borngreat, we have Pastor Mathias" | Luke 16:31 paraphrase — "they have Moses and the prophets" rendered with the present-day preachers. "boundaries" ≈ "Borngreat"; Whisper clip K heard "Bambri". (Uncertain — flagged; a name decode.) |
| 46 | "the whole city of jerusalem wasn't an opera" | "the whole city of Jerusalem was in an uproar" | Acts 21:31. |
| 47 | "he doesn't i see i don't know how" | "He doesn't... [unclear]. I don't know how" | Fragment left [unclear]. |
| 48 | "he just painted" (Hitler) | "he just fainted" | "painted" = "fainted" (the person did not die). (Uncertain — flagged.) |
| 49 | "lazarus was born next when he went to heaven" | "Lazarus was [unclear] when he went to heaven" | Unrecoverable; not guessed. |
| 50 | "send lazarus let lazarus go to the ex" | "Let Lazarus go to the earth" | Luke 16:27–28 — "I have five brethren". |

Capitalisation applied throughout: God, Holy Spirit, Holy Ghost, Jesus, Christ, Lord, Word
(when = Word of God), Bible, Scripture, Father, Son, Moses, Abraham, Noah, David, Saul,
Jonathan, Mephibosheth, Ziba, Paul, James, Peter, Asher, Pneuma Domain. Sentence breaks
and punctuation added throughout (the captions had almost none). Congregational responses
("yes sir", "hallelujah", "say amen") kept as spoken. The sung bits are marked [Singing]
where the preacher breaks into song.

## (b) Passages left [unclear], with approximate SRT timestamps and why

| # | Approx. time | Passage | Why unrecoverable |
|---|---|---|---|
| U1 | 00:05:19 | "I'll read [a] long passage. [unclear]. Yes, Andrew..." | "shots yes andrew" — Whisper clip A heard "Shots. Yeah, go around" — no resolve. The "shots" word and the aside about Andrew are garbled in both sources. |
| U2 | 00:14:30 | "but that man is [unclear]. He's lame, he's lame." | A descriptive word before "he's lame" ("he's true"? "he's slim"?) is garbled; not guessed. |
| U3 | 00:14:35 | "He's just like the [unclear]." | The comparison word ("the world"?) is garbled; not assumed. |
| U4 | 00:14:50 | "Is it that... [unclear]?" | The girl-description aside is garbled; not guessed. |
| U5 | 00:24:55 | "Every [unclear] could not stop David from showing kindness to Mephibosheth" | Captions "every disney person"; Whisper "every disease is a blessing". Candidates "device"/"destiny" considered and NOT used — too speculative. |
| U6 | 00:30:45 | "Ziba, you see how Ziba is. [unclear]." | "it king above before you see happy" — garbled; Whisper clip F did not resolve it. |
| U7 | 00:38:00 | "There is no land, no [unclear] here" | The word after "no land, no..." is garbled; not guessed. |
| U8 | 00:38:53 | "Okay, now, this is [unclear]. Go to [the] book of Acts" | Captions "sport food test permit"; Whisper clip H "food, food, test, and maintenance" — no resolve. |
| U9 | 00:40:45 | "he abandoned [unclear] that brought him into the fold" | "the abandoned he forgot sent" — Whisper clip I confirms the frame but not the middle clause. |
| U10 | 00:44:30 | "Often, but to hell with you... [unclear]. No deception." | The clause after "to hell with you" is garbled; not guessed. |
| U11 | 00:47:10 | "Even the way I'm walking, the pastor is bouncing, it's [unclear]." | The last word ("it's start holding" in captions) is garbled. |
| U12 | 00:52:40 | "He doesn't... [unclear]. I don't know how" | Fragment after "He doesn't" is garbled. |
| U13 | 00:57:00 | "I saw [unclear] in hell, because she walked over... [unclear]." | The heaven/hell anecdote is heavily garbled; the "tie in hell" joke and "Hitler... just fainted" around it are kept. |
| U14 | 00:58:30 | "He's not [unclear]. Lazarus was [unclear] when he went to heaven." | Two fragments in the rich-man/Lazarus retelling are garbled. |
| U15 | 01:00:20 | "Stand for the truth that you know. Until somebody [unclear]." | The conditional clause is garbled. |
| U16 | 01:01:00 | "...only one person, that is a woman, is not [unclear]." | The ending of the "God's will puts you in bondage" aside is garbled. |
| U17 | 01:07:30 | "Do it whatsoever, to behave like that, you become a victim. [unclear]." | "passport" in captions is garbled; not guessed. |
| U18 | 01:08:09 | "It is the spirit of Ziba that wants to ruin the reputation of men. [unclear], brethren." | Captions "hispanic brotherhood"; Whisper clip L "His back is not under" — no resolve. Possibly "listen, brethren". |
| U19 | 01:13:20 | "May my [unclear] be acceptable to all" | Captions "may my tears be acceptable"; Whisper clip M "This is my share. With a set of books" — no resolve. The noun (message? ministry? teaching?) was not invented. |
| U20 | 01:18:04 | "they will give [it to] you... they will leave you... [unclear]." | "they will leave you discord what" — Whisper clip O "they will give you the only way" — no resolve. |
| U21 | 00:18:33 | "Did I say [it]? Oh God, the man, he is lame." | "the mano he is what he is lame" — Whisper clip B heard "the man who is what he is living"; the middle fragment is dropped as garbled, the sense ("the man, he is lame") kept. |
| U22 | 00:23:28 | "He will not see your feet — the tablecloth will cover it." | Rendered with "not" on the sense (see #31); both captions and Whisper lack it — flagged, see §C. |

## (c) Sentences I am unsure about (decodes to verify against the audio when it becomes available)

1. "Pastor Borngreat" for "pastor boundaries" (01:01:11) — the Luke 16 paraphrase naming the present-day preachers. Whisper heard "Bambri".
2. "3,000" vs "30,000" for the Exodus 32 deaths and the souls saved (00:43:26) — captions say 3,000 (which matches Exodus 32:28 and Acts 2:41); Whisper clip J heard "30,000" twice.
3. "He will not see your feet" (00:23:28) — "not" is supplied on sense; both ASR sources omit it.
4. "You don't be labouring!" (00:26:12) — Whisper clip E heard "don't be laboring".
5. "went back in with another trick" (00:30:41) — "wendy... tree" in captions.
6. "Every animosity" (00:31:35) — "every animalis" in captions; clip F ended right at this phrase.
7. "Is it a must? It is not a must" (00:59:30) — "is it a mosque it is not a muscle" in captions.
8. "holiness is external" (00:47:00) — "holiness is sestana" in captions.
9. "If they sack the person, will they add the money to your own?" (00:31:00) — Whisper clip F supports "sack".
10. "You're fine... even without makeup you're fine" (01:14:45) — both ASR sources hear "find"; Whisper clip N "you find that... even with that makeup".
11. "he just fainted" for "he just painted" (Hitler aside, ~00:57:30).
12. "You have the cheapest price, and they dump your own and give [it to] another person" (01:17:36).
13. "Let Asher be blessed with children" (Deut 33:24, ~01:12:00) — "let new mother men" in captions.
14. "but that man is [unclear]. He's lame, he's lame" (00:14:30) — the descriptive word Ziba adds ("he's true"? "he's slim"?) could not be recovered; left [unclear].
15. The opening "shots / yes, Andrew" aside (U1) and the "every [unclear]" phrase (U5) — highest priority for a human listen.

## (d) points.md — checked, not edited after writing

`points.md` was written from the corrected transcript: 10 points, scripture list and key quotes all match the corrected text (2 Samuel 9, Acts 21, Hebrews 12:14, Romans 15:30–31, Deuteronomy 33:24, Luke 16, Exodus 32).
