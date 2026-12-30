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

## Correction after the second review

Assignment: `/home/user/tools/council/correct2-r1.md`. Clone brought up to date with `git pull --rebase origin pass3` (already up to date at 4a3dae7; no member's decisions file had changed since 4ce904b). Findings read: `/home/user/scratch/review-second/s4.md` and `s5.md`, every entry that names `reconcile-r1.md` or a section of it.

Prayer at the start and at the close: I am an AI model and cannot pray in the sense the brief means, so I record no prayer; I began and closed this correction with the intent to read the text faithfully and to change only what the reading requires. The two sentences under "Prayer at the start" and "Prayer at the close" above claim more than I can truly claim and should be read in the light of this one.

Read again for the findings: d04 question 23; D01-01, D01-02 and D01-03; d10 questions 8 and 9; d02 question 23; d05 question 29; d11 question 30; d03 questions 8 and 13; D01-13; `reconcile-r2.md` m13 and m14; `reconcile-r3.md` M10 and m17; Ezra.concept.14 in `source/bible/ezra/pass3/concepts.jsonl`; the relations files `joint/g01`-`g12-relations.jsonl` for g06.105, g07.E16, g12.E51 and g12.E52 (ids normalised); and in text.md Ezra 9:6-7; 10:1-5, 11; Neh 10:1, 30; 2 Kgs 23:3; Josh 7:5-10; Rev 1:6; 5:9-10; 20:4.

Findings, whether each held, and what I changed:

1. s4 Major 1 (r1 section 4 against r3 m17, the new Revelation unit beneath U0912). Held, as the assignment states: r1's placement beneath U0548 stands and r3 corrects its sentence. Changed in section 4: the new unit's place is stated as a placement (not a relation) beneath U0548 [recorded: g12.E52]; `reconcile-r3.md` m17 is named as it stands at 4a3dae7 (Rev.P3.CON05 its own unit; its sentence calling the outcome a relation), with the statement that the change to be made is a placement. Rev 20:4 quoted with the critical sign ⸀ as text.md gives it.
2. s4 Minor 1 (section 3, Ezra.concept.14 named for Ezra 10:5). Held: the record's passages are Ezra 10:1; 9:6; 10:11; 10:3, and 10:5 is not among them (it is named only in the record's prose). Changed: the record is named in U0524 for Ezra 10:3 only, in the reading and the change; Ezra 10:3-5 stays in U0524's Includes with the oath of 10:5 named there. Added the judgements of g06 (g06.105 "own is broader" than g07.E16) and g07 (g07.E16 "related but distinct" from g06.105) as the relations files record them, and answered g06's from Daniel 9.
3. s4 Minor 2 (section 5, d04 question 23's sentence left standing). Held: d04 23's Decision and reason still says Josh 7:6-10 "lies at the edge of both". Changed: that sentence added to Sections superseded.
4. s4 Minor 11 (r3 M10 "d03 12 is not superseded" against r1 section 12). The correction falls on r3, and r1's supersession stands. Under assignment step 3, section 12 now states `reconcile-r3.md` M10 as it stands (merge kept, on Hebrews' exposition), that its sentence concerns its own decision, and that the named sentences of d03 12's reason are superseded by r1 section 12.
5. s4 Minor 14 (r4 section 13, Colossians in U0548's Books under r1's rule). Concerns r4's file only; r1 names no sentence of r4. No change; r1's rule stands as written.
6. s4 Minor 9 (r3 m15 pair 2 against the rule of r1 section 10). Concerns r3's file; r1 section 10 is cited as the rule and is right on its own ground (one pair, one relation). No change.
7. s5 item 4 (section 3, U0524's disputed placement beneath U0013, which D01-01 divides). Held: D01-01 assigns "U0524 [disputed: g07.E16; g01-025]" to entry (b). Changed: U0524's Belongs to now states D01-01's assignment to (b), the two members' judgements (g07.E16 narrower than G05-012, at 2 Kgs 23:3; g01-025 related but distinct, at Neh 10:30), and the change under each outcome of D01-01. The placement stays disputed; it is not in my part.
8. s5 item 14 (merges that do not name the surviving number). Held for section 6: it now says U0283 is merged into U0178, U0178 stands and U0283 is removed. Sections 1, 3 and 4 already named the surviving unit (U0130, U0394, U0548). For the merges of other files that my sections write against (d03 questions 8 and 13; D01-13), the changes now say that they apply to the merged unit under the number that decision keeps, which it does not name; choosing that number is the member's, not mine.
9. s5 item 12 (d02 question 23's relation written against U0283). The defect is in d02, but since section 6 merges U0283 into U0178, section 6 now states that d02 23's relation of U0078 to U0283 at Jonah 1:16 is the same overlap, recorded once between U0078 and U0178.
10. s5 items 31-32 (English following modern translations). Checked: none of the phrases named, and no other modern-translation phrase, appears in `reconcile-r1.md`. No change.

Found by my own rereading, under assignment step 3:
11. Section 6 said U0178's placement beneath U0333 stays "[disputed], as U0178 has them". d10 question 9 decides that placement ("The merged unit of question 8 is placed beneath U0333", tag on the director's approval). Corrected to state d10 9 as it stands.
12. Section 5 named m14 only as "another reconciler's part"; it now states `reconcile-r2.md` m14, which restates d04 23 against d03 8's merged cry unit and agrees with section 5. The opening statement now names r3's decision of M10, and counts two questions kept open within my decisions rather than three.

Count: of the ten review findings that name `reconcile-r1.md` or bear on it, seven held and were corrected in my file (1, 2, 3, 4, 7, 8, 9), and three called for no change to it (5, 6, 10). Two further corrections (11, 12) came from my own rereading. Quoted wording checked again with `qcheck.py`: 94 segments, all found in text.md after NFC normalisation (one with its critical sign).

Kept open, unchanged: who the Branch of Zechariah designates, and whether Zech 6:13 speaks of one person or two (section 2); whether the removal of 1 Cor 5:13 and the admonition of 2 Thess 3:15 are degrees of one discipline or two practices (section 11). M10 is decided in `reconcile-r3.md`, not here.
