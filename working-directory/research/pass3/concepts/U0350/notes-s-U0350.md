# Notes of s-U0350: concept study of U0350, "Plotting against YHWH"

Analyst: s-U0350 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-10, branch pass3. Begun 2027-01-02.

## Why U0350 was taken up after U0252

The same analyst took up this study directly after the study of U0252, "YHWH's counsel that stands, and the plans of men", which it had completed and pushed as s-U0252 in the same clone (commit f2d8df69). At its close I advised U0350, and the coordinator assigned it. The reason: U0350 stands beneath U0252 [recorded: g04.31.1], and the U0252 study had read and counted the passages this entry names (Nah 1:9, 11; Ps 2:1-2; 21:12; Isa 10:7; 14:26-27). It had also left to U0350 the counsel against YHWH that is named without an outcome (U0252 record, O2: Ps 83:4-6; 5:11). That reading was still held.

U0350 is studied here as a study of its own: from its own entry (concept-list.md 62.7.2; list/w06-entries.md), its one merged record (Nah.P3.concept.7) and the passages they cite. The U0252 record is cited where it bears on a passage, and is not taken as settling anything here.

## Prayer at the start

I prayed that the Father's name be hallowed and His will done in this study, that He give wisdom, in faith, to read His word as its authors meant it, guided by His Spirit, adding nothing to it and altering nothing in it, that He forgive my errors and keep the work from error and evil, in the name of Jesus, with thanksgiving.

## Read for this study

- The assignment (tools/studies/U0350.md), in full, with its section "Points from the first review of the concept studies".
- BRIEF-concept-study.md, read again in full. The Pass 3 instructions, the specification of meaning and order-of-writing.md were unchanged since my full readings (last change 2027-01-02 01:58 UTC, commit 3e7ee0ec).
- The entry (62.7.2). It records no open disagreement. Its Includes names Ps 2:1-2; 21:12; Isa 10:7; 14:26-27 "as the Nahum record names them", and its exclusion rule is "plots of men against men unless the text calls them plots against YHWH".
- Nah.P3.concept.7 (nahum/pass3/concepts.jsonl). It holds one passage, Nah.1.9a, with two spans (1:9; 1:11), and is related to Nah.P3.concept.9.

## Points from the first review, and how this study meets them

- Every link called held, removed or missing was looked up in matrix.md, in the book's pass3/links.jsonl and in both queues (queue.jsonl and pass3/queue.jsonl); record section 2 gives the result per passage.
- Sources: the library's INDEX.md and the repository's working-directory/sources/ were checked. Swete (swete-pass2) was used where it has the verse. It lacks Wis 3:5-17 and is damaged at 4 Kgdms 19:28, so those are quoted from CCAT Rahlfs. The SBLGNT apparatus is the library's copy. BDB: the library holds only the openscriptures outline of BDB, with senses and no references, so the one lexical point that would need a reference is marked "citation needed" (H3).
- Signatures: Nahum has 5 signatures, one of them mine as s-U0252; it is not signed again. Every other book used has 10.
- The open matters are recorded with every reading and handed on (H1-H4), not closed in the record.
- A concept link is queued for all 23 counted passages that the merged record does not hold.
- The tests T1 and T2 were applied to every counted passage. The two counted passages that do not clearly meet them (Ps 21:12; Isa 10:7) are marked and handed on.
- Hebrew, Aramaic and Greek are quoted in the edition's form, with Ketiv and Qere marked (Num 16:11; Dan 7:25; Dan 8:11) and the SBLGNT marks kept.

## Scripts used (kept outside the repository, /home/user/scratch/study-10/u0350/)

Each script locates words or prints text; none judges. The passages, tests and readings were decided by reading.

