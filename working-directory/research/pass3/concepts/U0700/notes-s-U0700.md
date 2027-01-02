# Notes of s-U0700: concept study U0700, "The measure of sins filled before judgement"

Analyst: s-U0700. Date: 2027-01-02. Clone: /home/user/analysts/study-04, branch pass3. Assignment: /home/user/tools/studies/U0700.md. The order of studies (line 271) records it as "assigned 2027-01-02, study-04, taken up by s-U0744".

## Why this concept was taken up after U0744

This analyst took up U0700 directly after finishing U0744 (The Lord is patient, not willing that any perish). U0744's reading bore directly on it:
- The text gives the measure of sins as the other stated reason for the delay of judgement (Gen 15:16; 1 Thess 2:16; Matt 23:32).
- 2 Macc 6:14 uses μακροθυμέω for the waiting until the sins are full.
- U0744 handed the relation of the two reasons on as its H7.
The assigning agent then assigned U0700 to this analyst. It was studied as a study of its own, from its own entry and the passages that the entry and its book record cite.

## Prayer at the start

I prayed at the start of this study, in the name of Jesus and with thanksgiving, that God's name be hallowed and his will done in it, for wisdom to read what he says of his judgement as the authors meant it, for forgiveness of my faults, and that the Holy Spirit keep the work from adding to or taking from his word.

## What was read first

- BRIEF-concept-study.md, pass-3-instructions.md (the whole, with phase 4, the order and the review of the concept studies) and specification-of-meaning.md, each read again in full today after the pull. The instructions had last changed at 01:58 UTC today (v4). facts/order-of-writing.json was read for every book used.
- The assignment in full, with its points from the first review. Each point is applied:
  - Every link discussed was looked up in the matrix, in `pass3/links.jsonl` and in `queue.jsonl` with lk.py. The outputs are saved in /home/user/scratch/study-04/u700/lk1.txt and lk2.txt.
  - INDEX.md and the library were checked before any source was used. Targum Onkelos on Gen 15 (line 303), Charles's Greek Testaments (line 20) and the SBLGNT apparatus for 1 Thessalonians, Matthew and Revelation were already held. Nothing was downloaded, and no web request was made.
  - Every open matter is recorded with each reading and handed on (H1-H8). This includes H1, H2 and H3, where the study's reading inclines to one option.
  - A concept link is queued on every matrix passage of every counted passage that 1Thess.P3.concept.27 does not hold.
  - The tests A-C were applied to every counted passage (table below). P08 (Rev 14:17-20) meets B only through Joel 4:13, and this is stated in the record.
  - Hebrew and Greek are quoted as the edition prints them. Ketiv forms are quoted unpointed and marked, with the Qere from macula-hebrew: Dan 9:24 «ולחתם חטאות» (Qere וּלְהָתֵם חַטָּאת); Isa 65:7 «על» (Qere אֶל); Jer 51:13 «שכנתי» (Qere שֹׁכַנְתְּ); Josh 24:8 «ואבאה» (Qere וָאָבִיא). Omissions are marked "...". SBLGNT sigla are left out.
- The entry U0700 (concept-list.md 224.1.1.11; list/w10-entries.md), its merged record 1Thess.P3.concept.27 and the 1 Thessalonians records named in the record's header.
- The council's files on U0700: first-group-d10.md (not selected), second-group-d10.md and second-group-review-d05.md (strong, rank 1), d10-decisions.md part three (for the concept studies and the director), and the note of 2027-01-02-c6.
- The finished records of U0217 and U0744. The entries of U0296, U0335, U0443 and U0571, which overlap or lie near.
- The Apocrypha and Pseudepigrapha branch, read only by `git fetch origin apocrypha-pseudepigrapha` and `git show FETCH_HEAD:site/data/text/<book>.js`. The Jub.js, 2Esd.js and 1En.js outputs were saved for reading in /home/user/scratch/study-04/u700/. Nothing was written to that branch.

## How passages were found

