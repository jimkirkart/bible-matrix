# Notes of s-U0635 (concept study U0635: The angels who sinned, kept for judgment)

Analyst A18 (identifiers s-U0744, s-U0700, s-U0443, s-U0634, s-U0635, as `facts/analysts-of-the-concept-studies.md` lists them). Clone study-04, branch pass3. Date 2027-01-02.

## Prayer at the start

I prayed for a sober and faithful reading of what is written of the angels who sinned, and for restraint not to say more of them than the texts say.

## Why U0635 was taken up after U0634

U0635 was taken up after U0634 because U0634 (Judgment written of beforehand) contains U0635 (g08.E53), and U0635 belongs to U0634 (g08.E55). The U0634 study had just read Jude 5-7, 2 Pet 2:4 and 3:5-7 (the judgement kept), with 1 Enoch, Jubilees and T. Naph 3:5-4:1, which join the Watchers to the judgement written beforehand; that reading bears directly on U0635. The U0634 record named U0635 for that reason, and the coordinator assigned it to this clone as a study of its own (order of studies, line 263).

## Work done at the start of this study, before the study itself

- The rules of review 2 came in with the assignment (`/home/user/tools/studies/U0635.md`). Under them, the concept links queued by the U0634 study could not stand as written. Commit b88c1d3f ("s-U0635 (as s-U0634): hold lines for the U0634 concept links under the rules of review 2") appended 48 hold lines (analyst s-U0634, phase "concept study U0634"):
  - Jude.1.11a, held under S4: Jude 11 shows only U0620, which the list records as contained in U0634;
  - the 47 links outside Jude, held until the council decides U0634 H1 (the scope and the Books field), since they rest on widening the entry (d11 S5);
  - the three lines on 2 Pet 3:1-7 (2Pet.3.1a, 3.3a, 3.5a) were left to stand.
  - A dated correction was appended to U0634/record.md. Nothing already written was changed.
- The fact of Job in `facts/order-of-writing.json` was signed as s-U0635 after its basis was verified (commit c9422018, signed 08:53 UTC; pulled before and pushed at once): Job 1:1; 19:23; Ezek 14:14; 1 Kgs 6:1 (WLC); Bava Batra 14b (library) «מֹשֶׁה כָּתַב סִפְרוֹ וּפָרָשַׁת בִּלְעָם וְאִיּוֹב». Before signing, Job had nine distinct analysts and none from A18 (sigcount.py). The file's lack of a trailing newline was kept.
- The facts of the other books used were not signed: Genesis, Psalms, Proverbs, Isaiah, Daniel, Ezekiel, Luke, 1 Corinthians have ten distinct analysts; Jude, 2 Peter, 1 Peter, Matthew, Revelation and 1 Timothy were signed by A18 under earlier names.

## Instructions read in full for this study

- `/home/user/tools/studies/U0635.md`, with the source hierarchy and the points from the reviews, including the rules of review 2.
- `instructions/pass3/BRIEF-concept-study.md`, `instructions/pass3/pass-3-instructions.md`, `instructions/pass3/specification-of-meaning.md`.
- `council/register/decisions-review1-*.md` and `decisions-review2-*.md`.
- `facts/order-of-writing.md` (the entries of the books used) and `facts/order-of-writing.json`.
- The entry at 217.4.1.9.4 of `research/pass3/council/concept-list.md`, its merged records Jude.P3.concept.10 and 2Pet.P3.concept.22, and the entries of U0634, U0637, U0654, U0541, U0217 and the ministering spirits (d10, question 39).
- Book records: Jude.P3.ref.11, sense.4, sense.5, sense.32, obs.10, reading.3, H-Jude-05; H-2Pet-01, H-2Pet-09; H-1Pet-05; Isa.P3.R15; Gen.P3.H.004, ref.09, link.02; Ps.P3.CON15, Ps.P3.H06; the U0541 record (P070, P123, H6).

## How the passages were found (scripts in /home/user/scratch/study-04/, locating only)

