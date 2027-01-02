# Notes of s-U0637 (concept study U0637: Darkness kept for ever)

Analyst A18 (identifiers s-U0744, s-U0700, s-U0443, s-U0634, s-U0635, s-U0637, as `facts/analysts-of-the-concept-studies.md` lists them). Clone study-04, branch pass3. Date 2027-01-02.

## Prayer at the start

I prayed for a reading of this hard word about the darkness kept for the ungodly that is faithful to the text, sober and without relish, and for care not to make it say more or less than it says.

## Why U0637 was taken up after U0635

U0637 was taken up after U0635 because the entry of U0637 names the custody of the angels (Jude 6) as one end of its own join. The two are joined by ζόφος and τηρέω (Jude 13 with 6; 2 Pet 2:17 with 2:4). The U0635 study had just read those four verses, their apparatus and their matrix links, and the outside texts of the angels bound in darkness (1 Enoch 10; 18; 21; Jubilees 5; T. Naph 3). That reading bears directly on U0637. The U0635 record named U0637 for that reason, and the coordinator assigned it to this clone as a study of its own (order of studies, item 113).

## Instructions read for this study

- `/home/user/tools/studies/U0637.md` in full, with the source hierarchy and the points from the reviews.
- `instructions/pass3/BRIEF-concept-study.md`, `pass-3-instructions.md` and `specification-of-meaning.md`. Their last change is 3e7ee0ec, and they were read in full for the earlier studies of this analyst in this session; unchanged since.
- `council/register/decisions-review1-*.md` and `decisions-review2-*.md`, with the rules of d07 (commit 81860f93), read for U0635.
- `facts/order-of-writing.md` (the entries of the books used) and `facts/order-of-writing.json`.
- The entry at 217.4.1.10 of `concept-list.md`, its merged record Jude.P3.concept.17, and the entries of U0217 (with its record, items 17 and the "Contains" finding), U0612, U0635, U0701.
- Book records: Jude.P3.sense.1, sense.6, sense.16, links.hold, links.parallels, link.a4, a5; 2Pet.P3.concept.21, expr.37, image.12, link.32, struct.11, H-2Pet-01; the Job synopses of Job.15.20a, 15.27a, 20.24a and Job.P3.concept.13.

## Signature in the reference of facts

- 1 Samuel (used for 1 Sam 2:9): nine distinct analysts and none from A18 (sigcount.py). Verified: 1 Chr 29:29; 1 Sam 10:25; 27:6; 25:1 (WLC); Bava Batra 14b-15a (library). Signed as s-U0637 at 09:11 UTC. Commit d13ac9b0: pulled before, pushed at once.
- The file now ends with a newline, as left by commit 1747cd4b (s-U0061). That ending was kept, and the format check (json.dumps(indent=1, ensure_ascii=False) plus the file's own ending) passed before writing.
- Not signed: Job, Jude, 2 Peter, Nahum, Hosea, Lamentations, Matthew and Revelation were signed by A18 under earlier names. Psalms, Proverbs, Isaiah, Jeremiah, Daniel and Hebrews have ten distinct analysts.

## How the passages were found (scripts in /home/user/scratch/study-04/, locating only)

- The passages of the U0635 study (u635/texts.txt, u635/angelos.txt, u635/custody.txt), with grlem.py for ζόφος, σειρά, σιρός, ταρταρόω (5 verses).
- The Hebrew passages of the wicked man's darkness, found through the Job record's concept Job.P3.concept.13 (15:20-35; 18:5-21; 20:4-29), and the verses where darkness or gloom (חֹשֶׁךְ, אֲפֵלָה, חֲשֵׁכָה) is the end of the wicked or of enemies. These were found by reading Job 15, 18, 20, 21 and 38, Ps 35, 49 and 107, 1 Sam 2, Prov 4 and 20, Isa 8, Jer 23, Lam 3, Nah 1 and Dan 12 in plain.md.
- The outer darkness in Matthew (8:12; 22:13; 25:30), Heb 12:18 and Rev 16:10.
- pid.py and lk.py for each passage: u637/lk.txt. Texts: u637/texts.txt (pv.py), and Rahlfs through lxx.py. The macula data for the Qere of Job 15:22, 1 Sam 2:9 and Prov 20:20.
- Outside texts: Charles 1912 (1 En 10:4; 18:15; 21:6, 10, Greek with the note on 18:15); the branch's 1 Enoch (10:5; 21:10; 46:6; 63:6; 88:1; 103:8; 108:14), Wisdom (17:2, 21; 18:4) and Tobit (14:10); Josephus War 2.155 (Whiston, library 2850). The library's BDB XML gave no entry for Job 20:26 or 15:22. No Targum of Job or father on Jude 13 is in the library (citation needed).

## Table of the tests (T1 the ungodly or those judged with them; T2 darkness or gloom as their end; T3 that darkness kept, laid up or made ready; and, outside Jude, "for ever" and the angels' gloom)

| Passage | Matrix | T1 | T2 | T3 | Result |
|---|---|---|---|---|---|
| Jude 13 with 6 | Jude.1.12a; Jude.1.5a | yes | yes | yes, for ever | counted (P1), merged record |
| 2 Pet 2:17 with 2:4 | 2Pet.2.17a | yes | yes | yes; "for ever" only RP | held, link held (H1) |
| Job 20:26-29 | Job.20.24a | yes | yes | open reading | held (H2) |
| Job 15:20-23, 30 | Job.15.20a; Job.15.27a | yes | yes | open reading | held (H2) |
| Job 18:18; 21:30; 38:15 | | yes | 18:18, 38:15 | no | set apart |
| Ps 49:20 | Ps.49.17a | yes | no light, for ever | no | set apart |
| Ps 107:10-11 | Ps.107.10a | rebels | yes | no (released) | set apart |
| Ps 35:6; 1 Sam 2:9; Prov 4:19; 20:20; Isa 8:22; Nah 1:8; Jer 23:12 | | yes | yes | no | set apart |
| Lam 3:6 | Lam.3.4a | no | yes | no | set apart |
| Dan 12:3; Hos 9:17; Heb 12:18 | | | | | word or contrary image only |
| Matt 8:12; 22:13; 25:30 | | yes | yes | no | set apart (H4) |
| Rev 16:10 | Rev.16.10a | yes | yes | no | set apart |
| Jude 7 | Jude.1.5a | | fire | | excluded |

## Checks before the queue lines were appended

- heb_fix.py on the record, handed-on.jsonl and the preview. Then u634/qchk2.py and bchk.py. Every quote not found in plain.md was of Rahlfs (which bchk finds), of an outside text, or of the apparatus. One quote of a record's span without the sigla was replaced by the printed form with its mark.
- No word mixes Latin and Greek or Hebrew letters.
- Each queue file ended with a newline and had no line of this study. 7 lines were appended once in 5 books. The diff has insertions only, and every queue file parses.

## Prayer at the close

I prayed in thanks, and for those who will weigh what is left open here, that they may judge it truly and with mercy in their own hearts.
