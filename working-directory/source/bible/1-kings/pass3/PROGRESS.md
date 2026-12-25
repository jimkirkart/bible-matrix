# 1 Kings, Pass 3 progress

Branch `pass3-1-kings`. Clone at `/home/user/analysts/1-kings`. Analyst: claude-opus-5.5. Notes: `notes/2026-12-25-claude-opus-5.5.md`.
Helper (display only, outside the clone): `/home/user/analysts/1-kings-tools/heb.py A B [g]` prints the Hebrew of chapters A..B with the Pass 2 markers (g adds the gloss line).

- [x] Set-up, prayer at start
- [x] Step 1: reading notes (all 22 chapters read; synthesis written)
- [x] Step 2: earlier notes read (Pass 2 notes, matrix, NT Pass 3 links into 1 Kings); running-log.md written (22 entries)
- [x] Step 3: structure.jsonl (36), expressions.jsonl (76), concepts.jsonl (22), subjects.jsonl (317: book, 43 sections, 273 passages). No Pass 2 passage or section boundary found wrong.
- [x] Step 4: links.jsonl (230 records: direction basis, hold list of 35, 124 completed, 52 corrected, 9 removed, 43 added; all 192 outbound links accounted for; 28 Pass 2 links from earlier books into 1 Kings reversed or removed; 0 span failures)
- [x] Step 5: word-senses.jsonl (28 records: judged after reading the context, then compared with the abridged BDB library copy; open questions: אֲחֹרַנִּית 18.37, שִׂיג 18.27, members of עָצוּר וְעָזוּב, image of סְעִפִּים, וַיַּרְא 19.3 and the plurals of 11.33 as text questions; 0 span failures)
- [x] Step 6: synopses.jsonl (339 records: book, 43 sections, 22 chapters, 273 passages; each appended as Pass 3 v1 with the Pass 2 text kept as previous_version; every sentence checked to open with its subject; concepts named checked against concepts.jsonl)
- [x] Step 7: corrections.jsonl (6 records: 1 synopsis, 4 Pass 2 structures, 1 speaker field; link errors are in links.jsonl)
- [x] Prayer at close (in notes); final report sent

Helpers (outside the clone, display/locate only): `/home/user/analysts/1-kings-tools/parse_matrix.py` (matrix.md to matrix.json: passages, synopses, links), `/home/user/analysts/1-kings-tools/lxx.py CH:V ...` (prints Rahlfs 3 Kgdms verses from the CCAT library copy).

Step 4 generator: `/home/user/analysts/1-kings-tools/gen/links*.py` (serialisation and span checks; `locate.py` lists where a note's words occur at both ends).
