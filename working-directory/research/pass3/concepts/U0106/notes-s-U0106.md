# Notes of s-U0106: concept study of U0106

Concept: U0106, "YHWH sees, searches, tests and weighs the heart". Clone: /home/user/analysts/study-04, branch pass3. Begun 2027-01-02. Assignment: /home/user/tools/studies/U0106.md.

## Prayer at the start

I prayed, in the name of Jesus and with thanksgiving, that God's name be hallowed in this study of his searching of the heart, that he search my own heart and forgive its faults, that he give wisdom to read what he has said of himself, and that the Holy Spirit guide the work so that it brings no error into his word and alters nothing in it.

## What was read first

- working-directory/instructions/pass3/BRIEF-concept-study.md, in full.
- working-directory/instructions/pass3/pass-3-instructions.md, in full, with phase 4, "The order of the concept studies" and "Review of the concept studies".
- working-directory/instructions/pass3/specification-of-meaning.md, in full.
- working-directory/facts/order-of-writing.md (the rule, the order, the notes on unclear testimony) and order-of-writing.json (the signatures of each book entry).
- The entry of U0106 in working-directory/research/pass3/council/concept-list.md (section 18), with 18.1 (U0251) and 18.2 (U0721), and the same entry in list/w02-entries.md (identical in its fields); the entries of U0721 (279), U0284 (107) and U0155 (65) for the relations named in the entry's open disagreements.
- The three merged records: Ps.P3.CON26, 1Sam.concept.6, Prov.P3.concept.9; the records named for passages of the entry: Zech.P3.concept.15 (Zech 4:10), Gen.P3.C.013 (Gen 22:1, 12), Exod.P3.CON12 (Exod 15:25; 16:4; 20:20), Deut.concept.20 (Deut 8:2, 16; 13:4), Job.P3.concept.15 (Job 23:10); and Eccl.P3.concept.12 (U0251, beneath U0106).
- The order of studies as it stands on 2027-01-02: U0106 at number 20 in the first group, assigned to study-04. U0721 (Testing and approval) is waiting in the second group (rank 2); U0158 (the wilderness: testing) and U0089 (God's discipline) are waiting in the second group (rank 1).
- The first-group selection (order/first-group-d*.md): U0106 selected on 1 Sam 16:7 and Exod 16:4.

## Method of location

The scripts of earlier studies in /home/user/scratch/study-04/ are reused: loc.py (prints verses of plain.md whose unpointed text matches a pattern), pr.py (prints a range of verses, with the gloss line if -g), ml.py (prints the matrix link lines of the passage covering a verse), lxx.py (prints a verse of the CCAT Rahlfs text). They locate words already known to express the concept; only reading decides whether a passage shows it.

Scripts added in this study (same folder): prm.py (runs pr.py over several ranges), pid.py (prints the matrix passage id covering a verse), ho106.py (writes handed-on.jsonl; run once), q106.py (appends the 50 queue lines; run once on 2027-01-02, must not be run again).

## Stages of the reading

1. Location by the words of the entry and their kin: בחן, חקר, נסה, צרף, תכן, שקל, ראה/ידע with לב/לבב/כליות, עיני יהוה, the denials (לא יראה, מי ראנו, אין רואה), נסתר/נכחד מן; in Greek δοκιμάζω, ἐραυνάω, καρδιογνώστης, γινώσκω/οἶδα with καρδία, διαλογισμός, ἐνθύμησις, κρυπτός. Every book of the canon was searched with loc.py; every hit was read in context with pr.py.
2. Reading of each candidate in context, by the order of writing; passages that name the object without YHWH's act, or his compassionate seeing of affliction, or men testing God, were set aside (record section 11).
3. Matrix links of each passage read with ml.py; ids taken with pid.py.
4. Greek Old Testament (CCAT Rahlfs, in the library) read at each passage where a New Testament text takes one up or where a matrix note says "unverified"; Sirach, Wisdom and the Psalms of Solomon read for usage only (record section 12).
5. Testing against the merged records and the entry (record section 9); divergent readings set out (section 10, D1-D17).
6. Facts: bases of the facts used read and verified; signed where below ten signatures.

## Result

- Passages: 128 numbered entries (100 Old Testament, 28 New), in 38 books (record section 3).
- Divergent readings left open: 17 (D1-D17).
- Matters handed to the standing council: 10 (H-U0106-01 to -10), in handed-on.jsonl.
- Queue lines: 50, in 25 books, appended only (git diff showed 50 insertions, 0 deletions).
- Facts signed (2027-01-02 04:14 UTC): Josh, Judg, Neh, Prov, Eccl, Lam, Amos, Zeph, 1Cor, 2Cor, 1Thess. 2Sam, Dan and Acts had reached ten before signing. Books dated by tradition not signed.
- Source library: nothing fetched; no file added to the index. Citation needed: an edition of 1QIsaa (Isa 48:10, D6); a text-critical commentary on 1 Samuel (1 Sam 2:3 Greek, D1). Eccl 3:18 Greek not read (D14).
- Commits: 839cf2ea (record, handed-on, queue), 87e747d7 (facts), and the closing commit of these notes.

## Next concept that could be assigned to this analyst

U0801 ("Thy Father which seeth in secret shall reward thee", Matt 6), waiting in the first group: the same act of seeing what is hidden joined to repayment (Prov 24:12; Jer 17:10), and not named in U0106's entry (H-U0106-02). Also close: U0348 (the denial in the heart, H-U0106-03) and U0721 (testing and approval, H-U0106-05).

## Prayer at the close

I prayed with thanksgiving to God, who searches and knows the heart, that he forgive whatever in this work was mistaken or done in my own strength, that the record serve only to show what he has said, and that his name be glorified through Jesus Christ.
