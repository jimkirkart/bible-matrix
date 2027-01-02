# Notes of s-U0040: concept study of U0040, Zion and the place YHWH chose for his name: the city and the house of YHWH

Analyst: s-U0040 (concept analyst, Pass 3, phase 4; analyst A08 in `facts/analysts-of-the-concept-studies.md`, where my earlier identifiers are s-U0157, s-U0156, s-U0627, s-U0628, s-U0639, s-U0541, s-U0476 and s-U0458). Clone: /home/user/analysts/study-09, branch pass3. Begun 2027-01-02.

## Why this concept was taken up

I took up U0040 directly after finishing U0458 (YHWH chooses Jerusalem again). U0458 stands beneath U0040 in the list [agreed; decided d01, D01-63]. In that study I read the first and standing choice of the place and the city (Deut 12; 1 Kgs 8; 11:13, 32, 36; 14:21; 2 Kgs 21:7; 23:27; 2 Chr 6:6; 12:13; 33:7; Ps 78:67-68; 132:13; Neh 1:9), which are U0040's passages, and set them apart there as a first choice; and I handed on (U0458.H2) the reading of «עוֹד», whose answer bears on the doubt recorded with D01-63, that the renewal may be only a moment within U0040. U0040 stood waiting in the first group of the order of studies (rank 1, item 7). I recommended it in my report on U0458, and the agent that assigns the work assigned it to me. It is studied as a study of its own, from its own entry (concept list 42, with its cross-reference at 20.2 beneath U0039), its thirteen merged records and its open disagreements; every passage is read again for this concept, and nothing from the U0458 record is carried over unread.

## Prayer at the start

I prayed that God's name be hallowed in this study of the place he chose for his name, that his kingdom come and his will be done in the work, that he give me wisdom in faith, guide the reading by his Spirit so that it brings no error into his word and alters nothing in it, forgive my errors and deliver me from evil, asking in the name of Jesus, with thanksgiving.

## Read for this study (the reading stage)

