# Pass 3 progress: Deuteronomy (Deut)

Analyst: Claude (Opus 5.5), session_01HfwHj4BumnbFN7CxF5Buta. Branch: pass3-deuteronomy. Clone: /home/user/analysts/deuteronomy. Notes: notes/2026-12-25-claude.md.

## Steps of the method

- [x] Set-up: sparse clone, branch pass3-deuteronomy created from pass3 and pushed.
- [x] Opening prayer (recorded in notes).
- [x] 1. Read the whole book first (own notes)
- [x] 2. Read the earlier notes; append to running-log.md (entries 1-15)
- [x] 3. Record structure, expressions, concepts, subjects (structure.jsonl 18; expressions.jsonl 88; concepts.jsonl 35; subjects.jsonl 339 = 288 passages + 51 sections)
- [x] 4. Evaluate and make the links (links.jsonl: hold 1 record listing 88 links; completed 210; corrected 83; removed 17; added 27)
- [ ] 5. Word senses
- [ ] 6. Synopses
- [ ] 7. Corrections
- [ ] Closing prayer; final commit and push

## Where I am

Step 4 done: all 398 matrix links decided; spans checked by script (NFC) against text.md and the edition TSV.
Step 3 done: every span checked by script against text.md and the edition TSV (0 failures). Expression 'elsewhere' lists come from exact consonantal phrase search of the compact texts or from verses read there; where nothing was searched the record says so. The passage and section synopses were drafted together with the subjects during step 3 (data files d01-d12); they are emitted as synopses.jsonl in step 6.
Builder and data files are outside the repo at /home/user/analysts/deut-scratch/tools (s3build.py, run3.py) and /home/user/analysts/deut-scratch/s3 (d01-d15). Next: step 5 (word senses).
