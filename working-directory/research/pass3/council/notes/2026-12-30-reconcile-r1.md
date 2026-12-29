# Notes of reconciler r1 (Pass 3 standing council), 2026-12-30

## Prayer at the start

I prayed at the start of the work, in secret. I asked that God's name be hallowed in it, for wisdom to read His word as its authors meant it, and that the work bring no error into His word, in the name of Jesus and with thanksgiving.

## Assignment and place of work

- Assignment: `/home/user/tools/council/reconcile-r1.md`. My part covers M1-M4 and m1-m7 of `/home/user/scratch/review-decisions/v7.md`, and the conflict of method of `v2.md` (D04-3) between d03 questions 7 and 12 and d04 questions 1, 10 and 12.
- Clone: `/home/user/analysts/council-r01`, branch pass3, brought up to date with `git pull --rebase origin pass3`. The pull succeeded at the first attempt. The members' files were read at commit 4ce904b.
- Output: `decisions/reconcile-r1.md`. Scratch: `/home/user/scratch/reconcile-r1/` holds helper scripts that only extract sections, units, records and verses, list ancestors of placements, and check quoted wording. Every judgement was made by reading.

## Read

- The brief (`BRIEF-concept-council.md`), the Pass 3 instructions, the specification of meaning, the reference of facts (order of books), and `decide-d01.md` for the rules of work.
- `v7.md` in full, and `v2.md` (D03-4, D04-1 to D04-9 and the summary).
- Every section of the twelve files that decides a conflict in my part:
  - d01: D01-13, 31, 49, 53, 66;
  - d02: 9, 14, 52, 63, 70, 72;
  - d03: 3, 4, 7, 8, 9, 12, 13, 20, 27, 34, 35, 50, 51, 52;
  - d04: 1, 10, 12, 23, 38;
  - d05: 29, 50;
  - d06: Q37;
  - d07: 22, 23, 45;
  - d08: U0100/U0515, U0394/U0515;
  - d10: 8, 51;
  - d11: 30;
  - d12: 20.
- The list entries U0020, U0070, U0123, U0130, U0140, U0178, U0181, U0337, U0379, U0394, U0422, U0448, U0515, U0524, U0548, U0720, U0804, U0912, U0045 and U0033 (fields read as needed).
- The records Mic.P3.concept.8, 1Kgs.P3.concept.29, Josh.P3.concept.2, Ezra.concept.14, Neh.concept.11, Neh.concept.18, Dan.P3.concept.11, Josh.P3.concept.28, Gen.P3.C.013 and Exod.P3.CON26 (with Exod.P3.CON23 for the passages of Exod 39-40). The handed-on matters H-Zech-10 and Hag.ho.9.
- The passages, in text.md:
  - Num 36:2-9; Josh 7:5-10; 9:9; 10:12-14; 14:9; 18:6, 10; 19:51; Deut 4:20; 9:26, 29; 32:9;
  - Gen 1:31; 2:1-3; 6:22; 7:5; Exod 39:32, 42-43; 40:16, 33; Num 1:54;
  - 1 Sam 7:8-9; 15:22; Eccl 4:17; Jonah 1:9, 16; 3:5, 10; Mic 2:1-5, 10; 7:14-18; Joel 2:17; 4:2; Jer 15:1;
  - 1 Kgs 8:36, 41-43, 51-53; 10:1; 12:16; 21:3-4; 1 Chr 15:15; 16:40;
  - Hag 2:23; Zech 3:8; 4:9; 6:11-13; 9:9; Ezra 9:7; 10:1, 3, 5; Neh 10:1, 30; Ps 106:23;
  - Matt 12:41-42; 1 Cor 5:9-13; 15:24; 2 Thess 3:14-15; 2 Pet 1:11; Eph 5:5; 2 Tim 2:11-12; 4:1, 18; Heb 4:8-9; Rev 11:15; 12:10.

## Decided, and why (in brief; the reasons are in the file)

- M1: U0337 merged into U0130 (the land; Mic 2:5 takes up Josh 18:10, and Num 36:2, 7-8 joins the lot and the fathers' inheritance). The people's sense goes to U0379, with the two records named there. U0130 and U0379 are related.
- M2: the merge of U0482 is already removed by d03's correction. The Zerubbabel or Joshua exclusion is dropped, and the referent is kept open (H-Zech-10; Hag.ho.9). d07's relations are restated against U0096.
- M3: U0515 merged into U0394 (d08). U0524 stays as the pledge, and Ezra.concept.14 is named in it for Ezra 10:3, 5 (d07's reading kept). U0524's disputed placement beneath U0515 lapses, and U0394 and U0524 are related.
- M4: U0912 merged into U0548 (d02 70). d12 20's reading is carried as support in U0548's disputed placement beneath U0093. d11 30's placements move to U0548, with the outcomes of m17 stated.
- m1: Josh 7:6-10 goes to the merged cry unit (a lament from distress, not a request for direction). Josh 10:14 is at the edge of both. The outcome of d03 question 8 is stated both ways.
- m2: U0283 merged into U0178 (Matt 12:41-42 joins Nineveh and the queen of Sheba). d10's name, adjusted.
- m3, m4, m5: the passages are named now, under a rule stated once at the head of the file and applied alike. In m4 one error is corrected: Exod 40:16 is in no Exodus record.
- m6: U0070's recorded placement beneath U0140 stands, with d02's sentence as its ground. 1 Chr 15:15; 16:40 are named, restated against D01-13's merged entry.
- m7: 1 Cor 5:9-11 is named in U0720. Whether the removal and the admonition are degrees of one discipline is kept open.
- Method: the direction decides neither way, and the count rests on the wording. This supersedes the reason of d03 question 12 and one clause of d04 question 10. The outcome of d03 question 12 is left to M10 (another reconciler), with both outcomes stated.

## Checks

- Quoted wording: 89 segments, all found in text.md after NFC normalisation (`qcheck.py`).
- Circles: checked with `anc.py` against the Belongs to fields of the list. None of the changes places a unit beneath one of its own descendants.

## What remains

Nothing in my part. The changes wait on the director's approval, together with the other reconcilers' parts. M10 bears on d03 question 12 (see the file's section 12). m14 bears on m1 (d03 question 8), and m17 bears on M4 (d11 question 30).

## Prayer at the close

I prayed at the close, in secret. I gave thanks for the work, and asked that only what is true in it be carried forward and that what is mistaken be corrected, in the name of Jesus.
