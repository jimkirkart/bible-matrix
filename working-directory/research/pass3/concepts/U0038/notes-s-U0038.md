# Notes of s-U0038: concept study of U0038, The glory of YHWH: seen, filling his dwelling, departing and returning

Analyst: s-U0038 (concept analyst, Pass 3, phase 4; analyst A08 in `facts/analysts-of-the-concept-studies.md`, where my earlier identifiers are s-U0157, s-U0156, s-U0627, s-U0628, s-U0639, s-U0541, s-U0476, s-U0458, s-U0040, s-U0273 and s-U0430). Clone: /home/user/analysts/study-09, branch pass3. Begun and finished 2027-01-02. Status: finished.

## Why this concept was taken up

I took up U0038 directly after finishing U0430 (living waters going out from YHWH's house and from Jerusalem). In U0430 the waters of Ezek 47:1-12 go out from the house only after the glory of the God of Israel has come back into it from the east and filled it (Ezek 43:1-7; 44:4), which is the return this concept names; and U0038 stands beside U0430 beneath U0039 (concept list 20, Contains). U0038 stood waiting at rank 1 (order of studies, second group, item 6). I recommended it in my report on U0430, and the agent that assigns the work assigned it to me (study-09, s-U0038). It is a study of its own, from its own entry (concept list 9.2, in `list/w01-entries.md`), its merged records and its open disagreements; every passage is read again for this concept, and nothing from the U0430 or U0040 records is carried over unread.

## Prayer at the start

I prayed that God's name be hallowed in this study of his glory, that his kingdom come and his will be done in the work, that he give me wisdom in faith, guide the reading by his Spirit so that it brings no error into his word and alters nothing in it, forgive my errors and deliver me from evil, asking in the name of Jesus, with thanksgiving.

## Read for this study (the reading stage)

- The assignment `/home/user/tools/studies/U0038.md` in full, with the points of the first and second reviews.
- The rules at the head of the council's decisions: review 1, d01 rules 1-6, d04 R1-R8, d07 R1-R5, d10 rules 1-11; review 2, d02 rules 1-9, d05 rules 1-7, d08 rules 1-7, d11 S1-S9. Read earlier today; since my U0430 study the commits to the branch are other analysts' studies (U0488) and signatures of facts (Obadiah, 1 John), and no commit touches `council/register/`, `instructions/pass3/` or `facts/order-of-writing.md`.
- The brief, the Pass 3 instructions and the specification of meaning: read in full earlier today; unchanged since.
- The reference of facts, `order-of-writing.md` and `.json`, and `facts/analysts-of-the-concept-studies.md`.
- The entry: concept list 9.2 (U0038) in full; where other entries name it: U0036 (Contains, recorded g01-037), U0039 (Contains, recorded G05-072), U0040 (Contains, recorded G05-070).
- The decision D01-58 (one idea, not divided; the study is to test Exod 14:4, 17-18), with the council notes that name U0038 (d01 select, e01, the second-group order and its review).
- The merged records: Exod.P3.CON14 (g01-039) and Ezek.concept.1 (G05-071), with the Ezekiel handed-on matter Ezek.ho.17 (Ezek 44:4 and 1 Kgs 8:11).
- The records of the studies that name U0038: U0036, U0039, U0040, U0196 (H3, the niphal of כבד), U0845, U0163 (H05, the seeing of God), U0430.

## Stages and commits

1. Reading: commit 525786e0 ("s-U0038: reading stage; notes begun"); the first push was rejected by a concurrent update of the branch ("cannot lock ref"); I pulled with rebase and pushed again, without force.
2. Locating and judging, and the record: commit ab74e6c6. Scripts in /home/user/scratch/study-09 (u040_loc.py, outputs u038_ot1.txt (235 verses), u038_ot2.txt (345 verses, every form of כבד) and u038_nt1.txt (218 verses with δοξ-); lxx.py for Rahlfs; u273_apoc.py on the saved branch copies for Sirach, 2 Maccabees, Baruch, 1 Enoch and Jubilees; links.py for the matrix, links.jsonl and the queues; u038_mention.py, which lists located verses whose reference the record does not write, so that none is passed over unread). Every located verse speaking of the glory or honour of God was read in its context. u273_exact.py checks every «» span exactly; the spans not found in the corpus are the Qere of Hag 1:8 and the Greek of Rahlfs and of the Apocrypha.
3. Queue and handed-on: commit b28951da ("s-U0038: queue (28 concept links in 10 books), handed-on H1-H9"). The pull conflicted in six queue files (2 Chronicles, Acts, Isaiah, Luke, Psalms, Revelation) with lines another study (s-U0559) had appended; I kept every line from both sides, and the commit adds 37 lines and deletes none. Every line of the ten queue files and of handed-on.jsonl parses as JSON.
4. Notes closed, with one correction to the record (section 11: "10 books", where I had first written 11): this commit.

## Judgements to resume from

- One test, T1: the glory of YHWH named in the passage's own words, with an act the Description names (appears, is seen, shown or revealed, rises upon a place, dwells on the mountain or in his dwelling, fills his dwelling, goes up from, goes out from or comes back to the house). The test does not widen the Description (d08 rule 6 (d)).
- D01-58's test: Exod 14:4, 17-18 fail in their own words (YHWH gets himself honour on Pharaoh; nothing seen or filling). They stay held and marked, for jim, with the niphal passages held at the boundary and joined to U0196.H3 (H2).
- Exod 34:29-35 fails in the Hebrew (the face shone); the Greek and 2 Cor 3:7 read glory (H3). Ezek 1:1-21 and 43:6-9, named in the Includes, fail block by block (H4).
- Lev 9:6, 23 are linked: the record holding them is merged in U0039 (d02 rule 7). 2 Chr 5:14; 7:1-3 are linked beside U0039's lines (d08 rule 7); 1 Kgs 8:11 stays excluded as the list states, and its consistency with 2 Chronicles goes to jim (H8). No direction is given between Ezek 44:4 and 1 Kgs 8:11.
- Held alike (d04 R4): the glory of Christ and the glory at the Son's coming, including John 11:40, 2 Cor 4:6 and Titus 2:13, whose words name the glory of God (H7).

## Counts

- Part A: 45 passages on 45 ids: 13 held by the merged records (3 of them failing in their own words), 4 of the Includes failing in their own words and not held, 28 with a concept link queued.
- Part B: none. Part C: 52 held at the boundary (C1 8, C2 6, C3 6, C4 10, C5 21, C6 1).
- Queue: 28 lines in 10 books. Handed on: 9 (H1-H9), five of them for jim (H2, H3, H4, H8, H9).

## Facts

Every position used (Exodus, Psalms, Leviticus, Numbers, Deuteronomy, Isaiah, Ezekiel, 1 Kings, 2 Chronicles, Luke, Acts, Revelation) has ten or more signatures; none was signed here. Habakkuk, Titus and 2 Thessalonians, with fewer, stand only among the held passages and no position of theirs is used.

## Refusals

No tool or permission check refused an action. One push was rejected by the remote because the branch moved during the push; I pulled with rebase and pushed again, without force. One pull conflicted in queue files that several agents append to; every line from both sides was kept.

## What may be taken up next

U0485 (The Lord's coming to his temple; rank 1, waiting). Its Description is YHWH himself coming to his temple (Mal 3:1-2), which stands beside the glory's return by the east to fill the house (Ezek 43:1-5; 44:4), and it bears on Hag 2:7-9, the filling of the latter house with glory, which this study holds as an open reading (H6).

## Prayer at the close

I thanked God for his word and for the work of this day, and prayed that his name be hallowed in it, that what is written here bring no error into the reading of his word, that he forgive what I have done amiss in it, and that his kingdom come and his will be done, in the name of Jesus.
