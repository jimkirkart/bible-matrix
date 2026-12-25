# Pass 3, 2 Kings (2Kgs): progress

Analyst: Pass 3 book analyst for 2 Kings (Claude), notes file `notes/2026-12-25-pass3-analyst.md`.
Branch: `pass3-2-kings`. Clone: `/home/user/analysts/2-kings`.
Brief: `working-directory/instructions/pass3/BRIEF-book-analyst.md`.

## Method steps

- [x] Opening prayer (stated in notes).
- [x] Step 1. Read the whole book in Hebrew (chs 1-25); own notes written (notes file, "Step 1", with design summary).
- [x] Step 2. Earlier notes read; running-log.md entries.
- [x] Step 3. structure (19), expressions (66), concepts (23), subjects (217: 194 passages, 22 sections, book), titles (22), images (18).
- [x] Step 4. links.jsonl (177 records: 1 hold of 127, 45 completed, 10 corrected, 12 removed, 109 added). Builder /tmp/p3w/lk.py + lk_add.py.
- [x] Step 5. word-senses.jsonl (43 records; builder /tmp/p3w/ws.py).
- [x] Step 6. synopses.jsonl (242: 194 passages, 22 sections, 25 chapters, book; sources /tmp/p3w/syn1-6.txt).
- [x] Step 7. corrections.jsonl (13 records; builder /tmp/p3w/cr.py).
- [x] Closing prayer (notes, "Close"); open questions listed with where citations would come from; final report delivered to the coordinator.

## Resume notes

- 194 Pass 2 passages (markers ▶ in prep/text.md).
- Order of writing: 2 Kings is no. 31 (561-538 BC). It overlaps Psalms, Judges, 1-2 Samuel, Ruth, Proverbs, Daniel, Jeremiah, Lamentations, 1 Kings, 1-2 Chronicles; for these the direction is judged from the texts. Earlier than 2 Kings without overlap: Genesis-Joshua, Job, Ecclesiastes, Song, Obadiah, Jonah, Amos, Hosea, Nahum, Micah, Isaiah, Joel, Habakkuk, Zephaniah, Ezekiel. Later: Haggai onward and the NT.
- Tools (location and wording checks only, not meaning): /tmp/p3tools (vl.py verse lookup; span.py pointed spans; qcheck.py checks every «…» Hebrew quotation exists in the text). If /tmp is lost, rebuild from prep/text.md files.
- Step 4 plan: 193 Pass 2 outbound links (215 '- **2Kgs' lines include 22 section lines). Decisions drafted in notes, 'Step 4 working'. Six intra-book links point forward (10.32a>L1, 11.17a>L0, 13.22a>L2, 16.3a>L1, 16.17a>L1, 24.8a>L0): remove; add reverses where missing (23.1a->11.17, 17.19a->13.23, 17.16a->16.3, 25.13a->16.17). Six links to 2 Chronicles are in the wrong direction (2 Chr testimony from 538, records Cyrus): remove.
