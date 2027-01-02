# Notes of s-U0252: concept study of U0252, "YHWH's counsel that stands, and the plans of men"

Analyst: s-U0252 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-10, branch pass3. Begun 2027-01-02.

## Why U0252 was taken up after U0117

This study was taken up directly after the study of U0117 (the word of YHWH that does not fail), which the same analyst completed and pushed, as s-U0117, in the same clone. At its close I advised U0252, and the coordinator assigned it. The reason: the entry of U0252 excludes "the word fulfilled as such (U0117)", and the U0117 study drew that boundary from U0117's side (U0117 record sections 5 and 12, O8 and O13; U0117.H4), leaving to U0252 the passages where a counsel or purpose (עֵצָה, זָמַם, מַחְשָׁבוֹת) is said to stand or be done without a word spoken: Isa 14:24-27; 46:10; Jer 51:29; Lam 2:17; 3:37-38; Zech 1:6; 8:14; Prov 19:21. The reading of those passages, and of 1 Kgs 12:15, 24, was still held.

U0252 is studied here as a study of its own, under its own assignment (tools/studies/U0252.md), from its own entry (concept-list.md 62.7) and the eight book records it merges. The U0117 record is cited only where it bears on a passage.

## Prayer at the start

I prayed that the Father's name be hallowed and His will done in this study, that He give wisdom in faith to read His word as its authors meant it, guided by His Spirit, without adding to it or altering it, that He forgive my errors and keep the work from error and evil, in the name of Jesus, with thanksgiving.

## Read in full for this study

- the assignment (tools/studies/U0252.md), with its section "Points from the first review of the concept studies";
- BRIEF-concept-study.md and pass-3-instructions.md (both last changed 2027-01-02 01:58 UTC, unchanged since I read them in full for U0117; read again for this study);
- specification-of-meaning.md (last changed 2026-12-28; unchanged since my full reading for U0117);
- order-of-writing.md (unchanged since 2026-12-29);
- the approved entry (concept-list.md 62.7, with 43.4 and 212.1 naming it), all nine open disagreements, and the entries beneath it (U0253, U0350, U0467, U0561) as far as they bear on it;
- the first-group selection (order/first-group-d04.md, U0252).

## Points from the first review, and how this study meets them

- Every link called held, removed or missing is looked up in matrix.md, in the book's pass3/links.jsonl and in its queue.jsonl (the script mlinks.py is extended to print queue lines naming the passage).
- INDEX.md is checked before any source is said to be absent.
- Open matters are recorded with every reading and handed on, not closed in the record.
- A concept link is queued for every counted passage no merged record holds.
- The stated tests of what counts are applied to every counted passage; exceptions are recorded.
- Hebrew and Greek are quoted exactly as the edition prints them, with Ketiv marked.

## Scripts used (kept outside the repository, /home/user/scratch/study-10/u0252/)

Each locates words or prints text; none judges. The passages, tests and readings were decided by reading.

