# Notes of d09: decisions of review 3 (registers review3-d01 and review3-d05)

2027-01-02. Member d09, standing council. Decisions: `council/register/decisions-review3-d09.md`.

## Prayer at the start

I prayed that the Lord would give wisdom and guide the work, so that nothing in it brings error to his word, in Jesus' name, with thanksgiving.

## How I worked

- I read the instructions, the specification and the concept list. I read the registers review3-d01 and review3-d05 and the reviews they answer. I read the records and handed-on files of U0196, U0408, U0870, U0559, U0458, U0291, U0430, U0635 and U0159. I read the passages in the editions of the project (plain.md), and the decisions of review 1 and review 2. I also read decisions-review3-d10, where d10 decided register d03.
- For each entry I looked first for a rule in force. I decided two new rules, and only where no rule answered.
  - Rule 1 covers lines queued before the rules of review 2 that rest on a matter the study hands on.
  - Rule 2 covers a Description clause that the rest of the entry goes beyond.
  - d10's rule 2 agrees with my rule 1, and d10's rule 4 agrees with rv3-d05-006.
- Each record got a dated note "Decided in review 3 by d09, 2027-01-02", and the earlier wording was kept. Matters still open went to handed-on.jsonl: U0408.H11, U0870.H10, U0559.H18 and U0559.H19. Lines were appended to queue.jsonl only: 27 for register d01 and 8 for register d05.
- I checked every quotation I added against the edition text (plain.md). I also checked that the diffs were additions only, except for the quotation correction below.
- Register d01 was committed and pushed first. The first pull conflicted in nine queue.jsonl files. Every line from both sides was kept, and each line was checked as valid JSON before the rebase went on.

## The hard entries

- **rv3-d01-001 (Rom 1:24).** T1 asks for God as the object of the honour or dishonour. In Rom 1:24 the bodies of the despisers are dishonoured. The study's T1 would set the passage apart. But the entry's Name and Description are two-sided ("makes despised those who despise him"). So the answer in kind belongs to the concept as the list states it, and Rom 1:24 ties it by «Διὸ» to the glory withheld (1:21, 23). It stays counted on that ground, not on T1 (d04 R4; d07 R3).
- **rv3-d01-004 (test 1b).** The question was whether the test's second sentence is part of the test or only a description. It is part of the test: its second alternative exists only to admit Jer 50:5. So Isa 54:9-10, Isa 59:20-21 and Rom 11:25-27, which name no making, establishing or joining, are not counted by 1b. On one reading they show the concept, so they stand at the boundary with holds rather than being set apart.
- **rv3-d01-009 (U0559, the Includes against the Excludes).** The Includes name "the explicit citations of both letters" (2 Peter, 1 Corinthians), while the study set some of them apart by its tests. This is a question of the list. I placed the citations at the boundary (B24, B25) with held lines, handed on U0559.H18, and made a recommendation for jim.
- **rv3-d05-005 (U0430, the throne).** The test adds "throne" to the Description's "house ... or Jerusalem". I found that Rev 22:1-3 places the throne inside the city named Jerusalem. So the count does not rest on the widening, and rule 2 does not need to widen the Description.
- **rv3-d05-008 (U0159, Ezra 1).** The study treated the going up to build as outside A2. A2's words, "the return narrated", reach Ezra 1:5-11. The hard part was choosing which blocks to link. I linked the blocks whose own words narrate the going up (1:5, 1:11), and the proclamation (1:1-4) is reached through them.

## A correction of quotation form

Many Hebrew quotations copied from the registers matched the edition under NFC normalisation but not in the edition's own order of marks. Before the close, the quotations in my own notes, handed-on lines and decisions file that were committed in e0535599 were rewritten in the edition's raw order. The d05 queue lines were written in that order. The queue lines of e0535599 were already in it. The earlier forms are kept in git history. One quotation, ἀτιμωθήσεται (1 Sam 2:30 in the Greek), is not from the edition in plain.md, and was left as written.

## Things to note

- The reviewers' file named in the assignment as `tools/council/review3-d09.md` does not exist. I read the registers' own reviews, review3-d01.md and review3-d05.md, in its place.
- The assignment speaks of "three registers", but it assigns two: review3-d01 and review3-d05. I decided those two.
- No tool or permission check refused an action.

## Prayer at the close

I gave thanks for the work done, and prayed that the Lord would correct by the council whatever in these decisions is wrong and keep what is true to his word, in Jesus' name.
