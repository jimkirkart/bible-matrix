# Notes of s-U0355: concept study of U0355

Analyst s-U0355 (A14 in facts/analysts-of-the-concept-studies.md, where my earlier identifiers are listed). Clone study-10, branch pass3. Date 2027-01-02.

## Why U0355 after U0058

I took up U0355 after U0058 because I advised it when I finished U0058. Three of the hand-ons of U0058 turn on where the line between the two concepts falls: U0058.H1, the broader concept left open by d10 question 1; U0058.H2, the reach of U0058; and U0058.H3, the overlap at Isa 63:17, Mark 10:5 and Mark 16:14 and at the πωρόω passages. The coordinator assigned U0355 to me on that advice.

## Prayer

- At the start I prayed for a true reading of the passages, and for humility where they speak of eyes that do not see.

## Read for this study

- The assignment (tools/studies/U0355.md), in full, with its points from the reviews. New since U0058:
  - signatures count once for each analyst (facts/analysts-of-the-concept-studies.md, commit 081d5108);
  - each psalm is placed by its heading or its content;
  - where the reference of facts lets two books overlap, a link between them gets a direction only on a basis the texts give;
  - no new link is queued that rests on a reading the record leaves open;
  - removed links are looked up in every form links.jsonl uses;
  - the Greek New Testament is quoted with the SBLGNT's variation marks.
- The brief, the Pass 3 instructions, the specification of meaning and order-of-writing.md. I read them in full earlier today (for U0350). git log shows no change to the instructions since 3e7ee0ec (01:58 UTC). I read the new file analysts-of-the-concept-studies.md in full.
- The entry (concept-list.md 65.2), in full, with its seven open disagreements (copied into the scratch folder as entry.md).
- The merged records, in full: Isa.P3.CON09, John.P3.concept.23, Mark.P3.concept.hardening and Acts.P3.concept.22. I also read the records beside them: Isa.P3.CON06, CON24 and CON25; John.P3.concept.07; Mark.P3.concept.heart; Acts.P3.concept.12.
- The order of studies. U0355 is assigned to me. U0371, U0576, U0777, U0105 and U0409 are waiting.

## Stage 1: facts

- The books used, with dates from facts/order-of-writing.json, are:
  - Old Testament: Deuteronomy 1406 BC; Isaiah 740-681 BC; Jeremiah from 605 BC, open; Ezekiel 593-571 BC; Zechariah 520-518 BC; Psalms (the collection from 1446 BC, open; Ps 119 has no heading).
  - New Testament: Luke AD 30-64; 1 John AD 30-117; Hebrews AD 49-68; 2 Peter AD 50-68; 2 Corinthians AD 55-57; Romans AD 55-58; Ephesians AD 57-62; Matthew AD 60-68; John AD 60-117; Mark from AD 60, open; Acts AD 62-64; Revelation AD 81-96.
- Counting one signature for each analyst, by facts/analysts-of-the-concept-studies.md, and including the canon fact:
  - 10 or more: Deuteronomy, Isaiah, Jeremiah, Ezekiel, Psalms, Luke, Acts, Ephesians and the canon fact.
  - Fewer than 10: Zechariah 9, Matthew 8, Mark 9, John 8, Romans 9, 2 Corinthians 8, Hebrews 8, 2 Peter 9, 1 John 6, Revelation 8.
- I signed Zechariah earlier as s-U0424 and 2 Peter as s-U0117. I do not sign them again.
- I verified the other eight independently against the sources the reference names. I read:
  - Irenaeus, Against Heresies 3.1.1, 3.3.4 and 5.30.3 (newadvent 0103301, 0103303, 0103530 in the library);
  - Eusebius, Ecclesiastical History 3.39 and 6.14 (250103, 250106);
  - Jerome, De viris illustribus 5 (2708): Paul beheaded "in the fourteenth year of Nero";
  - the Gallio inscription page (library);
  - the SBLGNT of Rom 15:25-26; 16:22; Acts 16:1-3; 20:1-3; 28:16; 2 Cor 2:12-13; 7:5-6; Heb 2:3; 13:23; Rev 1:9, 11; 1 John 1:1; John 21:24.
  Each fact's basis agrees with what these sources say. Its years are the record's own reckoning, as it states.
- I signed Matthew, Mark, John, Romans, 2 Corinthians, Hebrews, 1 John and Revelation as s-U0355, at 2027-01-02 08:14 UTC, in commit ff3ef124, which was pulled first and pushed at once.
- My script wrote the file without a final newline, though the file had one before. Nothing else in the file changed.

## Stage 2: passages

