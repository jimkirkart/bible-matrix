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
Step 3 finished: structure.jsonl, expressions.jsonl (expressions, images, titles), subjects.jsonl (all 262 passages, 46 sections, the book), concepts.jsonl (40 concepts built from work/concept-occ.jsonl by work/buildconcepts.py; definitions in work/concepts_def.py; completeness checked by work/concheck.py).
Next: step 4, links. Read prep/matrix.md link by link (724 outgoing links), far ends in the other books' text.md; LXX wording via work/lxx.py.

## Method of work (for resumption)
- Helpers: work/lk.py (location and span checking only) and work/writer.py; a scratch copy is in /home/user/analysts/luke-scratch/.
- Each chunk is a python file of record lists (STRUCT, EXPR, SUBJ, COCC, LINKS, SENSES, SYN, CORR), kept in /home/user/analysts/luke-scratch/cNN.py. `python3 writer.py cNN.py` checks every Luke Greek span against the edition and appends with ids.
- Concept occurrences are in work/concept-occ.jsonl (fields c, passage, ref, greek, basis, how).
