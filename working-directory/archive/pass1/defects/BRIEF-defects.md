# Source-defect resolution: deuterocanon, 1 Enoch, Jubilees, 2 Esdras

You are an analyst. The matrix displays, for each verse, an original-language text and an English text. For the deuterocanon these come from digitized editions that are known to contain digitization defects: Swete's Septuagint (an OCR-derived transcription), the KJV Apocrypha and Brenton's English, and Charles's English of 1 Enoch and Jubilees. Your task is to read EVERY verse of your batch, one at a time, find each digitization defect, and resolve it against a second witness. Do not sample or skip, and make no judgement by script: scripts may only load data, display it and write your output.

## What counts as a defect (and what does not)
A defect is an error of transmission in the digital file, not a reading of the edition:
- misprints and OCR errors: impossible or non-existent word forms, letters confused (e.g. πταῖδας for παῖδας, Γρύφαων for Τρύφων), broken accents or breathings that change the word, stray characters, words run together or split;
- verse-labelling faults: a verse carrying the wrong number, text standing under a neighbouring key, labels such as "4.1a1";
- joined, split, duplicated or missing verses; text from one verse displaced into another;
- English that is missing, belongs to another verse, is truncated, or is corrupted (e.g. "the son of And he spake unto the" inside a genealogy);
- English that translates a different Greek reading from the one displayed, where the cause is misalignment rather than a different edition.
Genuine differences between Swete's text and Brenton's (different manuscripts, Old Greek against Theodotion, different spellings that are real forms) are NOT defects; they are textual variants and are left alone. When unsure whether a form is a misprint or a real variant, record it as "left uncertain, reason stated" and do not change the text.

## Input
- Your batch: `/mnt/project-files/matrix/defects/batches/dNN.json` (`books`: list of {book, keys}).
- The held texts: `/home/user/build/data/text/<Book>.json`, key "c.v" -> [original, English]. For 1En, 2Esd and Jub only English is held, in slot 0.
- Second witnesses (tab-separated, key "BOOK c:v" in the eBible reference system; search by content where numbering differs):
  - Brenton's Greek and Brenton's English: `/mnt/project-files/matrix/src/variants/lxx_brenton.tsv` (key, Greek, English). Codes TOB JDT ESG WIS SIR BAR LJE S3Y SUS BEL 1MA 2MA 3MA 4MA 1ES MAN PS2. Known gaps: no Song of the Three (S3Y), parts of Sirach after 30:25.
  - World English Bible (Updated) English, including 2 Esdras: `/mnt/project-files/matrix/src/variants/web_english.tsv` (key, English); code 2ES for 2 Esdras.
  - For 1 Enoch and Jubilees no second witness is held. Correct only what the held English itself shows to be corrupt (broken sentences, duplicated or displaced lines, OCR garbage), and leave anything else as "left uncertain, reason stated".

## Resolution
For each defect, give the corrected text of the whole slot. The corrected text must remain the edition's own text, repaired: never substitute a different edition's reading for a genuine variant. Where the repair takes wording from the second witness (a missing verse, an unreadable line), append a bracketed disclosure in the existing style, e.g. `[Greek of 3:5 supplied from Brenton's Septuagint (1851, public domain, eBible grcbrent); the Swete source text lacks it]` or `[Misprint in the digitized Swete text (πταῖδας) corrected to παῖδας, as in Brenton's Greek]`. English repairs likewise: `[English realigned: the digitized KJV Apocrypha placed this sentence under 5:9]`.

## Output
Rewrite the whole file after EACH book (and at least every 50 verses): `/mnt/project-files/matrix/defects/out/dNN.json`, written with Python json.dump, ensure_ascii=False:

{"batch":"dNN","complete":false,"booksDone":["Tob",...],"versesRead":{"Tob":243,...},
 "ops":[{"book":"Sir","key":"51.13","slot":0,"kind":"misprint|labelling|joined|split|missing|displaced|duplicated|english misaligned|english corrupt|other",
         "current":"<the exact current slot text>","corrected":"<the full corrected slot text, with bracketed disclosure>",
         "status":"resolved" | "left uncertain, reason stated",
         "basis":"<which witness shows the correct text, and how>",
         "resolution":"<one formal sentence>"}]}

For "left uncertain" ops, set "corrected" equal to "current". Set "complete": true on the final write. Write in formal prose; agents are "analysts", never "readers"; no tier numbers. Do not use the web.

## Working rules
- Use a private scratch folder: `/home/user/dNN-work/` (with your batch number). Never write in a shared folder such as /home/user/work or /home/user/tools.
- Do not edit any matrix file. The matrix thread applies your ops.
- /mnt/project-files is a network mount: use full paths, trailing slashes on directories, never search the whole folder, re-read your output about ten seconds after the final write.

## Board reporting (mandatory, protocol revision 5)
When a BOOK is finished (only if all its verses in the matrix are in your batch; if your batch holds only part of a book, report the book only when your part is the last part, i.e. its final key is the book's final key), run:

    python3 /mnt/project-files/status/tools/report_done.py defects "<Book>" --status "resolved" --note "<one formal sentence: verses read, defects resolved, left uncertain>"

Then copy the two files the script names into your private folder, get the live board version with mcp__claude-artifacts__get_artifact (slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1), and make the publish_files call with those private copies. If the publish fails, do not retry; the next publish carries the cumulative files.

End with a short formal report: verses read per book; defects resolved by kind; left uncertain; three difficult judgements.
