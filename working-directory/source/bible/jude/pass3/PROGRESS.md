# Jude, Pass 3 progress

Branch `pass3-jude`. Clone at `/home/user/analysts/jude`. Analyst: claude-opus-5.5. Notes: `notes/2026-12-25-claude-opus-5.5.md`.
Helper (display only, outside the clone): `/home/user/analysts/jude-tools/lxx.py PATTERN ch:v ...` prints Rahlfs verses from the CCAT files.
Sources added to the library: Charles 1912 (1 Enoch) and Charles 1897 (Assumption of Moses), both indexed.

- [x] Set-up, prayer at start
- [x] Step 1: reading notes
- [x] Step 2: earlier notes read; running log (20 entries)
- [x] Step 3: structure (15), expressions (22), concepts (14), subjects (18). Generators in /home/user/analysts/jude-tools/gen/ (records written by the analyst; scripts only serialise)
- [x] Step 4: links.jsonl (direction basis; holds list of 6; 25 existing links completed or corrected; 31 added). Far spans checked with /home/user/analysts/jude-tools/check_far.py
- [x] Step 5: word-senses.jsonl (28)
- [x] Step 6: synopses.jsonl (11 passages, 6 sections, chapter, book)
- [x] Step 7: corrections.jsonl (10)
- [x] Prayer at close (notes). Final report sent to the coordinator.

All steps done. To resume after a change: regenerate with the scripts in /home/user/analysts/jude-tools/gen/ (step3.py, step3b.py, step3c.py, step4.py, step5.py, step6.py), rerun check_spans.py and check_far.py, then commit.
