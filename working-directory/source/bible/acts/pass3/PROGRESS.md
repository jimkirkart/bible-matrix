# Pass 3 progress: Acts

Analyst: claude-opus-5.5 (book analyst, Acts), run of 2026-12-25. Branch: pass3-acts.
Notes file: pass3/notes/2026-12-25-claude-opus-acts.md

## Done
- Set-up: sparse clone at /home/user/analysts/acts, branch pass3-acts created from pass3.
- Brief, body brief, Pass 3 instructions, specification of meaning, order of writing read.
- Opening prayer made (recorded in notes).
- Step 1: Acts 1-28 read in full in Greek; notes and design synthesis written.
- Step 2: pass2/work/notes.md read in full; running-log.md entries 1-28 written.
- Step 3 (book level): structure.jsonl written (12 records). No Pass 2 passage or section boundary was found wrong (see notes).

## Plan for steps 3-7 (and why)
The book has 322 passages and 477 outgoing links. My step-1 notes are about 300 KB. Reading the notes and the matrix twice for each step would not fit the working memory of one session. So steps 3 (subjects, expressions, concepts), 4 (links), 5 (word senses), 6 (passage synopses) and 7 (corrections) are done together, one chapter at a time. Each chapter is read once in the matrix and once in my notes. Every record is appended to its own file, and the work is committed and pushed after each chapter. Expressions and concepts that span the book are gathered in the notes ("Pass 3 working list") and written at the end, with every occurrence found. The section and book subjects and synopses are written after the passages.

## Chapter loop (steps 3-7 per chapter): chapters finished
- Chapters 1-28

## Still to do after the loop
- REWRITE OF PASSAGE SYNOPSES (found at the end of the loop): the passage synopses written in the loop ("Pass 3 (1)") open with a long English rendering of the passage whose wording follows a modern copyrighted English translation almost word for word, and they dwell on the narrative. Each passage gets a new version "Pass 3 (2)" in my own words, short, subject-first, stating what the unit shows of God and of man. The (1) records are withdrawn before merge (they cannot be published), and the withdrawal is logged in running-log.md. Done: all 322 passages, chapters 1-28. Work chapter by chapter; after each, commit and record here.
- expressions.jsonl and concepts.jsonl (book-wide, from the working list)
- subjects and synopses for the sections (Acts.S1-S7.5) and the book
- the holds list in links.jsonl (one record)
- closing prayer; final report

## To resume
Read this file, then the last chapter's records (grep the passage ids in links.jsonl and subjects.jsonl). Continue with the next chapter: matrix.md section "### Acts.<ch>." and the notes section "### Acts <ch>". Helper (location only): /tmp/actsw/far.py "Book c.v-c.v; ..." prints the verses with their passage ids. If /tmp is gone, rewrite it.

## Clean-up to do at the end (mechanical, by script)
- links.jsonl: rename the key "from_" to "from" in every record.
- links.jsonl: fill "passage" in "to" where only "ref" is given (location only, from the far book's text.md markers).
- Validate every jsonl line parses.
