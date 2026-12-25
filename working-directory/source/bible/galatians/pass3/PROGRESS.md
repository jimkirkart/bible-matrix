# Pass 3 progress: Galatians (Gal)

Analyst: pass3-gal-analyst (Claude), began 2026-12-25. Branch: pass3-galatians. Clone: /home/user/analysts/galatians.

## Step of the method

- [x] Set-up: clone, branch pass3-galatians.
- [x] Opening prayer (recorded in notes).
- [x] Step 1: whole book read in Greek from pass3/prep/text.md; notes written in notes/2026-12-25-pass3-gal-analyst.md (section "Step 1").
- [x] Step 2: earlier notes read (pass2/work/notes.md); 11 running-log entries appended.
- [x] Step 3: structure.jsonl (31), expressions.jsonl (51), concepts.jsonl (27), subjects.jsonl (81: 54 passages, 26 sections, book).
- [x] Step 4: links.jsonl (77 records: 1 list of 45 links that hold; 6 completed; 18 corrected; 16 removed, 10 as wrong-direction duplicates of inbound links, 5 wrong-direction carried to the later book, 1 false; 36 added, of which 1 is in the Apocrypha category). Far-end notes appended to the notes file (section "Step 4").
- [x] Step 5: word-senses.jsonl (45 records; 8 wholly undecided, 7 more with a part left open or an alternative not excluded, the rest decided, each with its reason; custom and period usage marked citation needed where they arise). links.jsonl ids prefixed Gal.P3.LK to match the other records.
- [x] Step 6: synopses.jsonl (87: 54 passages, 26 sections, 6 chapters, book), each Pass 3 version 1, to be appended to the unit logs.
- [x] Step 7: corrections.jsonl (22 records).
- [x] Closing prayer recorded in the notes; final commit.

## Resume notes

(Updated at each step.)

- Scratch tools (outside the repo, not committed): /home/user/gal-tools (sw.sh Swete verse lookup; he.sh compact-text verse lookup; pid.sh passage-id lookup; gen/*.py serialise the records written by reading; gal.json full Gal records from data/nt.js). If lost, records already committed are the source of truth.
- Septuagint text used: /home/user/bible-matrix/working-directory/sources/texts/morphgnt-and-swete/swete (Swete, CC BY-SA 4.0), read-only.
- Step 4 generator: /home/user/gal-tools/gen/links.py (serialises the judgements; every one of the 84 existing outbound links is accounted for exactly once, checked by script).
- Step 5 generator: /home/user/gal-tools/gen/wordsenses.py.
- Step 6 generator: /home/user/gal-tools/gen/synopses.py.
- Step 7 generator: /home/user/gal-tools/gen/corrections.py.
- All steps done. Not done: signing the order-of-writing fact (outside the book folder; not independently verified). Wrong-direction links carried to the later books: Acts.9.19b (from Gal 1:23), Acts.11.1a, Acts.7.51a, Mark.14.32b, Acts.15.10a.
