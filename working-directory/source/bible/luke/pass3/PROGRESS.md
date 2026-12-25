# Luke, Pass 3: progress

Analyst: Claude (Opus 5.5), session_01HfwHj4BumnbFN7CxF5Buta. Branch: pass3-luke. Begun 2026-12-25.
Notes file: notes/2026-12-25-claude-opus-5.5.md. Reading copy (Greek lines only, made by script for location): /home/user/analysts/luke-scratch/greek.txt (lines given below refer to it).

## Steps of the method
- [x] 0. Set-up; prayer at the start of the book (recorded in the notes)
- [x] 1. Read the whole book in Greek, notes as I read (finished 2026-12-25; summary at the end of step 1 in the notes)
- [x] 2. Read the earlier notes (pass2/work/notes.md); append disagreements to running-log.md (17 entries)
- [x] 3. Record structure, expressions, concepts, subjects
- [ ] 4. Evaluate the existing links (Luke as later text) and add missing links
- [ ] 5. Word senses on which links, expressions and concepts rest
- [ ] 6. Synopses (passages, sections, chapters, book)
- [ ] 7. Corrections to other fields of the matrix
- [ ] Prayer at the close; final message

## Current position
Step 4 in progress. All 724 existing links judged (work/holds.json "done" = 724): chunks lk01 (Acts, John, epistles, apocrypha), lk_syn (312 Matthew/Mark), lk02 (internal and OT, chapters 1-24). links.jsonl holds the corrected, completed and removed links (162 records); the links that hold are listed in holds.json ("holds", "holds_direction_undetermined") with notes ("hold_notes", mostly the Rahlfs LXX check of Pass 2's Greek wording).
Next: group E missing links (candidates in the Step 4 method), then one holds record in links.jsonl built from holds.json, then step 5.
Chunk files must not use the names SYN, SENSES, CORR, STRUCT, EXPR, SUBJ, COCC for anything but records (writer reads them).
Helpers added: work/chunk.py (runs writer, then records holds/done), work/lxxnotes.py and work/farnotes.py (wording checks of Greek and Hebrew quoted in Pass 2 notes).

## Method of work (for resumption)
- Helpers: work/lk.py (location and span checking only) and work/writer.py; a scratch copy is in /home/user/analysts/luke-scratch/.
- Each chunk is a python file of record lists (STRUCT, EXPR, SUBJ, COCC, LINKS, SENSES, SYN, CORR), kept in /home/user/analysts/luke-scratch/cNN.py. `python3 writer.py cNN.py` checks every Luke Greek span against the edition and appends with ids.
- Concept occurrences are in work/concept-occ.jsonl (fields c, passage, ref, greek, basis, how).

## Step 4 method (for resumption)
- work/links_extract.py writes scratch links.json (724 outgoing links from prep/matrix.md). work/spancheck.py checks each note's spans at both ends against the editions (location only).
- Order of writing (working-directory/facts/order-of-writing.json): Luke 30–64; Acts 62–64 and names Luke as its first account (Acts 1.1), so Luke→Acts links point the wrong way; Mark 60–?, Matt 60–68, John 60–117, 1Pet 30–68, 1Thess 50–51 overlap with Luke, and the texts give no basis for direction: such links are judged for substance and listed with "direction not determined from the texts". Apocrypha (Sir, Wis, 4Macc) kept as apocrypha links; 1 Enoch is not in the corpus.
- Groups: A parallel accounts and sayings with Matt/Mark/John; B internal Luke→Luke; C Luke→Acts; D Luke→OT and apocrypha; E missing links.
- Output: links.jsonl, one record per completed/corrected/removed/added link, and one record listing the links that hold.
