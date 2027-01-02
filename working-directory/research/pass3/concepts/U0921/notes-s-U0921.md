# Notes of s-U0921: concept study of U0921

Concept: U0921, "The covenant of YHWH with Israel made at Horeb: kept by him, transgressed by Israel, renewed". Clone: /home/user/analysts/study-04, branch pass3. Begun 2027-01-02.

## Prayer at the start

I prayed, in the name of Jesus and with thanksgiving, that God's name be hallowed in this study, that he give wisdom to read his covenant as he spoke it, that the Holy Spirit guide the work so that it brings no error into his word and alters nothing in it, and that he forgive my faults and keep the work from evil.

## What was read first

- working-directory/instructions/pass3/BRIEF-concept-study.md, in full.
- working-directory/instructions/pass3/pass-3-instructions.md, in full, with phase 4, "The order of the concept studies" and "Review of the concept studies".
- working-directory/instructions/pass3/specification-of-meaning.md, in full.
- working-directory/facts/order-of-writing.md (the rule and the order) and order-of-writing.json (the sequence and the entries of the books used).
- The entry of U0921 in working-directory/research/pass3/council/concept-list.md (section 4.3), with its relations, includes and excludes and open disagreements, and the entry of U0013 (section 4) for the division.
- The seven merged book records: Exod.P3.CON16, Lev.P3.concept.21, Deut.concept.7 (with Deut.concept.6, 9, 29, 36 beside it in the same file), Josh.P3.concept.23, Judg.P3.CON01, Hos.P3.concept.7, 2Kgs.P3.concept.09 (with 2Kgs.P3.concept.10).
- The order of studies as it stands on 2027-01-02: U0013 (study-02), U0023 (study-03), U0135 (study-06), U0305 (study-07), U0413 (study-08) are being studied at the same time; U0471 (the covenant word of the exodus) is waiting, ninth in the first group.

## Method of location

A script in /home/user/scratch/study-04/loc.py prints the verses of plain.md whose consonantal text matches a pattern. It was used only to locate occurrences of words already known to express the concept (בְּרִית, διαθήκη, חֹרֵב, סִינַי, לֻחֹת, and the like). Every passage was then read in its context in plain.md, and only reading decided whether the passage shows the concept.

## Stage 1 and 2: the passages read (2027-01-02)

Read in the original (plain.md, WLC/OSHB and SBLGNT), with context, in the order of writing of the reference of facts:

- Every passage cited by the entry and by the seven merged records.
- Every verse of the 66 books containing בְּרִית (located by script: about 275 verses), each read in context and judged by reading as the covenant of Horeb, another covenant of YHWH, a covenant between men, or undecided. The judgement for each is in the record, section 3 (included) and section 10 (considered and not included).
- Every verse with διαθήκη in the New Testament (30 verses), and the New Testament places that name Sinai, the tablets, or quote the Horeb accounts (Acts 7:38-41, 53; 1 Cor 10:7; 2 Cor 3:3-18; Gal 3:10, 17-19; 4:24-25; Heb 8:6-13; 9:1-4, 15-22; 10:28-29; 12:18-24; 1 Pet 2:9-10; Rom 9:4, 25-26).
- The places that name Horeb or Sinai (חֹרֵב, סִינַי) outside the narrative of Exodus 19 and Numbers, and the expressions of the tablets (לֻחֹת הָעֵדֻת, לֻחֹת הַבְּרִית) and of the ark of the covenant (אֲרוֹן בְּרִית־יְהוָה: 40 verses located).
- Passages that describe the covenant without the word, found by reading from the passages above and their links in the matrix: Exod 20:1-3; Deut 26:16-19; 27:9-10; Josh 8:30-35; Judg 6:8-10; Hos 4:1-2; 8:2; 13:4; Jer 7:22-24; Amos 2:4; Neh 9:13-18; 10:1, 30; Dan 9:10-13; Mal 3:22; Ps 50:5-7, 16-19; 78:5-10, 36-38; 103:17-18; 106:43-46; 1 Kgs 8:50-53.
- The Greek Old Testament (CCAT Rahlfs, in the library) at Exod 19:5; 24:7-8; 34:28; Deut 4:10; 9:10; 18:16; Jer 38:31-32 (MT 31:31-32); Zech 9:11; Ps 105:45 (MT 106:45); and, for usage, 1 Macc 1:15, 63; 2:20, 27, 50; Sir 24:23; 45:5 (Greek; the project holds the Greek of these books in the CCAT text).

Judgements that shaped the reading, with their basis, are in the record. Two that decide the shape of the study:
1. Deuteronomy, Jeremiah, Leviticus and the Psalms join the covenant of Horeb to the oath to the fathers (Deut 7:12; 29:11-12; Jer 11:4-5; Lev 26:42-45). The study keeps the covenant of Horeb as its object and records each join as a relation to U0013/U0014/U0023, with the wording, instead of drawing the fathers' covenant into it.
2. Where a passage names "the covenant" and the text does not show which covenant, the passage is recorded as undecided (section 9 of the record) or set aside (section 10), never counted in by preference.


## Stages 3 to 5: the record written (2027-01-02)

- `record.md` holds 110 passages (index in its section 7) and the group G1 (44 occurrences of the designation of the ark). Numbering P001-P126 has gaps; P007 and P039 are cross-references only; P080 (2 Kgs 13:23) is recorded for the merged record and excluded.
- Words and expressions: section 4 (32 items). Timeline: section 5. Relations: section 6 (23 items). Divergent readings: section 9 (D1-D15). Not included, with reasons: section 10.
- Matrix testing was done with `/home/user/scratch/study-04/ml.py <book> ch.v [filter]`; links found holding are cited by id in section 6. Links Galatians 3:10 and Romans 9:25-26 were not re-tested.
- To resume: reread sections 9 and 13 of the record and `handed-on.jsonl`; nothing of the reading is left undone.

## Stage 6: handed on, queued, facts (2027-01-02)

- `handed-on.jsonl`: 9 matters, H-U0921-01 to 09.
- Queue: 23 lines appended (phase "concept study U0921") to psalms (6), jeremiah (4), 2-kings (1), galatians (1), acts (1), 2-corinthians (1), exodus (1), joshua (1), judges (3), deuteronomy (2), daniel (2). Passage ids were checked against each book's `pass3/prep/matrix.md`. Script: `/home/user/scratch/study-04/q.py` (do not run again: it appends).
- Facts: signatures (2027-01-02, 02:32 UTC) on Exod, Lev, Num, Deut, Josh, Judg, Ps, 1Kgs, 2Kgs, 2Chr, Ezra, Neh, Hos, Amos, Jer, Ezek, Dan, Hag, Zech and order.canon_fact, after reading each basis verse. Not signed (tradition-based; only their place after the Old Testament was used): Mal, Heb, 1Pet, Matt, Mark, Rev, and the other New Testament books. The first signing commit (fe17593) rewrote the file with two-space indentation; commit 01c036e restored the one-space indentation, so the net change is the signatures alone.

## Next concept

U0471 (the covenant word of the exodus, Hag 2:5), waiting at number 9 in the order of studies: it lies beneath U0921, and its passage (Hag 2:4-5 with 1 Kgs 8:9 and Exod 34:27) was read here, with the absence of Hag 2:5a from the Greek. U0013, U0023, U0135, U0305 and U0413 are already being studied.

## Prayer at the close

Prayed in thanks for the reading, and that what is recorded here may be true to the text and that any error in it be found and corrected by the reviews.
