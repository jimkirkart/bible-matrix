# Luke, Pass 3: progress

Analyst: Claude (Opus 5.5), session_01HfwHj4BumnbFN7CxF5Buta. Branch: pass3-luke. Begun 2026-12-25.
Notes file: notes/2026-12-25-claude-opus-5.5.md. Reading copy (Greek lines only, made by script for location): /home/user/analysts/luke-scratch/greek.txt (lines given below refer to it).

## Steps of the method
- [x] 0. Set-up; prayer at the start of the book (recorded in the notes)
- [x] 1. Read the whole book in Greek, notes as I read (finished 2026-12-25; summary at the end of step 1 in the notes)
- [x] 2. Read the earlier notes (pass2/work/notes.md); append disagreements to running-log.md (17 entries)
- [ ] 3. Record structure, expressions, concepts, subjects
- [ ] 4. Evaluate the existing links (Luke as later text) and add missing links
- [ ] 5. Word senses on which links, expressions and concepts rest
- [ ] 6. Synopses (passages, sections, chapters, book)
- [ ] 7. Corrections to other fields of the matrix
- [ ] Prayer at the close; final message

## Current position
Step 3, recording chapter by chapter from my notes. Done: book-level structure; chapters 1–17 (structure, expressions, subjects, concept occurrences). Chunk files c01–c08 (scratch; c08 copied to work/).
Next: 18.1–19.48 (notes lines 279–309), then 20–21 (310–337), 22 (338–365), 23–24 (366–398).
At the end of step 3: build concepts.jsonl from work/concept-occ.jsonl (registry work/concepts-registry.json), and add title records.

## Method of work (for resumption)
- Helpers: work/lk.py (location and span checking only) and work/writer.py; a scratch copy is in /home/user/analysts/luke-scratch/.
- Each chunk is a python file of record lists (STRUCT, EXPR, SUBJ, COCC, LINKS, SENSES, SYN, CORR), kept in /home/user/analysts/luke-scratch/cNN.py. `python3 writer.py cNN.py` checks every Luke Greek span against the edition and appends with ids.
- Concept occurrences are in work/concept-occ.jsonl (fields c, passage, ref, greek, basis, how).