By reading, and with locating scripts in /home/user/scratch/study-04/. The scripts locate and print only; they judge nothing.
- u700/hsn.py, WLC (macula-hebrew) by Strong number. It looked for a word of completing or filling (8003, 7999, 8552, 3615, 8537) in one verse with a word for sin (5771, 2403, 6588, 6586, 7451, 2555, 7562, 8441, 4603, 4604, 7561). It gave 45 verses, all read. Most concern repaying evil or finishing in other senses. The ones that bear on the concept are Gen 15:16, Lam 4:22, Dan 8:23 and Dan 9:24.
- u744/heco.py, WLC lemmas of מלא and the same nouns. It gave 18 verses, all read: Gen 6:11, 13; Ps 74:20; Eccl 8:11; Isa 14:21; 40:2; Jer 16:18; 25:12, 34; 33:5; Ezek 7:19, 23; 8:17; 9:9; 28:16; Joel 4:13; Mic 6:12; Zeph 1:9.
- u744/grco.py, SBLGNT (macula-greek). It looked for a word of filling, measuring, storing, joining or ripening in one verse with a word for sin, wrath, fathers or harvest. It gave 7 verses, all read: Matt 23:32; John 5:36; Rom 1:29; 2:5; 1 Thess 2:16; Rev 14:15, 18. Rev 18:5 («ἐκολλήθησαν») and Rev 6:11 were found by reading.
- u700/lxco.py, CCAT Rahlfs lemmas. It looked for a word of filling or completing in one verse with a word for sin. It gave 33 verses, all read, among them Gen 15:16, Isa 1:4, Ezek 7:19, 23, Zech 5:6, 8, Dan OG 4:27, 4:34, Dan 8:23 (OG and Th), Dan 9:24 (OG and Th), 2 Macc 6:14 and Ps 7:10. A first version read the preverb column as the lemma. It was corrected to read the lemma column and to join the preverb, and then run again. The list above is from the corrected run.
- u744/pv.py prints verses of plain.md; u744/lxx.py prints CCAT Rahlfs; pid.py gives the matrix passage id of a verse.
- The rest were found by reading the context of each hit and the passages the book records name: Gen 18:20-21; Lev 18:24-28; Deut 9:4-5; 32:32-35; Josh 24:8; 1 Kgs 21:26; 2 Kgs 21:9-15; 24:3-4; Amos 1-2; Hos 13:12; Ezek 4:4-6; 21:30, 34; 22:4; 35:5; Ezra 9:6-14; 2 Chr 28:9-13; 36:16; Jer 44:22; 51:9, 13; Isa 30:1; 65:6-7; Exod 12:40-41; 32:34; Luke 11:47-51; Rev 6:9-11; 14:14-20; 18:4-8.

## The tests and how they were applied

- **A.** The judged are a people, city, nation or generation.
- **B.** The wording states a fullness, measure or limit of their sin, or an image of fullness that the text joins to their evil.
- **C.** The text joins that fullness to the time of judgement.

All three are required. How they were applied:
- B was not taken as met where what is full is the land or the city (Gen 6:13; Ezek 7:23), where sin is only stored or added (Hos 13:12; 2 Chr 28:13), or where the limit is stated from God's bearing (2 Chr 36:16; Jer 44:22). These are recorded and handed on in H1.
- B was not taken as met where the fullness rests on an open reading (Gen 18:21; Dan 9:24; Ezek 21:30). These are recorded as divergent readings.
- A graded number of transgressions (Amos 1-2) was taken as meeting B, on the book analyst's reading. The other readings are recorded and handed on (D1; H2).

| P | Passage | Matrix | A | B | C |
|---|---|---|---|---|---|
| P01 | Gen 15:13-16 | Gen.15.12a | the Amorite | «לֹא־שָׁלֵם ... עַד־הֵנָּה» | «כִּי», the wait |
| P02 | Amos 1:3-2:8 | Amos.1.3a, 1.6a, 1.9a, 1.11a, 1.13a, 2.1a, 2.4a, 2.6a | eight peoples | the graded saying (D1) | «לֹא אֲשִׁיבֶנּוּ», the fire |
| P03 | Joel 4:12-14 | Joel.4.13b | the nations | full winepress, «כִּי רַבָּה רָעָתָם» | the command to reap |
| P04 | Dan 8:23 | Dan.8.23a | the transgressors (D4) | «כְּהָתֵם» | the time of the king |
| P05 | Ezra 9:6-7 | Ezra.9.6a | the people | «עַד לַשָּׁמָיִם», from the fathers | «וּבַעֲוֺנֹתֵינוּ נִתַּנּוּ» |
| P06 | 1 Thess 2:14-16 | 1Thess.2.13b (held) | those of 2:15 | «ἀναπληρῶσαι» | «ἔφθασεν ... ἡ ὀργὴ» |
| P07 | Matt 23:29-36 | Matt.23.29a, 23.34a | the sons of the fathers, this generation | «πληρώσατε τὸ μέτρον» | «ὅπως ἔλθῃ», «ἥξει» |
| P08 | Rev 14:17-20 | Rev.14.17a | the vine of the earth | only through Joel 4:13 | «ὅτι ἤκμασαν» |
| P09 | Rev 18:4-8 | Rev.18.4a | Babylon | «ἄχρι τοῦ οὐρανοῦ» | «ὅτι», the plagues |

9 passages, 7 books, 17 matrix passages: 16 not held by the merged record (Gen.15.12a; the eight of Amos; Joel.4.13b; Dan.8.23a; Ezra.9.6a; Matt.23.29a, Matt.23.34a; Rev.14.17a, Rev.18.4a), on each of which a concept link is queued, and 1 held (1Thess.2.13b).

## Facts

No signature was added. Genesis, Amos, Joel, Daniel, Ezra, Matthew and Revelation have ten signatures each. 1 Thessalonians has five, but this analyst signed it as s-U0106 (with the other earlier study names s-U0921, s-U0471, s-U0484, s-U0512, s-U0533, s-U0801 and s-U0744). It is not signed again, because a second signature by the same analyst would not be a further verification. The other books named in the timeline (Exodus, Leviticus, Deuteronomy, Joshua, 1-2 Kings, Jeremiah, Ezekiel, Lamentations, Luke) were used only for their place before or after, and each has ten signatures.

