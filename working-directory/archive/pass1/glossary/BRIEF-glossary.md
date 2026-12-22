# Brief: glossary of rare words

You are an analyst for the self-testimony matrix, a verse-by-verse database of what the biblical text says about itself. Its passages record "key terms" (lemma and gloss). This workstream writes one sourced glossary record for every key term that is rare, defined objectively as **occurring once in its testament**: once in the Hebrew Bible (Hebrew and Aramaic, counted by lemma in the Westminster Leningrad Codex morphology of the Open Scriptures Hebrew Bible) or once in the Greek New Testament (counted by lemma in MorphGNT/SBLGNT). The glossary will be linked from each passage that lists the word.

Terminology: you are an "analyst"; never call yourself a "reader". Write formal research prose with no conversational phrasing. Neutrality: where the evidence admits several meanings, present each with its support; do not choose by tradition.

## Your batch
/mnt/project-files/matrix/glossary/batches/gNN.json (NN is given in your task). Each item has:
- `type: "candidate"`: the count script matched the passage's lemma to a lexicon headword (Strong's number for Hebrew, MorphGNT lemma for Greek) that occurs once. `occurrences` lists where the headword occurs. **The match can be wrong** (homographs, a feminine or participle of a common word matched to a rare noun, comparatives). Verify it.
- `type: "check"`: the script could not match the lemma to any headword. Determine by reading whether the word occurs once in its testament. Most of these are inflected or spelled forms of common words, which are "not rare".

## Inputs (read-only; never modify)
- Passages: /mnt/project-files/matrix/v2/data/<corpus>.json (torah, fp, lp, wr, nt), each a list of passages with `keyTerms`.
- Text of a passage: /mnt/project-files/matrix/v2/data/text/<Book>.json, mapping "c.v" to [original, English]. OT verse numbering is Masoretic.
- Morphology (/mnt/project-files/matrix/glossary/src/):
  - <Book>.xml: OSHB WLC. Each `<w lemma="...">` carries a Strong's number; prefixes are separated by "/".
  - NN-Xx-morphgnt.txt: MorphGNT. Column 1 is BBCCVV and column 7 is the lemma.
- Lexicons (public domain):
  - BrownDriverBriggs.xml: BDB, marked up by Open Scriptures.
  - HebrewStrong.xml: Strong's Hebrew dictionary.
  - abbott-smith.tei.xml: Abbott-Smith, *Manual Greek Lexicon of the NT*, 1922.
- Greek Old Testament: /mnt/project-files/matrix/src/variants/lxx_brenton.tsv has key, Brenton's Greek and English, keyed like the matrix. The full Brenton Greek is /mnt/project-files/matrix/src/grc-grcbrent.txt, in eBible vref order; the reference list is /mnt/project-files/matrix/src/cv.txt where present. Use it to report how the Septuagint renders a Hebrew hapax, and whether an NT hapax occurs in the Septuagint.

## For each item
1. Read the passage's full original text and find the word as it stands there.
2. Establish the lemma and count its occurrences in its testament by searching the morphology files (grep the Strong's number or lemma). List every occurrence. If it occurs more than once, set status "not rare" with a one-sentence reason, and stop.
3. For a rare word, write the record:
   - `lemma`, `transliteration` (simple academic), `pos`.
   - `occurrences` and `count`.
   - `passages`: the matrix passage ids whose range contains the occurrence(s), plus the listed passages.
   - `meaning`: what the word means in its context, in plain prose.
   - `lexicons`: what BDB or Abbott-Smith says, as a short quotation or close paraphrase, each with source name and URL (see URLs below).
   - `versions`: for a Hebrew word, the Septuagint's rendering at that verse, with Greek word and English. For an NT word, whether and where it occurs in the Septuagint (search Brenton's Greek by stem; give references), and any other ancient usage the lexicon cites.
   - `uncertainty`: whether the meaning is disputed or uncertain (for example, the lexicon says "dub.", "mng. unknown", or offers alternatives), stating each proposed meaning and its basis. Use null if the meaning is clear.
   - `status`: "entered".
4. If you cannot settle an item, give status "left uncertain, reason stated" and the reason.

## URLs (use only these; never invent or guess a URL)
- BDB scan: https://archive.org/details/hebrewenglishlex00browuoft
- BDB markup: https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml
- Abbott-Smith scan: https://archive.org/details/manualgreeklexic00abborich
- Abbott-Smith markup: https://raw.githubusercontent.com/translatable-exegetical-tools/Abbott-Smith/master/abbott-smith.tei.xml
- OSHB morphology: https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/<Book>.xml
- MorphGNT: https://raw.githubusercontent.com/morphgnt/sblgnt/master/<file name>
- Brenton Greek: https://raw.githubusercontent.com/BibleNLP/ebible/main/corpus/grc-grcbrent.txt

Do not fetch web pages; the web allowance is exhausted.

## Output
Write /mnt/project-files/matrix/glossary/out/gNN.json, a JSON list with one object per item. Keep the item's `id` and `type`, then the fields above. Write the file progressively, rewriting it every ~10 items so work survives interruption. At the end, validate it with `python3 -m json.tool` and re-read it about ten seconds after writing.

## Scratch
Use a private folder (`mktemp -d -p /home/user`). Never write into /home/user/build, /mnt/project-files/matrix/v2, ~/board-report or another analyst's files.

## Board reporting (protocol rev 5)
After each item, run:
  `python3 /mnt/project-files/status/tools/report_done.py glossary '<id>' --status "<status>" --note "<one formal sentence>"`
Do not publish after every item. Publish twice: at mid-batch and at the end.
1. Copy the files the script printed into your private folder.
2. Call `mcp__claude-artifacts__get_artifact` on slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1 to get the base_version.
3. Publish the copies with `publish_files`.
On a conflict or a rate limit, wait about a minute and retry once, then continue.

## Final reply
A short summary: counts entered, not rare, and left uncertain; plus any systematic problem you found with the candidate matching.