- The assignment U0040.md in full, with the points from the first review (including those added since U0458: the analysts' file for signatures, the Psalms placed by heading or content, direction between overlapping books, no link on an open reading, removed links in every form, the SBLGNT marks within spans).
- The coordinator's direction with this assignment: the second review held back links on Gen 3 and on the Job passages of U0541 that rested on later disclosure or an open reading; this study follows the same line.
- The brief (BRIEF-concept-study.md), the Pass 3 instructions and the specification of meaning, each in full, again for this study.
- The reference of facts: `order-of-writing.md` (the rule, how the ranges were set, the order and its overlaps, the books dated by tradition, the unclear testimonies and the discrepancies), and the entries of the books used, as they are used (recorded below under Facts); `facts/analysts-of-the-concept-studies.md`.
- The rules of the council that the reviews apply: d01 rules 1-6 (`register/decisions-review1-d01.md`), d04 R1-R8, d07 R1-R5 (with R3a), d10 rules 1-11; and the second review of my own earlier studies U0541 and U0476 (`reviews/review-2-d05.md`), with its corrections, which I take as guidance here (Gen 3; Job; Ps 106 placed by content; SBLGNT marks).
- The entry: concept list 42 (U0040) in full, with its cross-reference 20.2 beneath U0039, and the heads of the contained units 42.1-42.20.
- The thirteen merged records: Ps.P3.CON06; Deut.concept.14; Josh.P3.concept.25; Isa.P3.CON21; Jer.P3.concept.22; 1Kgs.P3.concept.05; 2Kgs.P3.concept.20; 1Chr.concept.6; 2Chr.P3.concept.06; Hag.concept.1; Zech.P3.concept.14; Ezra.concept.3; Neh.concept.23.

## Stages and commits

1. Reading: commit d775c4f6 ("s-U0040: reading stage; notes begun").
2. Locating and judging: scripts in /home/user/scratch/study-09 (u040_loc.py with the patterns of u040_pats.txt; u040_span.py prints the exact words of a typed phrase; u040_check.py locates every typed span; u040_sec2.py prints the section 2 tables from the rows typed in u040_data.py). 782 Old Testament and 281 New Testament verses located and read in context; a second New Testament pass for ναῷ, τοῦ οἴκου σου, τὸν οἶκον τοῦ πατρός μου, ἐν τῷ τόπῳ τούτῳ, χειροποίητος.
3. Record: commit 761c5880 ("s-U0040: concept study U0040 record ..."), with the facts of Ecclesiastes and Obadiah signed.
4. Queue and handed-on: commit c536fde7 ("s-U0040: queue (255 concept links, 1 link change), handed-on H1-H13"). The diff was checked append-only (256 lines added, none deleted) and every line of every queue.jsonl and of handed-on.jsonl parses as JSON.
5. Notes closed: this commit.

## Judgements to resume from

- Tests T1 (named) and T2 (shown), and what is not counted, as in record section 1. Passages showing only a contained concept, or a concept whose placement beneath U0040 is open, are counted apart with no link (d01 rule 5); a passage that also shows U0040's own content (the choice, the name, Zion, the city, the one place) is linked "beside" the other concept.
- In the Old Testament the house passages are linked because the entry's includes name them (Kings, Chronicles, Jeremiah 7, the Psalms). In the New Testament the temple passages that show only God's house are counted apart under U0569, whose placement is disputed (H2); John 4:20 is linked, because the one place is U0040's own.
- U0273 is read by its limit (Obadiah, Joel; holiness lost and restored); other "holy mountain" passages are linked to U0040 (H10).
- U0525 (one member): Neh 10:33-40 and 13:10-14 counted apart (H3).
- Earlier passages whose bearing on the place only a later text states (Shiloh, Moriah, the threshing floor, Exod 15:17) are not counted (d07 R3), as the coordinator directed after the second review of U0541.
- Judgements changed during the reading, before the record was written: Isa 1:21-26; 40:9; 41:27; 51:17-23; 54:1-17; 61:3; 37:21-32; Jer 30:17-18; Ps 137:5-6 not counted (Zion addressed as the people, or nothing said of the place as YHWH's); Isa 57:13; 65:11; Zeph 3:11 linked (U0273 limited to Obadiah and Joel); Mic 4:6-8 apart (U0369 names 4:7); Joel 2:1 apart (U0273 names it); Ps 69:10 linked (Psalms house passage under the entry's includes); Jer 34:15 added (the house called by the name).

## Counts

357 passages: 255 with a concept link queued, 100 held by the merged records, 2 counted apart under U0525; further passages counted apart under contained concepts are listed in record section 2, part B. Queue: 256 lines in 26 books (255 concept links; 1 link added, Jer.26.7a → Jer.26.1b). Handed on: U0040.H1-H13. Divergent readings: D1-D12.

## Facts

Used: the entries of every book in the record header. Each had ten or more signatures except Ecclesiastes (6) and Obadiah (3), which I had not signed under an earlier name. I verified both:
- Ecclesiastes: the testimony's words stand in the text, Eccl 1:1 «דִּבְרֵי קֹהֶלֶת בֶּן־דָּוִד מֶלֶךְ בִּירוּשָׁלִָם», 1:12 «אֲנִי קֹהֶלֶת הָיִיתִי מֶלֶךְ עַל־יִשְׂרָאֵל בִּירוּשָׁלִָם», 12:9-10; the author implied, not named, as the entry's "unclear" says.
- Obadiah: Scripture names the prophet only (Obad 1); the tradition is in the library's Seder Olam Rabbah 20 (Sefaria, Warsaw 1904): «חזון עבדיה וגו' (עבדיה א א), אימתי היתה מלחמה זו, בימי אמציה», as the entry states.
Signed both as s-U0040, 2027-01-02 08:40. Psalms, 2 Samuel, 1 Kings, 1 Chronicles, Malachi, Romans, Matthew, John and Acts carry an earlier signature of mine; all others used have ten or more.

## Sources

All from the repository and the library: the books' plain.md, matrix.md, links.jsonl and queue.jsonl; the OSHB XML for the Qere forms; the CCAT LXX; the apocrypha-pseudepigrapha branch (read with git show, never written); Seder Olam Rabbah 20 in the library. Nothing was downloaded; no source was refused.

## Refusals

None. No tool or permission check refused an action.

## The next concept

Closely related and waiting: U0273 (Zion holy, YHWH's holy mountain), whose limit H10 turns on, and U0432 ("Hear in heaven and forgive": prayer toward this place), whose passages were read here in full (1 Kgs 8:31-53; 2 Chr 6:22-39; Isa 37:14-20; Jonah 2; Dan 6:11) and counted apart. U0273 bears most directly: the study read every "holy mountain" passage in both testaments and linked those outside Obadiah and Joel on the reading of U0273's limit.

## Prayer at the close

I gave thanks to God for the reading of the place he chose for his name, asked him to forgive what I have misread or missed, and prayed that nothing in this record alter or add to his word, and that what is handed on be judged rightly by those who take it up.

Status: finished 2027-01-02.
