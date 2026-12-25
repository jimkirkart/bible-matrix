# John, Pass 3: progress

Analyst: Claude (Opus 5.5), session_01HfwHj4BumnbFN7CxF5Buta. Branch: pass3-john. Started 2026-12-25.
Notes file: notes/2026-12-25-claude-opus-5.5.md

## Method steps
- [x] Set-up: clone, branch pass3-john, brief, Pass 3 instructions, specification of meaning, order of writing read.
- [x] Opening prayer (recorded in notes).
- [x] Step 1: read the whole book in Greek, notes written as read (by chapter; see below).
- [x] Step 2: read earlier notes (pass2/work/notes.md; pass3/notes none before this run), append running-log.md.
- [x] Step 3: structure (32), expressions/titles/images (105), concepts (38), subjects (352 units: book, Pass 2 sections, one proposed section, 297 passages). Greek spans checked against the edition by script; LXX far ends read from the CCAT Rahlfs text in the source library (converted from betacode to Greek in /tmp, outside the repo).
- [x] Step 4: all 474 matrix links read at both ends, chapter by chapter (links.jsonl: 201 records + 1 hold list). 280 hold; 172 corrected (118 of them direction undetermined: Matthew, Mark, Luke, 3 John overlap John in the order of writing; 54 others: 23 retyped to explicit citation where the text says it is written / scripture said / fulfilled, 11 'formula' links retyped, LXX misquotations in notes corrected, far passages added to 'to' where the quoted verse lay outside the target); 17 completed (far spans or unchecked Greek supplied); 5 removed (two duplicates, one resting on a place name only, one to 1 Maccabees which is outside the project's books, one internal link between two citations of the same psalm); 7 added (Job 31:8, Isa 49:3, Ps 69:5, Ps 35:19, Gen 41:55, Isa 43:13, Deut 30:3). Generator scripts in /tmp/johnwork/gen/lk (outside the repo).
- [x] Step 5: word-senses.jsonl (45 records: 32 decided from the context of the book, 13 left undecided, most marked citation needed for the lexicons BDAG / LSJ).
- [x] Step 6: synopses.jsonl (372 records: 297 passages, 53 Pass 2 sections, 21 chapters, the book). Each states what the unit discloses of God and of man; Scripture relations named only where links.jsonl records them. Pass 2 synopses remain in the matrix as the earlier versions. Generator dicts in /tmp/johnwork/gen/syn (outside the repo).
- [x] Step 7: corrections.jsonl (6 records: two claims, one claim gloss, three addressee errors covering 20 passages). Speaker, addressee and claim of all 297 passages tested against the text.
- [x] Closing prayer (recorded in notes); final report to the coordinator.

## Step 1 reading position
Chapters read: 1-21 all read in Greek; notes and step-1 synthesis written. STEP 1 COMPLETE.

## Tools (outside the repository, /tmp/johnwork)
verses.py (span check), find.py / kw.py (locate words), pmap.py (verse to passage), far.py (far-end wording: compact texts and LXX), beta.py (CCAT betacode to Greek). Used only to locate words and check wording.
