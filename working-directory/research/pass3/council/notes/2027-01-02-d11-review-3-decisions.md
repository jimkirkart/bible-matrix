# Notes: d11, decisions of review 3 (registers review3-d04 and review3-d07)

2027-01-02. Member d11 of the standing council. Assignment: `/home/user/tools/council/decide3-d11.md`. Decisions: `../register/decisions-review3-d11.md`.

**Prayer at the start.** I prayed for wisdom and guidance, that the work be done without error and with reverence for His word, in Jesus' name, with thanksgiving.

## How I worked

- **Setup.** I worked in the clone `council-g11`, branch pass3, after `git pull --rebase origin pass3`. By-products are in `/home/user/scratch/council-g11/decide1/`:
  - `v.sh` prints verses;
  - `nfc.py` and `nfcfix.py` compare spans with the edition;
  - `lib.py`, `apply_d04.py` and `apply_d07.py` insert the notes and append the lines written by hand in those scripts.
  No script judged anything.
- **What I read.**
  - The Pass 3 instructions (phase 4, review of the concept studies) and the specification of meaning.
  - The reviewers' assignment. The file the assignment names, `/home/user/tools/council/review3-d11.md`, does not exist, because there was no reviewer d11 in review 3. I read `review3-d04.md` in its place. It says what a register entry is in the same words as the others.
  - Both registers, with the reviews `reviews/review-3-d04.md` and `review-3-d07.md`, including the "Under the later rules" sections that rv3-d07-004 refers to.
  - The titles and related entries of the other six registers.
  - The rules at the head of all nine decision files of reviews 1 and 2.
  - The decisions of d09 and d10 on their registers of review 3, which were pushed while I worked. Their rules on lines queued before review 2 (d09 rule 1, d10 rule 2) and on widenings (d09 rule 2, d10 rule 1) agree with my R-B and R-A. d10's rule 3 (a comparison standard is only a standard) agrees with how I decided Deut 1:30.
- **Reading each passage.** For each entry I read:
  - the passages in `plain.md`, and the matrix ranges, where a block's bounds mattered (Isa 29:15-16 against 29:17-21; Deut 1:29-33; Heb 3:1-6);
  - the study's record at the rows concerned;
  - the entry in the concept list (U0845, U0174 and others);
  - the queue lines.
- **The Greek Old Testament.** I read the Greek of Hos 11:1 in the CCAT Rahlfs text of the library («ἐξ Αἰγύπτου μετεκάλεσα τὰ τέκνα αὐτοῦ»).
- **Signatures.** No register entry concerns signatures, so rule 7 of decisions-review2-d07 was not applied. The review of U0040 notes the facts of John and Micah at nine signatures, but that is not a register entry, and no decision of mine rests on it.
- **Merges.** Both pushes met conflicts in the `queue.jsonl` files, where other analysts had appended at the same time. Every line from both sides was kept. Each file was checked, line by line, as valid JSON, and my lines were counted after the merge (42 lines in all).

## The hard entries

- **rv3-d07-003 (Unicode order).** This was the one where the rule itself had to be chosen. The spans are the same text, so the studies are not at fault. But d10 rule 9 ("exactly as the edition stands in the project's text") and the way the re-reading places a span both favour the edition's own code points. The correction costs a line and changes no word. I corrected by appended lines (R-F). Each corrected span was confirmed as it stands in `plain.md`.
- **rv3-d04-004 (U0174, Num 35).**
  - By its words, Num 35 is plainly the source of the Description, and the "Near it" clause plainly names U0119's distinction of intent.
  - Even so, the clause as worded sets "the manslayer without intent of Num 35" outside the concept, and only the director changes the list.
  - I held the five lines rather than let them stand, and made the recommendation to jim.
- **rv3-d04-002 (U0845).**
  - Luke 9:31-32 and 2 Pet 1:17 tell of the same event, but their words differ:
    - Luke says the glory was seen («εἶδον τὴν δόξαν αὐτοῦ»), which is the Description's first clause.
    - 2 Peter says the glory was received from the Father, with what was seen named «μεγαλειότητος». That is the mutual glorification, outside the hour and the death.
  - So each was judged by its own words. Luke stands; 2 Peter is held with Heb 5:5 and Heb 3:3.
- **rv3-d07-005 (Hos 11:1).**
  - The register's options were counted, or not counted. But the study's own handling of Hos 12:10 and 13:4 (D07) shows that test (a) is a test of the act named, not of a closed list of verbs. On that reading Hos 11:1 turns on whether «מִמִּצְרַיִם» is "out of Egypt" or "from Egypt on".
  - Hosea's own usage (12:10; 13:4) and 11:2 «קָרְאוּ לָהֶם» make the second a real reading. I held the line alike with D07, and handed the readings on (D12, H15).
  - Gen 48:21, by contrast, names neither Egypt nor the act of bringing out, so it fails on every reading.
- **rv3-d07-006 (test (b)).**
  - I first inclined to count Deut 1:30 with the other four passages.
  - On reading it again, «כְּכֹל אֲשֶׁר עָשָׂה אִתְּכֶם בְּמִצְרַיִם» is the standard of a comparison said of YHWH's fighting in the land. That is exactly the study's own class of passages set aside, and d10's rule 3 of review 3 states the same thing.
  - I set it apart and withdrew its line. The other four name the deed against Egypt as a whole, and stand.
- **rv3-d07-007 and -008 (psalms placed by a later text).**
  - These had to be decided alike. I took R-D: a later text places the words it gives.
  - For Ps 2 the psalm's own content ties 2:6 and 2:10 to 2:1-2, which Acts 4:25 gives to David.
  - 1 Chr 16 gives selections from three psalms, with no such tie for Ps 106:9.
  - So Ps 2 is placed (marked as later disclosure), and the rest of Ps 105 and 106 is not.
- **rv3-d07-013 (Ps 9).** The study said the count "stands on either reading" of D3. Read closely, the "for ever" of Ps 9:6-7 is said of the name and the ruins, in perfects of a past overthrow. The Description is met only on the reading that this is the end of the judged, so the line waits on D3.

## Things the caller should know

- The lines of U0412 (Ps.89.2a, Isa.54.9a, Isa.66.22a) fall under the same rule as rv3-d07-004 (R-B). They are not a register entry of mine, so I appended nothing for them.
- No tool or permission check refused an action.

**Prayer at the close.** I gave thanks for the work completed and prayed that any error in it be brought to light and corrected, in Jesus' name.