- Words were located with scripts, which judged nothing. locate.py and near.py found, in the Hebrew of plain.md and in the SBLGNT:
  - Hebrew: עור, חרש, פקח, שׁמן לב, טפשׁ, תרדמה; the ear with כבד, ערל, אטם; the eyes with שׁעע, עצם, חשׁך, טח; "eyes ... and do not see", "ears ... and do not hear"; לב לדעת.
  - Greek: τυφλ-, πωρ-, παχυν-, κάλυμμα, νωθρ-, σκοτ- with heart or eyes, βλέποντες, τοῦ μὴ βλέπειν, and the ears with βαρέως, ἀπερίτμητοι, συνέσχον.
  The Greek Old Testament was read with lxx.py (CCAT Rahlfs) and in Swete pass2 (Isa 6:9-10).
- Every hit was read in context and judged by the record's tests T1 and T2 alone. The record says which passages were read and not counted (section 12) and why.
- 54 passages in 18 books are counted. 22 are held by the merged records:
  - Isa.P3.CON09: 9;
  - John.P3.concept.23: 2;
  - Mark.P3.concept.hardening: 6;
  - Acts.P3.concept.22: 5. This record gives verses only; they were mapped to passages with pid.py.
- John.9.24a is held by the John record but excluded by d12, question 23, so it is not counted. Its removal is queued (Q-C1).
- The tests were applied to every counted passage. Five counted passages do not meet T1 as stated: Isa 63:17; Mark 3:5; 10:5; Acts 19:9; 28:24. The record says so of each (section 1 and section 2), and the boundary is handed on (H3).
- Each link was looked up in prep/matrix.md, in pass3/links.jsonl in each form those records use, and in queue.jsonl (mlinks.py output in the scratch folder, mlinks.out).
- Psalm 119 is placed by its heading and content. It has no heading and its content names no event, so it is not placed in the order, and no link is drawn to or from it.
- Overlapping books get no direction without a textual basis: Jer 5:21 / Ezek 12:2 is an observation (O2).
- Ketiv and Qere were checked in the OSHB xml for every Hebrew verse of a counted passage (kq.py). Only Isa 29:11, 42:20 and 56:10 have them, and none stands in a quoted span.
- canon.py found all 54 spans in the editions, with their SBLGNT marks.
- checkq.py over the record finds every quoted string except seven, each explained:
  - Qere «צֹפָיו» (twice), taken from OSHB without accents;
  - the RP apparatus readings «Ἔτι πεπωρωμένην» (three times) and «+ αὐτοῖς»;
  - two spans that cross a verse boundary, Zech 7:11-12 and Mark 8:17-18, which checkq reads verse by verse and canon.py found whole.
  Over the hand-on texts it finds no miss.

## Stage 3: writings of the period

- From the apocrypha-pseudepigrapha branch (git fetch, then git show FETCH_HEAD, into the scratch folder), I read Wisdom, Sirach, 1 Enoch, 2 Esdras, Baruch, Tobit, 2 and 4 Maccabees and the Letter of Jeremiah, with Judith, 1 Esdras, Greek Esther and 1 and 3 Maccabees from the U0058 copies. Nothing was written to that branch.
- 1 Enoch is in English only (R. H. Charles), so no original wording of it is quoted.
- The library holds no edition of 1QIsa-a or of the Targum of Isaiah. Both are marked "citation needed" in the record, with no claim made.
- Nothing was downloaded.

## Stage 4: record, hand-ons, queue

- record.md has sections 1-13. handed-on.jsonl has H1-H6:
  - H1: the broader concept, d10 Q1, with U0058.H1;
  - H2: the reach of the concept;
  - H3: the boundary with U0058;
  - H4: the overlap with U0576;
  - H5: the relation to U0777;
  - H6: the subject of τετύφλωκεν.
  Where my reading favours one answer, the hand-on says so, and the record does not close the matter.
- 35 queue lines in 17 books:
  - 32 concept links;
  - Q-L1 (Isa.35.3a → Isa.29.17a, repetition, probable);
  - Q-L2 (Zech.7.8b → Isa.6.8a, allusion, possible);
  - Q-C1 (remove John.9.24a from U0355, by d12 question 23).
  The changes only add lines: 35 lines added and 0 deleted before commit.
- The by-products are in /home/user/scratch/study-10/u0355/: near.py, kq.py, checkq.py, gen_s2.py, write.py, the passage tables, mlinks.out, the apocrypha copies and the section drafts.
- No tool or permission check refused an action.
- Council review files that came in with the pulls were left in place.

## Next

- The waiting concepts closest to this one are U0576 (Hidden from them, and given to understand) and U0777 (Israel: God's word has not failed). U0576 is waiting and bears on H4 and on the overlap d10 placed at the saying on the parables. U0777 is waiting and bears on H5. I advise U0576 next, since my reading of Luke 10:23-24 and Luke 24:16-31 bears directly on where its line falls.

## Close

- At the close I prayed in thanks for the study, and asked that the council's judgement of the open matters be true to the text.
