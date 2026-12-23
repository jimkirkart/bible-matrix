# Pass 3, phase 1: how existing glossaries and lexicons present a word and link its uses

## Prayer

Before beginning, pray to the Lord with reverence, in the manner Scripture prescribes (Matthew 6:9-13; James 1:5-6; in the name of Jesus, John 14:13-14; with thanksgiving, Philippians 4:6), that the work be guided by the Holy Spirit, be done correctly and without error, and introduce no error into His word. Pray again with thanksgiving at the close. Pray in secret: do not write the prayer out. State in one sentence at the end of your report what you prayed for.

## Gravity of the work

Every action is taken as permanent, important and consequential, with due gravity. Work in the repository clone at /home/user/bible-matrix, on the branch `pass3` (run `git branch --show-current` first). Change files only where they belong. Create no temporary directory or extra copy of files to try a change. Do not commit or push: the coordinating thread commits.

## Why this work is done

The Holy Bible matrix lets a reader click a word in a passage and see the other passages that use it. In the earlier passes those links were made by matching the same dictionary word, so every use of a word was lumped together, and the links made no sense to a reader. The project director gave the Bible Hub entry for the Greek word λόγος (logos, "word"), which is the word in John 1:1, as an example of an organised entry in which it is easy to find what one is looking for: https://biblehub.com/greek/3056.htm. The task is to learn from what existing glossaries and lexicons do, so that the project can design its own method for linking the uses of a word so that each link makes sense.

## Web sources

The shared source library is at `/mnt/project-files/sources/`. Read its README.md and INDEX.md first, and read every source from its local copy. Never fetch a source that is in the index. If you need an address that is not in it, download it in full once with curl (no fetch tool that summarises pages), save it in the library under its host and path, add its row to INDEX.md, and read the local copy. Do not try to get around a site that refuses access: record it as not downloaded. Extract text from HTML with Python's BeautifulSoup and from PDF with `pdftotext -layout`. Never copy a source, or more than a short quotation from it, into the repository.

Already in the library (among others):
- Bible Hub: `biblehub.com/greek/3056.htm` (the director's example), `biblehub.com/greek/strongs_3056.htm`, `biblehub.com/hebrew/1697.htm`, `biblehub.com/hebrew/strongs_1697.htm`, `biblehub.com/text/john/1-1.htm`, `biblehub.com/interlinear/john/1-1.htm`.
- Blue Letter Bible: `www.blueletterbible.org/lexicon/g3056/...` and `.../h1697/...`.
- STEPBible: `www.stepbible.org/...` (page) and the STEPBible-Data clone (its lexicons TBESG and TBESH, its tagged texts, and its proper-name data).
- The United Bible Societies' open Semantic Dictionary of Biblical Hebrew and Semantic Dictionary of the Greek New Testament: the clone `github.com/ubsicap/ubs-open-license.clone`.
- Abbott-Smith, *Manual Greek Lexicon of the New Testament* (public domain, encoded): `github.com/translatable-exegetical-tools/Abbott-Smith.clone`.
- Liddell-Scott-Jones (Perseus encoding): under `raw.githubusercontent.com/PerseusDL/...`.
- Brown-Driver-Briggs (Open Scriptures encoding): under `raw.githubusercontent.com/openscriptures/...`.
- Clear Bible's Macula Greek and Hebrew clones (word-by-word sense and domain codes).
- unfoldingWord's translation notes and articles, under `door43.org`, `git.door43.org` and `forum.door43.org`.

## Your task

Study, for the two sample words λόγος (logos, Strong's G3056) and דָּבָר (dābār, "word, matter", Strong's H1697), how each of these works presents one word and its uses. For each work, describe field by field what a reader sees, in order:
1. how the word is identified (lemma, transliteration, pronunciation, part of speech, identifier);
2. what is said about its meaning (gloss, definition, outline of senses, origin), and in how many levels;
3. how the uses of the word are listed: all of them or a sample, and whether they are grouped by sense, by English rendering, by book, or not at all;
4. whether each use is shown with its verse text, and how much;
5. how phrases and idioms that contain the word are shown;
6. how the word is linked to related words (synonyms, the same root, the Hebrew or Greek counterpart);
7. how a reader gets from a verse to the entry and back;
8. what makes the entry easy or hard to use to find a particular use or sense.

For the sense outlines that list occurrences (for example Thayer's outline on Bible Hub, Abbott-Smith, the Semantic Dictionaries), state whether every occurrence is assigned to a sense or only some, and whether the assignments were made by reading (where the work says).

Then compare the works in a table across these attributes, and state plainly which features let a reader find what they are looking for and which hinder it, with the evidence from the entries.

Do not interpret any passage of Scripture or choose between readings of a passage. Report what each work does. Quote only briefly.

## Output

Write `working-directory/research/pass3/R6-glossary-study.md`. Your final message (no more than 300 words) summarises what the comparison shows about how a word's uses can be grouped and linked so that each link makes sense to a reader.

Write in plain, direct, formal prose. Spell out abbreviations. Transliterate and gloss any Hebrew or Greek. Capitalise "Scripture".