- pid.py (shared, from the U0117 study) locates the Pass 3 passage id of a verse; mlinks.py (shared, extended for this study) prints the matrix rows, pass3/links.jsonl records and queue.jsonl lines for a passage id. Each book's pass3/queue.jsonl was searched separately with grep.
- canon.py puts each span in the exact form the edition prints (the source is not NFC) and checks that it occurs in the verse text, keeping the SBLGNT critical marks (⸀ ⸂ ⸃). Result: 142 rows, none not found.
- lxxdump.py prints the CCAT LXX text, and apo/*.js holds the Swete texts of Wis, Jdt, Esth (Greek) and Sir, read through `git show FETCH_HEAD:<path>` after `git fetch origin apocrypha-pseudepigrapha`. checkq.py checks that every Hebrew or Greek string quoted «...» in the record and in handed-on.jsonl occurs in the edition texts. In the record, 11 strings are not found as whole strings, and each was checked by hand: spans that cross a verse boundary (checked by canon.py), Qere forms taken from the edition's word table (e.g. Neh 4:9 Qere «וַנָּשָׁב»), and Robinson-Pierpont readings quoted from the SBLGNT apparatus, which were checked in the library's apparatus files. In handed-on.jsonl, none are missing.
- gen_s2.py lays out record section 2 from passages.canon.tsv and the matrix notes, which were written by hand (mnotes.txt). write.py writes handed-on.jsonl and appends the queue lines; it adds text only.

## Stages and results

1. Entry and records: I read the entry (62.7) with its ten open items and the eight merged records (2Sam.concept.11, Prov.P3.concept.10, Isa.P3.CON04, Lam.P3.CON21, 1Kgs.P3.concept.25, Jas.P3.concept.37, Luke.P3.concept.15, Acts.P3.concept.07). Together they hold 59 of the passages counted.
2. Tests: T1 (God's counsel named or described as standing, done, not turned back), T2 (men's plans set under God's), T3 (an event in human affairs said to be from YHWH, beyond or against the choice of the men who did it). Each counted passage is marked named, described or shown. The δεῖ of Luke and Acts is "recorded apart" (entry, Description).
3. Search: I searched every book by the words and expressions given in record section 3, located by script, and then read each place in its context. Apocrypha read as observations only: Wis 9:13; Jdt 8:16; 9:5-6; Esth C 2-3 (Greek); Sir 33:13; 39:18.
4. Count: 142 passages, 97 OT and 45 NT, in 29 books; 59 held, 83 not held. Four passages were counted that do not meet the tests (passages 44, 79, 98 and 104: Isa 9:5; Lam 3:36; Jas 1:11; Luke 13:16); they are recorded, and handed on as U0252.H4.
5. Links: for all 142 passages I looked up the links in the matrix, in pass3/links.jsonl and in both queues. One new link was queued within Acts (Q-L1, 4:28 → 2:23). One matrix link with no Pass 3 judgement was sent to the Proverbs analyst (Q-C1, Prov.21.31a>L0). The Acts 2:23 → Luke 22:22 proposal already stands in acts/pass3/queue.jsonl and was not queued again. No concept line for U0252 existed in any queue before this study.
6. Record: record.md, sections 1-13. Matters left with the council and not handed on again: D1 (2 Sam 24:1), D2 (evil from God, H-U0533-05), D3 (the relenting, U0185 item 3 and U0117.H1) and Jer 51:12 / Lam 2:17 (Jer.P3.H-01). Open and recorded with their readings: D4 (Prov 19:21 LXX, which resembles Ps 32:11 LXX; citation needed: a commentary on the Greek Proverbs) and D5 (Isa 46:11 Ketiv «עצתו», Qere «עֲצָתִי»). Observations: O1-O20.
7. Handed on: handed-on.jsonl, U0252.H1 (U0559 beneath or beside), H2 (relation to U0093), H3 (the will of God: placement), H4 (the four passages that fail the tests) and H5 (Books: the 21 books beyond the eight named).
8. Queue: 85 lines appended, in 27 books: 83 concept links, Q-L1 (acts) and Q-C1 (proverbs). After the last pull I checked that no line appended since my link checks touches Acts.4.27a, Prov.21.31a or any U0252 line. The lines that other analysts added for the passages counted here (s-U0336, s-U0512, s-U0280, d10) belong to other concepts.

## Facts used and signed

Signed in facts/order-of-writing.json as s-U0252, 2027-01-02 05:43 UTC, because they had fewer than 10 signatures:
- Job (1446-1406 BC): Job 1:1; 19:23; Ezek 14:14; Bava Batra 14b-15a, in the library (Sefaria): "Moses wrote his own book ... and the book of Job".
- Nahum (750-732 BC): Nah 1:1; 3:8; Josephus, Antiquities 9.11 (library, Gutenberg 2848), Nahum in the time of Jotham.
- James (AD 30-62): Jas 1:1; Gal 1:19; Acts 15:23; Josephus, Antiquities 20.200 (James the brother of Jesus stoned, after Festus's death and before Albinus arrived); Eusebius, Church History 2.23 (library, New Advent), quoting Hegesippus.
The other facts used had 10 or more signatures.

## Refusals

None: no tool or permission check refused an action in this study.

## Next concept advised

U0350 (Plotting against YHWH; order of studies 49, waiting) is contained in U0252 as recorded (g04.31). Its passages (Nah 1:9, 11; Ps 2:1-2; 21:12; Isa 10:7; 14:26-27) have already been read and counted here, and O2 (Ps 83:4-6; 5:11) is left to it. After it, U0467 (YHWH stirs the spirit and turns the heart; 76, waiting), also contained [agreed]: Prov 21:1, Josh 11:20, 1 Kgs 11:14, 23, 2 Sam 24:1, Jer 51:11 and Rev 17:17 are counted here. U0559 and U0560 (98 and 99, waiting) meet this concept at the δεῖ of Luke and Acts, but the placement of U0559 waits on U0252.H1.

## Prayer at the close

I gave thanks to the Father for the study and asked, in the name of Jesus, that what was read rightly stand and what was read wrongly be corrected by those who come after, and that His counsel be honoured above the plans of the one who studied it.
