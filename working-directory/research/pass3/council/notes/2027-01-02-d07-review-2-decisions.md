# Notes: d07, decisions of review 2 of the concept studies

Member d07 of the standing council, 2027-01-02. Assignment: `/home/user/tools/council/decide2-d07.md`. Decisions: `council/register/decisions-review2-d07.md`.

**Prayer.** At the start I prayed for wisdom, asked in faith, and for this work to be guided and kept from error, so that it brings nothing false into His word and alters nothing in it, in the name of Jesus and with thanksgiving. At the close I gave thanks, and I asked that whatever I decided wrongly would be found and corrected by the council.

## How I worked

1. I brought the clone up to date. I read the Pass 3 instructions in full, with phase 4, "Review of the concept studies" and "Reference of facts", and the specification of meaning. I read the reviewers' assignment (`/home/user/tools/council/review2-d01.md`), the register `review2-d01.md` and the review `review-2-d01.md`.
2. I read the rules at the head of the four decision files of review 1 and of the four decision files of this round (d02, d05, d08, d11). I compared them rule by rule, and I took as a rule of this round only what three or four of them agree on. They agree on:
   - containment, four of them;
   - open readings, four;
   - the Books field, four;
   - direction, three;
   - applying a study's test alike, three.
   No rule of this round covers signatures. I stated that rule from the section "Reference of facts" and the analysts file.
3. For each entry I read the study's record, the notes where needed, `handed-on.jsonl`, the approved entry in `concept-list.md`, and the queue lines the entry names. I read the passages in `plain.md` and checked passage ranges in `matrix.md`.
   - **U0198.** I printed the 51 correction lines and the 19 lines for passages of U0052 and U0519, and read the verse of each, with the passage around it where the span did not show the whole (Ps 89:2-5; 103:15-18; 106:40-45; Isa 54:4-10; Luke 1:72-73; Ezra 9:8-9).
   - **Ezek 7:10-14**, with Lev 25:13-16, 25-28.
   - **Jer 8:1, 18-23**, with Num 23:21-22 and Deut 33:2-5.
   - **Rom 5:12-21**, against the (c) passages of U0548.
   - **Ps 136:1-26**, with Deut 1:3-4 and Num 32:33.
4. Scripts printed verses and queue lines, appended my lines, checked that every line is valid JSON, and counted signatures by analyst against `facts/analysts-of-the-concept-studies.md`. They judged nothing.
5. I made two commits, one for the register and one for the further matters. Pulls conflicted in the append-only queue files, and I kept every line of both sides each time.

## Entries that were hard to decide

- **rv2-d01-001 (U0198).** The hard part was the test of what U0198 "adds" beyond U0418. Nearly every YHWH ḥesed passage is within some bond, so "names a covenant" could not be the test: on that test every U0418 passage would get a second link, which is what rule 5 of review 1 forbids. I took the test from U0198's own Description. It names what U0198 holds beyond YHWH's lasting ḥesed: human ḥesed, the idiom, and ḥesed given to the king, to the fathers by oath and to the people as bride-price.
  - On that test the Davidic passages stand: 1 Chr 17:13, with the words of 2 Sam 7:15 that the entry itself cites; Ps 18:51 as the parallel of 2 Sam 22:51; Ps 89; Isa 55:3; 1 Kgs 3:6. Luke 1:72-73 stands for the oath.
  - Isa 54 gave me pause, because of the husband in 54:5. I judged the marriage bond to be U0305's, since the verse does not give ḥesed as a betrothal gift.
  - Ezra 9:9 stands because Gen 39:21, with the same idiom, is counted in group A (d04 R4).
  - Jer 9:23 is held with H6, because U0418's entry names it while H6 asks whether it is U0198's only.
  - U0138's two lines stand. The list "names it here, not placed", and d08's rule 7 says that a handed-on containment leaves the list to govern.
- **U0198.H10.** The register asked that it be decided with rv2-d01-001. The rules of review 1 (d01 rule 4, d04 R1) and the council's own d04 question 27 decide it. I am aware that this withdraws 16 lines the study queued on passages that plainly name ḥesed. But the ḥesed there is a word of a formula that another concept holds whole, and the list already records the relation. Three passages go beyond the formula and keep their lines.
- **rv2-d01-003 (Jer 8:19).** I looked for a ground that would tell Jer 8:19 apart from Num 23:21 and Deut 33:5, as option 3 asks. The Greek weighs differently, but it does not settle the Hebrew of Jer 8:19, and the record states no other ground. So the three go alike. YHWH's answer in the same verse, «מַדּוּעַ הִכְעִסוּנִי», is strong support for reading (a), and I recorded it. It does not exclude a human king, in a chapter that opens with the bones of Judah's kings.
- **rv2-d01-005 (Rom 5:17).** The entry's comparison holds against the study's stated ground ("does not name the kingdom") but not against its test ("with him or in his kingdom"). Each counted (c) passage has the "with" or the kingdom or the throne in its own words or its sentence. Rom 5:17 has "through". So the verse fails the test on either sense of the verb, and it is set apart without a hold. The sense itself is left open for the word study.
- **rv2-d02-003, the Ps 136 row.** Both decisions rest on the same fact. Sihon and Og fall in the fortieth year, the last year of Genesis' range in the reference. d02 reads this as "within the range", d05 as "no earlier than its end". I took d05's reading, because the reference and the text together exclude the opposite direction except at a single shared year, and I recorded that year as the caution. I did not make 136:23-24 part of the basis, since the later low estate is not dated.
- **The signature entries.** The analysts file overturns part of what the registers assumed. One clone is not one analyst: study-04 was three analysts and study-07 was at least two, so Ruth needs nothing. The file also shows facts below ten that the studies took as "at ten". I found nothing in the section that lets a member mark signatures or correct counts in the reference. So I wrote nothing there, put notes in the study records, and handed on the rest. The council identifiers (council-gNN, dNN, g06) are not in the file, and I counted each as its own analyst. That is a gap for whoever keeps the file.
