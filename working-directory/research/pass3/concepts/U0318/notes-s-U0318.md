# Notes of s-U0318: concept study of U0318, "The wrath of YHWH, before which no one can stand («לִפְנֵי זַעְמוֹ מִי יַעֲמוֹד»)"

Clone /home/user/analysts/study-01, branch pass3. Assignment: /home/user/tools/studies/U0318.md. Editions: WLC (OSHB) and SBLGNT from each book's pass3/prep/plain.md; Greek Old Testament from the CCAT morphological text of Rahlfs (project library).

## Why this concept was taken up

- U0318 was taken up next after U0217 (The judgement of God, and of Christ, according to works), which the same analyst finished as s-U0217 on 2027-01-02. The entry of U0318 names U0217 under Belongs to [disputed], and the standing council (d06 Q5) left that placement open for the concept studies. The U0217 study gathered the evidence on that placement (U0217.H3) and read the day-of-wrath passages the two concepts share (Rom 2:5; Rev 6:16-17; 11:18; 14:10; Zeph 1:15; 2 Thess 1:8-9). U0318 was a concept of a later group, whose dependence on U0217 the second-group draft (second-group-d05.md) records as strong; the assigning agent assigned it to this analyst on that ground.

## Prayer at the start

- 2027-01-02: prayed, with thanks, that God's name be hallowed in this study of his wrath, that his kingdom come and his will be done, for wisdom asked in faith, for the guidance of the Spirit so that nothing be added to or taken from his word, for forgiveness and for deliverance from error, in the name of Jesus.

## Stage 1: what was read first

- The brief (BRIEF-concept-study.md) in full; the Pass 3 instructions, in full, with phase 4, "The order of the concept studies", "Review of the concept studies" and "Reference of facts"; the specification of meaning; the order of writing (order-of-writing.json) and the source hierarchy given in the assignment.
- The entry U0318 (concept-list.md section 121, also at 224.1.1.3 as a place-name under U0217), with its narrower entries U0319 (121.2) and U0419 (121.3), and the named entries U0269, U0217 and U0254 so far as they bear on it.
- The merged record Nah.P3.concept.4, with the Nahum records it relates to (Nah.P3.concept.3, 5, 6, 13, 17, 20).
- The order of studies as it stands (commit 2bcd308).

## How the passages were found

- Scripts in /home/user/scratch/study-01/u318/ only located words and printed text:
  - loc.py matched the STEPBible glosses of plain.md (anger, wrath, fury, indignation, rage, provoke) and, in the New Testament, ὀργ-, θυμ-, παροξυν-, παροργ-, giving hits.tsv (594 verses);
  - loc2.py and loc3.py matched the consonants of the Hebrew nouns and verbs (אף, חרון, חמה, זעם, עברה, קצף, רגז, כעס, אנף, זעף, נטר) token by token. loc3 was corrected to keep the maqaf, after loc2's stripping dropped words joined by it (the correction added Ps 18:8 and 2 Sam 22:8).
- Other passages were added by reading: the passages the entry and Nah.P3.concept.4 name, the forms of the question "who can stand?" (1 Sam 6:20; Ps 90:11; Ps 130:3; Joel 2:11; Jer 10:10; Mal 3:2), the cup without the word (Obad 16; Ezek 23:31-34), the intercessor's standing (Jer 15:1; 18:20; Ezek 22:30), and the contexts of each passage.
- Every candidate verse was read in its context and judged by reading; the human anger and the boundary passages are in record section 2a.
- Passage data: u318/p1.txt-p11.txt, one line per passage (key|book|ref|anchor|span|basis|how|take-up).
  - build.py checks each span exactly against plain.md and adds the passage identifier from the ▶ markers. All 207 spans were found.
  - order.py sorts by the order of writing and numbers the passages P001-P207.
  - render.py prints section 2.
  - The held status is by the one merged record, Nah.P3.concept.4, which holds Nah 1:2, 6 (P090).
- Link statuses were read with lk.py (matrix plus links.jsonl), and links.jsonl was searched for ids not in the matrix. That search found Lam.2.20a>N6. lk.py had shown 2Thess.1.5b>L2 only when the passage was asked for directly; it is now cited.
- The Greek Old Testament was read with lxx.py from the library copy of CCAT Rahlfs, for every Greek form the record cites.

## Stage 2: the passages

- Read in the order of writing, Genesis to Revelation: 207 passages recorded (P001-P207), 182 in the Old Testament and 25 in the New, in 44 books.
- Moved out of the count during the reading:
  - 2 Kgs 3:27 went to the boundary, since whose wrath it is is not said (D16);
  - the anger of Jesus in Mark 3:5 is set at the boundary and handed on (H5).
