# 2 Timothy, Pass 3: progress

Analyst: pass3 book analyst (Claude), run of 2026-12-25. Branch `pass3-2-timothy`. Clone at `/home/user/analysts/2-timothy`.
Notes file: `pass3/notes/2026-12-25-pass3-analyst.md`.

## Steps of the method

- [x] Set-up: clone, branch created from pass3. Brief, Pass 3 instructions, specification of meaning and order of writing read.
- [x] Prayer at the start of the book (recorded in notes).
- [x] Step 1: read the whole book, own notes written
- [x] Step 2: earlier notes read; running log appended (17 entries)
- [x] Step 3: structure (26), expressions (46), concepts (24), subjects (37) recorded
- [x] Step 4: links evaluated and added (links.jsonl, 60 records: 27 corrections or completions of existing links (14 corrected, 13 completed), 1 removal (merge), 1 mark (deuterocanon), 27 new links, 1 note of an unreadable far end, plus records for links that hold (41), inbound links (28) and the direction basis)
- [x] Step 5: word senses (word-senses.jsonl, 34 records: 25 judged, 2 favoured, 7 open)
- [x] Step 6: synopses (synopses.jsonl, 37 new versions: book, 8 sections, 28 passages; Pass 2 versions untouched)
- [x] Step 7: corrections (corrections.jsonl, 15 records)
- [x] Prayer at the close (recorded in notes); final commit and push

## Resume notes

(none yet)
- Step 2 done 2026-12-25. Scratch copy of the 2Tim matrix records (read-only extract from /home/user/bible-matrix data/nt.js via git show) is at /tmp/2tim/2tim.json; regenerate with `git -C /home/user/bible-matrix show HEAD:data/nt.js` if lost. Verse lookup helper /tmp/2tim/v.sh (prints verse + gloss from other books' compact texts).
- No Septuagint text is available (not in the source library; Pass 2 editions gone from the mount): every claim about Greek OT wording is marked citation needed.
- Step 3 records are generated from build scripts kept in /tmp/2tim/build/*.py (content is the analyst's; scripts only serialise). If /tmp is lost, the jsonl files in pass3/ are the record; edit them directly.

- Step 4 done 2026-12-25. links.jsonl built by /tmp/2tim/build/links.py; spans checked by check.py (174 spans, 0 bad); far passage ids checked against matrix.md headings. Running log entries 18-20 added.
- Step 5 done 2026-12-25. word-senses.jsonl built by /tmp/2tim/build/senses.py; 46 spans checked, 0 bad; every restsOn id resolves.
- Step 6 done 2026-12-25. synopses.jsonl built by /tmp/2tim/build/synopses.py.
- Step 7 done 2026-12-25; book complete. synopses.jsonl log notes corrected (Pass 2 section and book synopses exist in matrix.md).