- u744/grlem.py over the SBLGNT macula data: the lemmas ταρταρόω, ζόφος, σειρά, σιρός (5 verses: Heb 12:18; 2 Pet 2:4, 17; Jude 6, 13); ἄγγελος (171 verses, u635/angelos.txt) crossed with τηρέω, δεσμός, δέω, φυλακή, ἄβυσσος, κρίνω, κρίσις, ἁμαρτάνω, φείδομαι, ἅλυσις, σκότος (457 verses, u635/custody.txt): 14 verses (1 Cor 6:3; 2 Pet 2:4, 11; Acts 5:19; 12:7, 10; Jude 6; Rev 1:1; 9:1, 11, 14; 16:5; 20:1; 22:6).
- u700/hsn.py over the macula-hebrew data for מַלְאָךְ (4397) with a word of binding, pit or prison (631, 953, 4525, 3608, 6115): one verse, 2 Kgs 17:4 (messengers; not bearing). The Old Testament passages of the record were taken from the entry's open matters, H-1Pet-05 (Gen 6; Ps 82; Isa 24:21-22), the Isaiah, Genesis and Psalms records, and the Rahlfs uses of τάρταρος (Job 40:20; 41:24; Prov 30:16).
- pid.py for the matrix passage of each verse; lk.py for the matrix links, `links.jsonl` records (every form) and queue lines of each passage: u635/lk.txt.
- Texts printed with u744/pv.py (plain.md) and u744/lxx.py (Rahlfs): u635/texts.txt. The SBLGNT apparatus was read for Jude 6-13, 2 Pet 2:4-17, 1 Pet 3:19-20 and Matt 25:41; the macula data for the Qere of Job 15:15.
- Outside texts: Charles 1912 (1 Enoch 10:4, 10:12, 12:4, 14:5 note, 20:2), the Jubilees of the apocrypha branch (5:1-10; 10:5-11), Charles 1908 (T. Naph 3:4-5), Josephus Ant. 1.73 (Whiston), Philo Quod Deus 1 (First1KGreek), Onkelos Gen 6:2, 4, Justin Dial. 79 (ANF), Swete Gen 6:2, 4. Not held and not read: Heiser, Hesiod, Augustine Letter 164, Selwyn, Dalton (citation needed).

## Table of the tests (T1 angels named as having sinned or not kept their place; T2 their custody now; T3 for a judgement to come, or set as an example)

| Passage | Matrix | T1 | T2 | T3 | Result |
|---|---|---|---|---|---|
| Jude 6-7 | Jude.1.5a | yes | yes | yes | counted (P1), held by merged record |
| 2 Pet 2:4, 9 | 2Pet.2.4b | yes | yes | yes | counted (P2), held by merged record |
| Isa 24:21-22 | Isa.24.21a | open reading | yes | yes | held (H3) |
| 1 Pet 3:19-20 | 1Pet.3.18a | open reading | yes | not in words | held (H2) |
| Gen 6:1-4 | Gen.6.1a | open reading | no | no | not counted (excluded) |
| Job 4:18; 15:15 | Job.4.17a; Job.15.14a | in part | no | no | not counted |
| Ps 82 | Ps.82.5a | open reading | no | yes | not counted |
| Matt 25:41 | Matt.25.31b | by implication | no | yes | not counted (H4) |
| Rev 12:7-9 | Rev.12.7a | by implication | no | no | not counted (H4) |
| Rev 9:14-15 | Rev.9.13a | no | yes | no | not counted (H4) |
| 1 Cor 6:3 | 1Cor.6.1a | no | no | yes | not counted (H4) |
| Jude 13; 2 Pet 2:17 | Jude.1.12a; 2Pet.2.17a | no (the ungodly) | yes | yes | not counted (U0637) |
| Isa 14:12-15; Ezek 28:12-16 | Isa.14.12a; Ezek.28.11b | no (a king) | no | no | not counted |
| Jude 9; Luke 10:18; Rev 20; 1 Tim 3:6 | | the devil | | | excluded |
| 2 Pet 2:10-11 | 2Pet.2.4b | excluded | | | excluded |

## Checks before the queue lines were appended

- heb_fix.py on the record, handed-on.jsonl and the preview; u634/qchk2.py (quotes with the sigla against plain.md) and bchk.py (Greek against Rahlfs and SBLGNT): every quote not found was of an outside text, of Rahlfs in the Swete form, of the entry's own wording, or of the apparatus.
- No word mixes Latin and Greek or Hebrew letters.
- Each queue file ended with a newline and had no line of this study; 9 lines appended once in 8 books; the diff has insertions only; every queue file parses.

## Prayer at the close

I prayed in thanks for the work given, and that what was left open here may be judged rightly by those who take it up.

## Note after the closing prayer (2027-01-02)

The pull before the push brought the decisions of d07 (`council/register/decisions-review2-d07.md`, commit 81860f93). The record was read again against them and a dated note was appended to it (rules 3, 5, 6 and 7). No count changed, and no queue line was changed. The U0634 hold lines of b88c1d3f were read against rule 5. They hold the links outside Jude because the U0634 Description names Jude's reminder, which those passages do not meet as the list states it, and that agrees with rule 5. During the rebase, six queue files (1-corinthians, 1-peter, 2-peter, genesis, isaiah, matthew) conflicted with lines appended upstream. Every line from both sides was kept, and the diff against upstream shows insertions only.
