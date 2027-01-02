# Notes of d07: decisions on the registers of review 1 (d02, d08, d11)

Member d07 of the standing council, 2027-01-02. Assignment: `/home/user/tools/council/decide1-d07.md`. Decisions: `../register/decisions-review1-d07.md`.

## Prayer

At the start I prayed that God's name be hallowed in this work. I asked for wisdom in faith, for the guidance of the Holy Spirit so that nothing is added to His word or altered in it, and for forgiveness of what I would misread, in the name of Jesus, with thanksgiving.

At the close I gave thanks for the work completed. I asked that any error in these decisions be brought to light and corrected by those who come after, in the name of Jesus.

## How I worked

1. I brought the clone up to date (`git pull --rebase origin pass3`). Then I read in full:
   - the Pass 3 instructions, with phase 4 and "Review of the concept studies";
   - the specification of meaning;
   - the reviewers' assignment (`review1-d01.md`);
   - "The standing council" in `BRIEF-concept-council.md`;
   - the rule of the reference of facts on overlapping books (`order.rule`).
2. I read the three registers and the reviews they come from (d02, d08, d11). I also read the other nine registers, to see the entries of the same kinds (one word or one formula; direction between overlapping books; records closing what the list or the council left open).
3. For each entry I read:
   - the study's record at the places the entry names, and its `handed-on.jsonl`;
   - the approved entry of the concept in `council/concept-list.md`: U0039, U0217, U0258 and U0011 on the visitation decision (d04 q52), and U0317;
   - the queue lines named;
   - the book analysts' Pass 3 links: Isa.23.15a>L0, Isa.63.15a>L4 (Isa.P3.links.hold), 1Tim.1.8a>L1, Luke.6.27b>L0, Prov.P3.link.r6, Jer.P3.L.025, with Prov.P3.reading.15 and 2Kgs.P3.concept.05;
   - the passages themselves in the compact text.

   A small script in `/home/user/scratch/council-g07/decide1/` printed verses from `plain.md`. A second placed notes after a uniquely matched line of a record. A third appended queue lines. A consonantal search located «בית אוצר» to check rv1-d11-003. None of them judged anything: every decision was made by reading.
4. I stated five rules (R1-R5, with R3a applying R3 to the visitation). Each rule has its reason from the instructions, the specification or an earlier decision of the council. I applied each rule alike to every entry of the three registers that it governs. I compared them with the rules that d01, d04 and d10 stated in their decision files (pulled during the work), and they agree: on link or observation (d01 rule 2; d04 R2), on direction (d01 rule 3; d04 R6), on the concept link (d01 rule 4; d04 R1) and on records closing matters (d04 R5).
5. I wrote the decisions into each record at the place concerned, beginning "Decided in review 1 by d07, 2027-01-02", and kept the earlier wording. Two readings were added: U0425 D7 and U0039 D17. Two matters were handed on: U0425.H11 and U0039.H6. Queue lines were appended and never changed: 20 lines in 11 books. I committed after each register and pushed. Three pulls conflicted in `queue.jsonl` files (isaiah, zephaniah, matthew, nehemiah, revelation, 2-samuel, hebrews). In each case both sides were appends, and every line from both sides was kept, with only the conflict markers removed. Each file was checked afterwards as valid JSON lines.
6. Facts of the reference. Every fact I relied on for a direction has ten signatures: Prov, Jer, Eph, Rom, Luke, Matt, 1Sam, 2Sam, Ps, Zeph, 2Kgs. I did not rely on Galatians (7 signatures), Nahum (4) or Malachi (6). The Ephesians-Galatians pair is decided by R1 on its wording, so no direction is needed. Nahum and Zephaniah are decided on wording. The Nehemiah-Malachi direction is not decided here. So no fact was signed.

## Entries that were hard to decide

- **rv1-d02-003 (U0425, 2 Kgs 11:1-3).** The account stands three chapters after 8:19, and the 2 Kings analyst reads it as showing the lamp kept, which is a real reading of the book's design. But the narrator names David's sake where he means it and not here, and only 2 Chr 23:3 joins the event to the word. I could state the rule (R3) but could not close the passage without deciding what the narrative means. So the readings went to D7 and the matter was handed on, and the concept link is held. Splitting 2 Kgs 23:26-27, which is kept because it reverses the concept's own words, from 24:3-4, which is not linked because its words are those of Deut 29:19, took a close reading of both.
- **rv1-d02-005 (U0217, פקד).** The council's earlier decision that "visitation does not state the measure of the deed" gave the rule. Applying it was harder:
  - Isa 26:21 adds the disclosure of the hidden blood.
  - Zeph 1:12 joins the visiting to the search with lamps and to the denial that YHWH does good or ill. That is the thinnest of the three kept passages. I kept it because the search is the deed sought out, and I widened the span so that the reason stands in it.
  - Isa 13:11 adds nothing to the visiting, and goes to the boundary with Amos 3:2.
- **rv1-d08-004 (Isa 63:16 / Deut 32:6).** The study and the reviewer both weighed only the noun, and by that measure the study is right. Reading Isa 63:7-64:11 whole showed the Song's words around the confession (63:8 with 32:20 in the same form, «יְמֵי עוֹלָם» with 32:7, the carrying of 32:11, the maker of 32:6), and that decided it for the book analyst's callback. I did not decide Mal 2:10 or the Jeremiah uses, which have no such setting.
- **rv1-d08-005 (Prov 23:11 / Jer 50:34).** The direction rests on the arrangement of Proverbs (22:17-24:22 before the "also" of 25:1) and on the fuller form in Jeremiah, not on any heading that names Solomon. It is probable rather than certain, and I said so. The register says that neither reader gave a textual basis. That holds of the U0020 study, but the Proverbs and Jeremiah analysts did give one.
- **rv1-d11-001 (U0039).**
  - Isa 33:5 is kept only because the clause joins the height to Zion. The queued span «כִּי שֹׁכֵן מָרוֹם», the height alone, would have fallen under the exclusion, so the span was widened.
  - Heb 8:5 is kept as later disclosure of an included passage, while Heb 9:11, 24 is excluded. This follows the entry's own inclusion of the pattern and its exclusion of the heavenly sanctuary apart from the people.
  - Rev 13:6 turns on the apposition, which the text leaves open, and it was handed on.
- **rv1-d02-006 (1 Sam 2:10).** The record's "later Scripture" for Ps 2 and 110 would have read the psalms as disclosing the song's king. By the texts (the heading of Ps 110; Acts 4:25; 2 Sam 5:4-5, which tells David's reign as finished), the psalms are not later than the book. They are called "other Scripture" with no direction, and the two levels of hearers are stated.

## What remains

- The standing council: U0425.H11 and U0039.H6, and the held queue lines on 2Kgs.11.1a and Rev.13.5a that wait on them.
- For jim: nothing. No decision in these three registers changes the approved concept list. Had option (a) been taken for rv1-d11-001, the entry's exclusion would have needed restating, and that would have gone to jim. It was not taken.
