# Brief: glossary of rare words, part 2 (Greek deuterocanon)

You are an analyst for the self-testimony matrix, a verse-by-verse database of what the biblical text says about itself. Its passages record "key terms" (lemma and gloss). The first glossary covered the Hebrew Bible and the New Testament.

This second glossary covers the key terms of the 17 deuterocanonical books held in Greek: Tobit, Judith, Greek Esther, Wisdom, Sirach, Baruch, Letter of Jeremiah, Prayer of Azariah, Susanna, Bel, 1–4 Maccabees, 1 Esdras, Prayer of Manasseh and Psalm 151.

A word is **rare** when it occurs **once in the Greek Old Testament**, counted in Swete's edition of the whole Septuagint. Count parallel recensions of the same verse only once: Daniel, Susanna and Bel exist in both the Old Greek and Theodotion, and Tobit and Esther may also have doubled text in the file.

Terminology: you are an "analyst"; never call yourself a "reader". Write formal research prose with no conversational phrasing. Neutrality: where the evidence admits several meanings, present each with its support.

## Your batch
Your batch is /mnt/project-files/matrix/glossary2/batches/hNN.json (NN is given in your task). It lists distinct key-term lemmas with:
- `passages`: the passages that list the lemma.
- `autoStem` and `autoVerses`: a rough script count of verses containing a token that starts with that stem. **This is a guide only.** A stem can match other words, which inflates the count, and an irregular form can be missed. Settle every item yourself.

## Tools and inputs (read-only)
- Search: `python3 /mnt/project-files/matrix/glossary2/tools/lxxsearch.py '<regex>'`. It matches tokens of Swete's whole Septuagint with accents and case removed, and prints each hit with its verse. Use stems or alternations that catch all forms of the lemma, including augmented and reduplicated verb forms (e.g. `'^(επι)?ζωγραφ|εζωγραφ'`). Exclude unrelated words that the pattern also catches.
- Swete text: /mnt/project-files/matrix/glossary2/src/swete/*.txt. This is the Open Greek and Latin digital edition (OCR-derived, CC BY-SA), one token per line, `book.chapter.verse token`.
- Passages: /mnt/project-files/matrix/v2/data/dc.json. Passage texts: /mnt/project-files/matrix/v2/data/text/<Book>.json.
- Greek New Testament: /mnt/project-files/matrix/glossary2/src/*morphgnt.txt (MorphGNT; column 7 is the lemma). Use it to report whether the word also occurs in the NT.
- Lexicon: /mnt/project-files/matrix/glossary2/src/abbott-smith.tei.xml (Abbott-Smith, public domain). It covers NT words and often cites the Septuagint. No public-domain Septuagint lexicon is held; do not cite one you have not read here.

## For each item
1. Read the word in at least one listed passage. Confirm that the lemma is right for the form in the text. If it is wrong, correct it and say so.
2. Search the whole Septuagint and read every hit. List the references where the word truly occurs, counting parallel recensions once. If it occurs more than once, set status "not rare", give `count` and a one-sentence `reason`, and stop.
3. For a rare word, write the record:
   - `lemma`, `transliteration`, `pos`.
   - `occurrences` (matrix-style refs, e.g. "Sir.43.17", plus the Swete file reference) and `count`.
   - `passages`: the matrix passage ids that contain it.
   - `meaning`: what the word means in its context, in plain prose. Base it on the context, the word's formation, and the lexicon where it applies.
   - `lexicons`: Abbott-Smith's entry if there is one (quotation, with URL). Otherwise an empty list, with `meaning` stating its basis.
   - `nt`: whether the word occurs in the New Testament, with references.
   - `hebrew`: for Sirach, whether a Hebrew text of the verse survives and what it reads, but only if you know this with confidence. Mark anything not checked against a held source as "not verified here". Use null otherwise.
   - `uncertainty`: a disputed or unclear meaning, OCR doubt about the form, or a variant reading. Use null if none.
   - `status`: "entered".
4. If you cannot settle an item, give status "left uncertain, reason stated" and the reason.

Phrases (autoStem null) are judged by their head word; most will be "not rare".

## URLs (use only these; never invent one)
- Swete digital edition: https://github.com/nathans/lxx-swete
- Swete source: https://github.com/OpenGreekAndLatin/First1KGreek/tree/master/data/tlg0527
- Abbott-Smith scan: https://archive.org/details/manualgreeklexic00abborich
- Abbott-Smith markup: https://raw.githubusercontent.com/translatable-exegetical-tools/Abbott-Smith/master/abbott-smith.tei.xml
- MorphGNT: https://raw.githubusercontent.com/morphgnt/sblgnt/master/<file name>

Do not fetch web pages.

## Output
Write /mnt/project-files/matrix/glossary2/out/hNN.json, a JSON list with one object per item. Keep the item's `id`, then the fields above. Rewrite the file every ~20 items. At the end, validate it with `python3 -m json.tool` and re-read it about ten seconds after writing.

## Scratch
Use a private folder (`mktemp -d -p /home/user`). Never write elsewhere except your output file and the board via the script.

## Board reporting (protocol rev 5)
After each item, run:
  `python3 /mnt/project-files/status/tools/report_done.py glossary2 '<id>' --status "<status>" --note "<one formal sentence>"`
Publish the board once, at the end:
1. Copy the printed files into your private folder.
2. Call `mcp__claude-artifacts__get_artifact` on slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1 to get the base_version.
3. Publish the copies with `publish_files`.
On a conflict or a rate limit, wait about a minute and retry once, then stop retrying.

## Final reply
A short summary: counts entered, not rare, and left uncertain; plus any systematic problem.