- Jer 18:20 was added late, when the intercessor's standing (T03) was read through.
- Corrections during the reading:
  - The Ps 2 take first named a Ps 2 / Rev 11:18 allusion. The link (Rev.11.16a>L1) was corrected by the Revelation analyst to Ps 99:1, and the record gives it so (O04).
  - The Deut 9 take first called Heb 12:21 an observation. It is the completed link Heb.12.18b>L4.
  - The 2 Thess 1:9 take first gave Isa 2:10 as an observation. It is the completed link 2Thess.1.5b>L2.
  - The label D09 had been used twice; the Ps 110 reading is now referred to U0217's D09.

## Stage 3: the record and the matters handed on

- record.md has thirteen sections:
  - the statement (section 1);
  - the 207 passages, with section 2a at the boundary;
  - the plainest passages;
  - words and expressions in Hebrew, Aramaic, Greek Old Testament and New Testament;
  - ten timelines (T01-T10);
  - fourteen take-ups on existing links (K01-K14);
  - relations;
  - divergent readings D01-D21;
  - observations O01-O18;
  - the entry's open questions as investigated;
  - the queue (Q01-Q18);
  - the handed-on matters;
  - sources.
- handed-on.jsonl has U0318.H1-H5:
  - H1, the Books fields;
  - H2, the placement beneath U0217;
  - H3, U0344;
  - H4, the overlaps with U0268, U0297, U0162 and U0702;
  - H5, the anger of Jesus.

## Stage 4: the queue

- 237 lines in 44 books, phase "concept study U0318", written by mkq.py:
  - 206 lines link to U0318 each passage of section 2 not held by Nah.P3.concept.4;
  - 31 lines are the other changes Q01-Q17 of record section 11, on 30 passages.
- Q01 concurs with the Nahum analyst's line on Rev.6.15a and gives the evidence for and against; it does not replace that line.
- Jonah had no queue.jsonl, and it was created.
- Before appending, every existing queue.jsonl was checked to end with a newline. All lines were checked as valid JSON. The diff holds only appended lines.

## Stage 5: the reference of facts

- The record uses the order of writing for 44 books. Of those, 13 facts had fewer than 10 signatures and had not been signed by this analyst under an earlier identifier. Each was verified and then signed (commit 731d21a3, pulled before writing and pushed at once).
- Scripture-based facts, verified from plain.md:
  - Num (33:2; Deut 31:9; Mark 12:26; the years from 1 Kgs 6:1, as for Exod);
  - Josh (24:26; 15:63 with 2 Sam 5:6-7);
  - Jonah (1:1; 2 Kgs 14:23-25);
  - Mic (1:1; Jer 26:18; Mic 3:12);
  - Ezra (7:7-8, 27-28; 10:17).
- Tradition-based facts, verified from the library copies:
  - Job: Bava Batra 14b, "Moses wrote his own book ... and the book of Job";
  - Obad: Seder Olam Rabbah 20 «חזון עבדיה ... אימתי היתה מלחמה זו, בימי אמציה»;
  - Joel and Hab: Seder Olam Rabbah 20 «יואל ונחום וחבקוק נתנבאו בימי מנשה»;
  - Nah: Josephus, Antiquities 9.11.3, Whiston, Gutenberg 2848, Nahum in the reign of Jotham;
  - Mal: Targum Jonathan on Malachi 1:1 «דְיִתְקְרֵי שְׁמֵיהּ עֶזְרָא סַפְרָא»;
  - Heb: Eusebius, Church History 6.14.2-4, Clement and "the blessed presbyter";
  - John: Irenaeus, Against Heresies 3.1.1 (Ephesus) and 3.3.4 (until the times of Trajan).
- For each fact, the years given are the record's own reckoning of the reigns named. Those reckonings agree with the facts already signed for the same reigns (Hos, Isa, Amos, 1-2 Kgs).
- The other 31 facts used here, which this analyst had already signed as s-U0166 or s-U0217, were not signed again as s-U0318. One reader's verification should not be counted more than once.
- The Seder Olam text sets Nahum too in the days of Manasseh, where the Nahum fact follows Josephus (Jotham). The fact records the Seder Olam position among its other positions, so nothing was changed.

## The related concept still waiting

- U0052 (The name proclaimed: merciful and gracious, slow to anger ...; item 23 of the order of studies, first group, waiting). In the entry's own passage, Nah 1:3 "long of anger and great in power, and by no means clearing the guilty" stands between the wrath (1:2) and the question (1:6). The slowness of anger is the limit of this concept in almost every book (record section 1; Exod 34:6; Num 14:18; Joel 2:13; Jonah 4:2; Neh 9:17; Ps 86:15; 103:8; 145:8; Rom 9:22). U0319's open question also turns on U0052 (H1). This study has read the passages where the two stand together.
- The units beneath U0318, U0419, U0269 and U0319, are of later groups and have not been assigned. This record has read their passages as part of the wrath of YHWH, and the matters it found on them are in H1.

## Prayer at the close

- 2027-01-02: prayed in thanks for the word read, that what is recorded of God's wrath be true to the text and neither softened nor added to, that the reviewer and the council be given wisdom in the matters handed on, and that all who read it flee from the wrath to come to Jesus, who delivers from it, in the name of Jesus.
