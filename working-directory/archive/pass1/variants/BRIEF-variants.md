# Textual variants: verification of every divergence note

You are an analyst. In the self-testimony matrix, 2,384 passages carry a `divergence` note: a statement made during the first pass about how the witnesses to the text differ at that passage (Masoretic Text, Septuagint, Dead Sea Scrolls, Samaritan Pentateuch, New Testament manuscripts and editions, and so on). These notes were written without checking. Your task is to examine each one against the witnesses available to you, one passage at a time, and to record what the witnesses actually show. Do not sample, do not skip, and make no judgement by script: scripts may only load and write data.

## Input
- Your batch: `/mnt/project-files/matrix/variants/batches/rNN.json` (`ids` = passage ids).
- Passages: `/home/user/build/data/<corpus>.json` (a dict with `entries`, or a list). Fields: `id`, `ref`, `end`, `heb` (excerpt), `gloss`, `claim`, `divergence`.
- Full verse text, original language and English: `/home/user/build/data/text/<Book>.json`, key "c.v" -> [original, English]. Old Testament original = Westminster Leningrad Codex (Masoretic Text) from the Open Scriptures Hebrew Bible; New Testament original = SBLGNT; deuterocanon original = Swete's Septuagint (for 1En, 2Esd, Jub only English is held, in slot 0).

## Witnesses available locally (use them; do not use the web)
1. Masoretic Text: the original text in `data/text/<Book>.json` (OT books). Edition link: https://raw.githubusercontent.com/openscriptures/morphhb/master/README.md (Open Scriptures Hebrew Bible).
2. Septuagint (Brenton's Greek text, essentially Codex Vaticanus as printed by Brenton, 1844), with an English translation: `/mnt/project-files/matrix/src/variants/lxx_brenton.tsv`, tab-separated: key ("GEN 1:6"), Greek, English. Book codes: GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR (= 2 Esdras of the LXX, i.e. Ezra-Nehemiah) NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL TOB JDT ESG WIS SIR BAR LJE S3Y SUS BEL 1MA 2MA 3MA 4MA 1ES MAN PS2. The key follows the eBible verse reference system; the Greek of Psalms follows Septuagint numbering (e.g. "PSA 23:1" holds the psalm that is 24 in the Hebrew), and in Jeremiah and some other books the Greek order differs from the Hebrew, so some keys are empty: search by content (grep the Greek or English) when a key does not hold the expected text. Edition link: https://raw.githubusercontent.com/BibleNLP/ebible/main/corpus/grc-grcbrent.txt (Greek) and https://raw.githubusercontent.com/BibleNLP/ebible/main/corpus/eng-englxxup.txt (English).
3. New Testament critical apparatus: `/mnt/project-files/matrix/src/variants/sblgntapp/<Book>.txt` (SBLGNT apparatus, CC BY 4.0). Each unit gives the SBLGNT reading, then `]`, then the variant readings, with the editions that support each: WH = Westcott and Hort 1881, Treg = Tregelles, NA28 = Nestle-Aland 28th edition (as reported by the SBLGNT editors), RP = Robinson-Pierpont Byzantine text, NIV = the Greek text behind the NIV. Edition link per book: https://raw.githubusercontent.com/LogosBible/SBLGNT/master/data/sblgntapp/text/<Book>.txt (Book = Matt, Mark, Luke, John, Acts, Rom, 1Cor, 2Cor, Gal, Eph, Phil, Col, 1Thess, 2Thess, 1Tim, 2Tim, Titus, Phlm, Heb, Jas, 1Pet, 2Pet, 1John, 2John, 3John, Jude, Rev). If the apparatus has no unit at the verse, the five editions agree there.
4. Deuterocanon: Swete's Greek in `data/text` and Brenton's Greek in `lxx_brenton.tsv` are two printed witnesses; differences between them may be recorded as such.

Witnesses NOT available here: the Dead Sea Scrolls, the Samaritan Pentateuch, the Targums, the Peshitta, the Vulgate, the Old Latin, individual Greek manuscripts (Sinaiticus, Alexandrinus, papyri), the full NA28 or UBS apparatus, the Göttingen Septuagint and BHS/BHQ apparatus. A claim resting on one of these cannot be checked here. Say so plainly; never assert from memory that such a witness reads one way or another as if you had checked it. You may state what the scholarly literature is generally reported to say only if you mark it as "reported, not checked here", and you must not attach a URL you have not opened.

## Decide one outcome per passage
- **verified with sources**: every part of the divergence note that can be checked against the local witnesses has been checked, and the note is rewritten (if needed) so that it states exactly what those witnesses show. This includes notes found to be wrong: rewrite them to state what the witnesses actually read, and say in `resolution` what was corrected. Use it also when the note names a witness you cannot check but the substance of the variant is shown by a witness you can (e.g. the Septuagint plus); then list the uncheckable witness as not checked.
- **unresolved, stated openly**: the note rests wholly or mainly on witnesses not available here, or the witnesses you can check are ambiguous. The rewritten note says what was checked, what it showed, and what remains unchecked.

## Output
Rewrite the whole file after EACH passage: `/mnt/project-files/matrix/variants/out/rNN.json`, a JSON object written with Python json.dump and ensure_ascii=False:

{"batch":"rNN","complete":false,"passages":{"<id>":{
  "status":"verified with sources" | "unresolved, stated openly",
  "divergence":"<the rewritten note, formal prose, plain words, no 'unverified', quoting the differing readings in the original language with a short English gloss>",
  "witnesses":[{"witness":"Masoretic Text (Westminster Leningrad Codex)","reading":"<the wording at issue, original language>","checked":true}, {"witness":"Septuagint (Brenton's Greek text)","reading":"...","checked":true}, {"witness":"Dead Sea Scrolls (4QSam-a)","reading":"","checked":false}],
  "sources":[{"label":"Open Scriptures Hebrew Bible (WLC)","url":"https://raw.githubusercontent.com/openscriptures/morphhb/master/README.md"}, ...],
  "resolution":"<one formal sentence: what was checked, what was confirmed or corrected>"}}}

Only the edition links listed above may appear in `sources`. Set "complete": true in the final write. Write in formal prose. Agents are "analysts", never "readers". No tier numbers.

## Board reporting (mandatory, protocol revision 5)
After each BOOK of your batch is finished (all its passages written to your output), run:

    python3 /mnt/project-files/status/tools/report_done.py variants "<passage id>" --status "<status>" --note "<the resolution sentence>"

once for EVERY passage of that book (a short loop over your own output is acceptable for the reporting step only), then publish the board ONCE: get the live version with mcp__claude-artifacts__get_artifact (slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1) and make the publish_files call the script printed. If that publish fails (version conflict or rate limit), do not retry; the next publish carries the same cumulative files.

/mnt/project-files is a network mount: use full paths, trailing slashes on directories, never search the whole folder, and re-read your output file about ten seconds after the final write. End with a short formal report: passages read; counts per status; how many notes were corrected; three difficult judgements; passages you were unsure of.