- locate.py and show.py (shared) locate and print verses; pid.py gives passage ids; mlinks.py prints matrix rows, pass3/links.jsonl records and queue.jsonl lines for a passage (output in mlinks.out). Each pass3/queue.jsonl was grepped separately.
- lxx.py prints CCAT Rahlfs verses. A short one-off call of it located θεομαχ-, φρυα- and «κατὰ τοῦ κυρίου» in the Apocrypha of the CCAT text. The branch text of Wisdom was read from /home/user/scratch/study-10/u0252/apo/Wis.js (fetched earlier today with `git fetch origin apocrypha-pseudepigrapha` and `git show FETCH_HEAD:<path>`).
- canon.py puts each span in the edition's form: 24 rows, none not found.
- checkq.py checks that every quoted Hebrew or Greek string occurs in the edition texts. In the record, 12 strings are not found as whole strings, and each was checked by hand:
  - Qere forms from the OSHB files: «תַלִּינוּ», «עִלָּאָה», «הוּרַם»;
  - LXX quotes with the elision mark «ἐπ’», which CCAT prints (E)P') and my converter drops;
  - Robinson-Pierpont readings from the SBLGNT apparatus.
  In handed-on.jsonl, none are missing.
- gen_s2.py lays out section 2 from passages.canon.tsv and the matrix notes, which were written by hand (mnotes.txt). write.py writes handed-on.jsonl and appends the queue lines.

## Stages and results

1. Entry and record: I read the entry (62.7.2), the member's entry g04.31.1 and Nah.P3.concept.7, with the Nahum record's structure, word senses, referents and handed-on items. Nah.P3.handed.7 (the plotter of 1:11) is with the council.
2. Tests: T1 (a counsel, scheme, purpose, gathering or war set against YHWH himself, against him and his anointed, or against the Christ where the text joins him to the Lord) and T2 (the rule that counsel or war against YHWH cannot succeed). Each counted passage is marked named or described.
3. Search: I searched every book, by the words of record section 3 located by script, and read each place in context.
4. Count: 24 passages in 11 books (19 OT, 5 NT); 1 held (Nah.1.9a), 23 not held. Two passages counted on the entry's Includes do not clearly meet the tests (Ps 21:12; Isa 10:7; H1, H2).
5. Links: one new link queued within Numbers (Q-L1, 27:3 → 16:11). One question queued to the Revelation reading (Q-R1, whether Rev 19:19 takes up Ps 2:2).
6. Record: sections 1-13. Divergent readings D1-D7: D1, D5 and D6 are handed on; D2-D4 are recorded; D7 is with the council as Nah.P3.handed.7. Observations O1-O16.
7. Handed on: U0350.H1-H4.
8. Queue: 25 lines in 10 books (23 concept links, Q-L1, Q-R1). Before appending I pulled and checked that no U0350 line existed.

## Facts used and signed

None signed in this study. Nahum (750-732 BC; 5 signatures) was verified and signed by me as s-U0252 at 05:43 UTC today, so it is not signed again. Every other book used (Numbers, Psalms, Proverbs, Hosea, Isaiah, Daniel, 2 Kings, 2 Chronicles, Acts, Revelation) has 10 signatures. The dates of Job, 2 Thessalonians and the other books named only in observations are not used.

## Refusals

None: no tool or permission check refused an action in this study.

## Next concept advised

U0349 (The arrogant ruler) overlaps this concept at Dan 7:25 and 8:25 and is the nearer home of Dan 11:36 and 2 Thess 2:4 (O8). It is not in the order of studies' first group as I read it, so I do not advise it unless it is waiting. Among the waiting concepts, U0467 (YHWH stirs the spirit and turns the heart; order 76, waiting) meets this concept at Rev 17:17 and is contained in U0252, whose passages I still hold (Prov 21:1; Josh 11:20; 1 Kgs 11:14, 23; 2 Sam 24:1; Jer 51:11; Rev 17:17). I advise U0467.

## Prayer at the close

I gave thanks to the Father for the study and asked, in the name of Jesus, that what was read rightly stand and what was read wrongly be corrected, and that His name be honoured above every counsel set against Him.
