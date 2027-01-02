# Notes of s-U0217: concept study of U0217, "The judgement of God, and of Christ, according to works"

Clone /home/user/analysts/study-01, branch pass3. Assignment: /home/user/tools/studies/U0217.md. Editions: WLC (OSHB) and SBLGNT from each book's pass3/prep/plain.md; Greek Old Testament from the CCAT morphological text of Rahlfs (project library).

## Why this concept was taken up

- U0217 was taken up next after U0166 (Vengeance belongs to YHWH: his judging and repaying), which the same analyst finished as s-U0166 on 2027-01-02. The reading of U0166 bore directly on it: the entry of U0217 places U0166 beneath it under Contains [agreed], and the U0166 study found that the two overlap without containment (U0166 handed-on H1: many passages of U0166 speak of vengeance on adversaries without "according to works", while the overlap is real at Ps 28:4; Prov 24:12; Jer 50:29; Lam 3:64; 2 Tim 4:14; Rev 18:6). The coordinator assigned U0217 on that ground; it stood at item 79 of the order of studies.

## Prayer at the start

- 2027-01-02, about 02:45 UTC: prayed, with thanks, that God's name be hallowed in this study of his judging, for wisdom without doubting, for the guidance of the Spirit so that nothing be added to or taken from his word, for forgiveness, and for deliverance from error, in the name of Jesus.

## Stage 1: what was read first

- The brief (BRIEF-concept-study.md), the Pass 3 instructions in full, the specification of meaning, the order of writing (order-of-writing.json, sequence and rule) and the source hierarchy as the assignment gives it.
- The entry of U0217 in the concept list (section 224.1.1, with its placement note at 330.1): name, description, original terms, Includes and excludes, Belongs to, Contains, Books, Merged records and the twenty items of Open disagreements.
- The twenty merged records: Eccl.P3.concept.7; Jas.P3.concept.19; 1Pet.P3.concept.25; 1John.P3.concept.24; Jude.P3.concept.18; Heb.P3.C.028; 1Thess.P3.concept.03; 2Thess.P3.concept.01; 2Pet.P3.concept.21; 1Cor.P3.CON29; 2Cor.CO23; Rom.P3.concept.03; Eph.P3.C009; Col.concept.29; Matt.P3.concept.20; John.P3.concept.10; Mark.P3.concept.judgment; Acts.P3.concept.25; 2Tim.P3.CN08; Rev.P3.CON06.
- For the relations: the entries of U0166 (with the record and handed-on matters of the study of U0166), U0011, U0318, U0535, U0701, U0590, U0828, U0509, U0522, U0087 and U0089 in the concept list, so far as they bear on this one.
- The handed-on files of the merged records' books where the entry names them (H-1Pet-11, H-Jude-01, H-Jude-03, the 2 Peter matter on 3:10).

## How the passages were found

- Scripts in /home/user/scratch/study-01/ only located words and printed text: the roots שׁפט, דין, שׁלם (piel), the expressions of the way and of the fruit of deeds, בחן with לב and כליות, נשׂא פנים, and in Greek κριν-, κρισ-, κριτ-, ἀποδίδωμι with κατά, προσωπολημψ-, βῆμα, ὀργή, ἐκδικ-; in the Greek Old Testament (CCAT Rahlfs) the verses with ἀποδίδωμι κατὰ τὰ ἔργα, κριτής and ἡμέρα ὀργῆς. Each located verse was read in its context in plain.md and judged by reading; no passage was counted by a script.
- Other passages were found by reading the passages the entry, the twenty merged records and the matrix name, and the contexts of each passage found.
- The passage data is in /home/user/scratch/study-01/u217/p1.txt-p12.txt (one line per passage: key|book|ref|anchor|span|basis|how|take-up). build.py checks each span exactly against plain.md (letter clusters after NFC, ignoring the SBLGNT marks U+2E00-2E03 and U+05C4) and adds the passage identifier from the ▶ markers; order.py sorts by the order of writing and numbers P001-P207; held2.py marks the passages already held by a merged record (by verse overlap with the record's passages and wording); render.py writes section 2 of the record; mkq.py writes the queue lines; mkh.py writes handed-on.jsonl. To resume: edit the p-files, run build.py, order.py, held2.py and render.py, and reassemble record.md from head.md, the section 2 heading, sec2.md and tail.md.

## Stages after the first

- Stage 2, the passages: read in the order of writing; 207 passages recorded (P001-P207), with boundary passages in section 2a. 97 are in the Old Testament, 110 in the New.
- Stage 3, facts: the order of writing was signed for 28 facts (Gen, Exod, Judg, Eccl, Prov, Zeph, Dan, Ezek, Lam, 1Chr, 2Chr, Zech, Neh, Gal, 1Thess, 1Cor, 2Cor, Eph, Phil, Col, Acts, Matt, Mark, Rev, 1Pet, 2Pet, 1Tim, 2Tim), after reading the verses each cites and, for tradition, the library copies of Irenaeus (Against Heresies 3.1.1; 5.30.3) and Jerome (De viris illustribus 5) (commit 8d47953). Not signed: the eleven already signed by s-U0166, so as not to sign twice; and Job, Obad, Joel, Mal, Jas, 1John, 2John, Jude, Heb and John, whose bounds rest on tradition in sources not read or not in the library.
- Stage 4, take-ups and links: each take-up checked against links.jsonl and the queues (record sections 5-6). Links removed by book analysts were left removed where this study concurs (Rev.20.11a>L2, L3; 2Tim.4.1b>L0/L1; Rom.9.22a>L0). Rev 2:23 to Jer 17:10 was already queued by the Revelation analyst; nothing added.
- Stage 5, the record: relations (section 7), divergent readings D01-D27, observations O01-O07, the twenty open items of the entry (section 10). Committed 127c2b0.
- Stage 6, handed-on.jsonl (H1-H6) and the queue: 151 lines in 41 books (139 concept links for the passages not held by a merged record, and Q01-Q12 as listed in section 11, the other changes on 12 passages); Ecclesiastes and Obadiah had no queue.jsonl and it was created. All lines checked as valid JSON; the diff held only appended lines. Committed e4d1d3f.

## Recommended for take-up next

- U0318 (the wrath of YHWH, before which no one can stand), a concept of a later group whose dependence on U0217 the second-group draft records as strong: this study gathered the evidence on its disputed placement beneath U0217 (H3) and read the day-of-wrath passages it shares (Rom 2:5; Rev 6:16-17; 11:18; 14:10; Zeph 1:15; 2 Thess 1:8-9).
- Also bearing directly: U0509 (the justice of God questioned and answered; first group, waiting), whose answer the reading found in Ezek 18:25-29; 33:17-20; Job 21; Zeph 1:12; Mal 2:17-3:5, 18; and U0011 (later group), whose overlap with U0217 the reading found wider than the decision names (H5).

## Prayer at the close

- 2027-01-02: prayed in thanks for the word read, that what is recorded of God's judging be true to the text and no more, that the reviewer and the council be given wisdom in the matters handed on, and that those who read it fear God and trust the judge of all, in the name of Jesus.