## Sources

Nothing was downloaded. No site was requested. Used from the library:
- Targum Onkelos Gen 15 (Sefaria JSON, line 303 of INDEX.md). The verse prints «כְּעָן» in bold; the tags are left out of the quotation.
- Charles, The Greek Versions of the Testaments of the Twelve Patriarchs (T. Levi 6:11, as the book record cites it).
- CCAT Rahlfs (2 Macc 6:12-16; Wis 19:3-5; the Greek of every passage).
- The SBLGNT apparatus for 1 Thessalonians, Matthew and Revelation.
Nothing from the library was committed.

## Stages

1. Reading, location and tests (above).
2. Facts: none to sign (above).
3. Record written. Every «» quote was checked with qchk.py (WLC and SBLGNT of plain.md) and bchk.py (the letters of CCAT Rahlfs and SBLGNT).
   - The quotes qchk does not find are Rahlfs, which bchk finds; the Onkelos quote, checked against the Sefaria file; and the T. Levi clause, quoted as the book record gives it.
   - The 2 Macc 6:14-15 quote crosses two verses. It was checked verse by verse.
   - Corrections made in the check:
     - Dan 8:12-13, «בְּפָשַׁע» and «וְהַפֶּשַׁע שֹׁמֵם» (first typed «בַּפָּשַׁע», «הַפֶּשַׁע שֹׁמֵם»);
     - Exod 32:34, «עֲלֵיהֶם» (first typed «עֲלֵהֶם»);
     - Rahlfs Jer 28:13, «σπλάγχα», as the CCAT text prints it;
     - a stray word removed from the Jer 51:13 line.
   - heb_fix.py put the Hebrew into the edition's code-point order.
4. handed-on.jsonl written by u700/ho700.py (8 matters) and checked in the same way. A Hebrew resh typed inside «ἄχρι» was corrected, and Qere forms are given unquoted, marked as Qere.
5. Queue lines built by u700/q700.py into u700/q700-preview.jsonl and checked with heb_fix, qchk and bchk. They were appended by u700/qapp700.py, run once, after `git pull --rebase`. Every passage id was checked with pid.py against the matrix headings. The diff showed 31 insertions and no deletions, and every queue file still parses as JSON lines.

## Queue (31 lines, 12 books, phase "concept study U0700")

- 16 concept links:
  - Gen.15.12a;
  - Amos.1.3a, 1.6a, 1.9a, 1.11a, 1.13a, 2.1a, 2.4a, 2.6a;
  - Joel.4.13b;
  - Dan.8.23a;
  - Ezra.9.6a;
  - Matt.23.29a, 23.34a;
  - Rev.14.17a, 18.4a.
- 15 readings and observations:
  - Gen.15.12a (outside readings and timeline);
  - Gen.6.13a (D2);
  - Gen.18.20a (D7);
  - Amos.1.3a (D1);
  - Dan.8.23a (D4);
  - Dan.9.24a (D8);
  - Ezek.21.29a (D5);
  - Ezek.22.1a (observation);
  - Lam.4.21a (D10);
  - Jer.51.11a (D11);
  - 2Kgs.21.10a (observation);
  - Matt.23.29a (observations, D3);
  - Rev.6.9a (D9);
  - Rev.14.14a (D6);
  - 1Thess.2.13b (for the merged record).
- No new intertextual link is proposed.

## Results

- 9 passages in 7 books (record section 2). The groups read and not counted are listed there.
- Divergent readings D1-D11, all left open.
- Eight matters handed on (H1-H8, handed-on.jsonl). H7 is an addendum to U0744 H7.
- 31 changes queued in 12 books.
- No refusal by a tool or permission check. Memory: none was used.
- Waiting concept that bears most closely: U0443 (Sodom set forth as the measure and example of sin and of overthrow), rank 1 of the second group, waiting. This study read Gen 18:20-21 (D7) and the Amorites as a standard (1 Kgs 21:26; 2 Kgs 21:11) as the same kind of measure that U0443 names.

## Resumption

All deliverables are written. If work resumes, read record.md section 13 and this file. The scripts are in /home/user/scratch/study-04/u700/. Do not run qapp700.py again: the queue lines are already appended.

## Prayer at the close

I prayed at the close, in the name of Jesus, giving thanks that the Judge of all the earth does right, asking forgiveness for what is wrong in this work and that it be corrected through those who review it, and that his people be kept from the wrath to come.

## Dated correction (2027-01-02, by the same analyst, writing as s-U0634)

The list of "earlier names" in these notes is wrong, and it is kept as it was written. `facts/analysts-of-the-concept-studies.md` shows that this analyst (A18) has the identifiers s-U0744, s-U0700, s-U0443 and s-U0634 only. s-U0106, s-U0801, s-U0533 and s-U0512 belong to A06, and s-U0921, s-U0471 and s-U0484 belong to A20. Facts with fewer than ten distinct analysts that this study used were verified and signed as s-U0634 (commit 11883f65); the record's dated correction names them.
