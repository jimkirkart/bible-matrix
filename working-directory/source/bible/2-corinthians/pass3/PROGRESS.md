# Pass 3 progress: 2 Corinthians (2Cor)

Analyst: pass3-2cor-claude (Claude Opus 5.5), session 01HfwHj4BumnbFN7CxF5Buta. Branch: pass3-2-corinthians. Started 2026-12-25.
Notes file: notes/2026-12-25-pass3-2cor-claude.md

## Steps of the method
- [x] Prayer at the start of the book (recorded in notes)
- [x] 1. Read the whole book in Greek; own notes (done; summary at end of step-1 notes)
- [x] 2. Read earlier notes; append to running-log.md (16 entries)
- [x] 3. Record structure (18), expressions (101: 79 expressions, 10 titles, 12 images), concepts (29), subjects (68 passages + 19 sections + book)
- [x] 4. Evaluate and make links: links.jsonl, 67 records (12 completed, 31 corrected, 23 added, 1 holds list of 34). All 77 matrix links accounted for. Running log entries 17-21 appended.
- [x] 5. Word senses: word-senses.jsonl, 46 records (35 judged, 11 open or partly open); generator /home/user/analysts/tools-2cor/gen/ws_gen.py; spans checked
- [x] 6. Synopses: synopses.jsonl, 88 records (68 passages, 19 sections, book), version pass3-v1; drafts and generator in /home/user/analysts/tools-2cor/gen/ (syn_p1.txt, syn_p2.txt, syn_s.txt, syn_gen.py)
- [x] 7. Corrections: corrections.jsonl, 5 records
- [x] Prayer at the close (recorded in notes); open questions listed in notes

## Working notes for resumption
- LXX wording checked from the library copy of CCAT Rahlfs (see notes addendum); helper script /home/user/analysts/tools-2cor/lxx.py (outside repo; prints verses only).
- Full matrix records for 2Cor extracted read-only from `git show origin/pass3:data/nt.js` to /tmp/nt2cor/2cor.json (68 passages, 77 outbound links).
- Direction rule applied: OT and 1-2 Thess earlier; Matt, Mark, John, Acts, 1-2 Tim, Titus, Rev later; 1 Cor judged earlier from the texts (2Cor 8.10, 9.2 ἀπὸ πέρυσι with 1Cor 16.1-3); Romans judged later from the texts (Rom 15.25-26 contribution made; 2Cor 8-9 in progress); Gal, Eph, Phil, Col, Phlm, Jas, 1Pet, Luke, Heb: direction not settled by the texts.

- Step 4 generator (serialises the written judgements only): /home/user/analysts/tools-2cor/gen/links_gen.py; span check /home/user/analysts/tools-2cor/checkspans.py (all spans found in the compact texts and in Rahlfs).
