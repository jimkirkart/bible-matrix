# R5 verification ledger

This ledger checks every statement in `R5-gaps.md` that rests on a source. Each source was read from its local copy in the shared source library, `/mnt/project-files/sources/`. No source was fetched through a summarising tool. Statements that only describe what another report (R1 to R4) said are not source statements and are not listed, except where R5 corrects a citation in another report; those were checked against that report.

Counts in this ledger were made by reading the files with short programs (for example, counting the elements of a given kind in an XML file). Every count reported as confirmed or corrected was made again for this ledger.

Verdicts: **confirmed**; **corrected**; **not supported**; **unread**.

## Source key

| Key | Source | Local copy (under `/mnt/project-files/sources/`) |
|---|---|---|
| S01 | Macula Hebrew documentation, Tan and Wu, "MACULA Hebrew Treebank for Open Scriptures Hebrew Bible", 31 March 2022 | `github.com/Clear-Bible/macula-hebrew.clone/doc/` (commit 47db250, 24 April 2026) |
| S02 | Macula Hebrew lowfat file, Genesis 1 | `raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/WLC/lowfat/01-Gen-001-lowfat.xml` |
| S03 | Macula Hebrew `sources/MARBLE/SDBH/sdbh-senses.xml` | `github.com/Clear-Bible/macula-hebrew.clone/sources/MARBLE/SDBH/` |
| S04 | Macula Hebrew `sources/MARBLE/SDBH/macula-marble-domains.xml` | same folder |
| S05 | Macula Hebrew `domain-label-mapping-1.json` and `domain-label-mapping-2.json` | same folder |
| S06 | Macula Hebrew `mappings/README.md`, Rick Brannan, 4 April 2024 | `raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/mappings/README.md` (downloaded for this check) |
| S07 | Macula Hebrew `sources/README.md` | `github.com/Clear-Bible/macula-hebrew.clone/sources/README.md` |
| S08 | Macula Greek SBLGNT table, `SBLGNT/tsv/macula-greek-SBLGNT.tsv` | `github.com/Clear-Bible/macula-greek.clone/` (commit 8423afe, 7 July 2026) |
| S09 | Macula Greek `SBLGNT/README.md` | same clone |
| S10 | Macula Greek `sources/MARBLE/SDBG/README.md` | `raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/MARBLE/SDBG/README.md` (downloaded for this check) |
| S11 | Macula Greek `sources/MARBLE/SDBG/sdbg-domains-glosses.xml` | `raw.githubusercontent.com/.../SDBG/sdbg-domains-glosses.xml` (downloaded for this check) |
| S12 | Macula Greek `sources/door43/README.md` and `figures-of-speech/UTN-figures-of-speech-NT.tsv` | `raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/door43/` (downloaded for this check) |
| S13 | Macula Hebrew `sources/door43/UTN-figures-of-speech-OT.tsv` | `github.com/Clear-Bible/macula-hebrew.clone/sources/door43/` |
| S14 | Macula Hebrew `mappings/lowfat-macula-hebrew.xquery` | `raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/mappings/` (downloaded for this check) |
| S15 | United Bible Societies open-licence repository, `README.md` and `dictionaries/README.md` | `github.com/ubsicap/ubs-open-license.clone/` (commit cead258, 22 December 2026) |
| S16 | `dictionaries/hebrew/README.md` | same clone |
| S17 | `dictionaries/hebrew/XML/UBSHebrewDic-v0.9.4-en.XML` | same clone |
| S18 | `UBSHebrewDicLexicalDomains-v0.9.4-en.XML` | same clone |
| S19 | `UBSHebrewDicContextualDomains-v0.9.4-en.XML` | same clone |
| S20 | `dictionaries/greek/README.md` | same clone |
| S21 | `dictionaries/greek/XML/UBSGreekNTDic-v1.1-en.XML` and `UBSGreekNTDicLexicalDomains-v1.1-en.XML` | same clone |
| S22 | Per-word index `index/WLC/JSON/MARBLELinks-GEN.json` and `MARBLELinks-DEU.json` | same clone |
| S23 | `parallel passages/README.md` and `ParallelPassages.xml` | same clone |
| S24 | `HOTTP/README.md` | same clone |
| S25 | de Blois, "The Semantic Structure of Biblical Hebrew", *Foundations for Syriac Lexicography V* (2013), pp. 3–20 | `www.gorgiaspress.com/images/uploaded/Gorgias Open Repository/978-1-61719-027-8_QAOK.pdf` |
| S26 | United Bible Societies page on the Semantic Dictionary of Biblical Hebrew | `translation.bible/tools-resources/semantic-dictionary-of-biblical-hebrew/index.html` |
| S27 | STEPBible proper-names file (TIPNR) | `github.com/STEPBible/STEPBible-Data.clone/Proper Nouns/` (commit 5de0a47, 2 November 2026) |
| S28 | STEPBible TAHOT Genesis–Deuteronomy, header | `github.com/STEPBible/STEPBible-Data.clone/Translators Amalgamated OT+NT/` |
| S29 | "Disambiguated tagging in STEPBible" (Google document) | `docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/preview/index.html`; the same document under `tinyurl.com/STEP-Disambiguated/` |
| S30 | "Using Instances in STEPBible for upgrading tags" (Google document) | `docs.google.com/document/d/1wVZPX1ROtUt53Ur5bkzKcDjKwwynbqOl-ZMpokX0R3Q/preview/index.html`; also `TinyURL.com/UpgradingTags/` |
| S31 | Journal page for Instone-Brewer's article, *HIPHIL Novum* | `tidsskrift.dk/hiphilnovum/article/view/142739/index.html` |
| S32 | Hebrew University research record, "Three Dimensions of LXX Words" | `cris.huji.ac.il/en/publications/three-dimensions-of-lxx-words/index.html` |
| S33 | *Bulletin of the International Organization for Septuagint and Cognate Studies* 9 (1976), with Tov, "Some Thoughts on a Lexicon of the LXX" | `septuaginta.uni-goettingen.de/static/ioscs/pdf/volumes/bioscs9.pdf` |
| S34 | Rösel's essay, Tübingen repository | not downloaded (index: "HTTP 000") |
| S35 | Whittle, University College London doctoral thesis (2021) | `discovery.ucl.ac.uk/10144380/2/BW PhD FULL corrected redacted.pdf` |
| S36 | Tov, "The Two-Fold Division of the Textual Transmission of the Torah", *Textus* 26 (2016) | `bibleproject.huji.ac.il/.../e._tov1.pdf` |
| S37 | Danker, *Concise Greek-English Lexicon of the New Testament*, preface and sample pages | `chicagoreference.com/Misc/Chicago/9780226136158_preface.pdf` |
| S38 | Ferris, "A Guide to the Use of HALOT" | `people.bethel.edu/~pferris/otcommon/Hebrew/hebrew-guides/HEBSTGD012.pdf` |
| S39 | Mounce's page on the Bauer–Danker lexicon | `billmounce.com/bdag/index.html` |
| S40 | OpenText.org `GNT_annotation_v1.0`: `README.md`, `LICENSE.md`, `18_philemon_full.xml` | `github.com/OpenText-org/GNT_annotation_v1.0.clone/` (commit fbbe894, 1 October 2018) |
| S41 | OpenText.org `context-annotation/README.md` | `github.com/OpenText-org/context-annotation.clone/` (commit d9f159c, 27 February 2023) |
| S42 | Open Scriptures Hebrew Bible `README.md` | `raw.githubusercontent.com/openscriptures/morphhb/master/README.md` |
| S43 | Silva, Zondervan Academic blog, 10 November 2014 | `zondervanacademic.com/blog/why-biblical-dictionaries-are-a-mixed-blessing-new-nidntte-introduction/index.html` |
| S44 | Logos product page, *The Greek-Hebrew Reverse Interlinear Septuagint* | `www.logos.com/product/25553/the-greek-hebrew-reverse-interlinear-septuagint/index.html` |
| S45 | Logos community thread 92730 | `community.logos.com/forums/t/92730.aspx` |
| S46 | InterVarsity Press excerpt, *The Authority of the Septuagint* | `ivpress.com/Media/Default/Downloads/Excerpts-and-Samples/A0972-excerpt.pdf` |
| S47 | R4, `working-directory/research/pass3/R4-cross-language.md` (for the citation check only) | repository |

## Ledger

| # | Section | Statement (brief) | Source | Verdict | Evidence, correction or reason |
|---|---|---|---|---|---|
| 1 | 0.2 | Repositories read at commits 47db250b (24 April 2026), 8423afe4 (7 July 2026), 5de0a47f (2 November 2026), cead258c (22 December 2026), fbbe8947 (1 October 2018), d9f159c7 (27 February 2023) | S01, S08, S15, S27, S40, S41 (clone histories) | confirmed | The library clones stand at the same commits with the same dates. |
| 2 | 0.3 | The United Bible Societies released the SDBH and the Greek dictionary in ubsicap/ubs-open-license under CC BY-SA 4.0 | S15 | confirmed | "This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License" (README, opening lines). |
| 3 | 0.3 | The same repository holds a per-word index and a database of parallel passages, including Old Testament quotations in the New | S15, S22, S23 | confirmed | "a database with parallel passages in the Old and New Testament including OT quotes in the NT" (parallel passages README). |
| 4 | 1.3 (a) | The Hebrew documentation (section 2.1) defines `Greek` and `GreekStrong`, the Greek of each Hebrew word "through a tentative alignment to the Septuagint" | S01 | confirmed | Section 2.1 "Nodes and Attributes", page 4: "Transliteration of the corresponding Greek for the Hebrew word through a tentative alignment to the Septuagint." |
| 5 | 1.3 (a) | Blank when the word "didn't get translated in the Septuagint; or (2) it failed to be aligned" | S01 | confirmed | Page 4, `Greek` row, quoted as in R5. |
| 6 | 1.3 (a) | Of both fields: "This data has never been manually checked and is released as a starting point for further work." | S01 | confirmed | Page 4, both rows, word for word. |
| 7 | 1.3 (a) | At Genesis 1:1 the `greek` value for רֵאשִׁית is "ἀρξῇ" | S02 | confirmed | Word `o010010010012`: `greek="ἀρξῇ"`. (That the expected form is ἀρχῇ is the report's own observation, not a statement of the source.) |
| 8 | 1.3 (a) | Macula Greek has no Septuagint field | S08 | confirmed | The table's 27 columns include no Septuagint field. |
| 9 | 1.3 (b) | `SenseNumber`: "Tentative probabilistic grouping"; "data-driven clustering algorithm where the granularity can be adjusted"; "token-based rather than type-based"; "never been manually checked" | S01 | confirmed | Page 4, `SenseNumber` row, all four phrases word for word. |
| 10 | 1.3 (b) | Function words and verbs like "to be" have the value 0 | S01 | confirmed | "Value is 0 for function words and certain other high frequency words like the 'to be' verb" (page 4). |
| 11 | 1.3 (c) | `Ref` and `SubjRef` "Manually-checked"; `Frame` a "Partially checked, tentative dataset" modelled on PropBank | S01 | confirmed | Pages 4–5: "Manually-checked dataset"; "Partially checked, tentative dataset ... as inspired by the original PropBank project". |
| 12 | 1.3 (d) | `sdbh-senses.xml` "is UBS data", keyed by MARBLE word identifiers | S03, S07 | corrected | The file is kept by Macula under `sources/MARBLE/SDBH`, a folder of source texts "as modified for inclusion into MACULA" (S07). Its keys are MARBLE identifiers. No file states that it is a United Bible Societies release. Corrected: it is Macula's copy of SDBH sense labels drawn from MARBLE, keyed by MARBLE word identifiers. |
| 13 | 1.3 (d) | Labels have the form `SDBH:lemma:sense-number:domain`; the first record is `SDBH:רֵאשִׁית:000000:Begin` | S03 | confirmed | First word record with a sense (`00100100100004`). |
| 14 | 1.3 (d) | MARBLE is the United Bible Societies platform that hosts the SDBH | S06, S10 | confirmed | "MARBLE (UBS) identifiers" (S06); SDBG "is produced by the United Bible Societies MARBLE project" (S10). |
| 15 | 1.3 (d) | `macula-marble-domains.xml` pairs `maculaId` with `marbleId` and carries `SDBH`, `LexDomain`, `CoreDomain`, `ContextualDomain` | S04 | confirmed | Records of the form `<morph maculaId="..." SDBH="..." LexDomain="..." CoreDomain="..." ContextualDomain="..." marbleId="..."/>`. |
| 16 | 1.3 (d) | Brannan's README "explains the pairing": the mapping "maps between `xml:id` in the Macula Hebrew data and MARBLE (UBS) identifiers" | S06 | corrected | The quotation is exact, but the README describes the files in `mappings/` (`macula_to_marble_map` in TSV and JSON, and `marble_unmapped`). It does not mention `macula-marble-domains.xml`. Corrected: the README documents a separate 2024 identifier mapping in `mappings/`. |
| 17 | 1.3 (d) | Pairs "may be one-to-one, one-to-many, many-to-one, or many-to-many" | S06 | confirmed | "Data" section, word for word. |
| 18 | 1.3 (d) | Unmapped MARBLE identifiers have the reasons `kethiv`, `qere` or `subsumed-article` | S06 | confirmed | "Valid `REASON` are: `kethiv`, `qere`, `subsumed-article` and `other`. At present, the `other` reason is not used." |
| 19 | 1.3 (d) | Of "over 420,000" alignment units, 29 disagree on the consonants, and the README lists them | S06 | confirmed | "29 alignment units (out of over 420,000) where the Macula and MARBLE do not agree exactly on the consonants", followed by the list. |
| 20 | 1.3 (d) | Clear carried the assignments across by aligning word identifiers, not by matching verse references to lemmas | S06 | confirmed | The README describes alignment units of word identifiers and a "threshold for similarity" between words. |
| 21 | 1.3 (d); 6.2 | The United Bible Societies' per-word index "gives the same assignments" on Macula identifiers | S22, S03, S04 | corrected | Genesis compared word by word, pairing identifiers through S04: 10,781 of 16,010 index records carry exactly the labels of S03; 1,796 have the same lemmas with a different sense number or domain label; 29 differ otherwise; 3,404 could not be paired. Examples: Genesis 1:2 רוּחַ is `000004:Air` in S03 but `000003:Air` in S22; Genesis 1:1 ברא is `000001:Exist` in S03 but `000000:Exist` in S22. Corrected: largely the same assignments, with sense numbers and labels that often differ. |
| 22 | 1.3 (e) | Word records in `sdbh-senses.xml` by number of senses: none 23,251; one 226,824; two 1,640; three 67; four 4 | S03 | confirmed | Recounted: identical figures. |
| 23 | 1.3 (e) | At Genesis 1:2 רוּחַ carries two senses in both files | S03, S22 | confirmed | S03: `000000:Parts: Deities` and `000004:Air`; S22: `000000:Parts: Deities` and `000003:Air`. |
| 24 | 1.3 (e) | The files do not say whether two senses on a word are alternatives or both intended | S06, S10, S15, S16 | confirmed | No such statement in any of these documents. |
| 25 | 1.3 (f) | The Greek dictionary's 33.396: "(an idiom, literally: to throw out the name) to insult or slander"; collocation ἐκβάλλω τὸ ὄνομα | S21 | confirmed | Entry ὄνομα, meaning 33.396, `DefinitionShort` and `LEXCollocation`. |
| 26 | 1.3 (f) | Luke 6:22: word 15 has `ln` 33.396 alone; word 17 has "33.126 33.396" | S08 | confirmed | `LUK 6:22!15` ln `33.396`; `LUK 6:22!17` ln `33.126 33.396`. |
| 27 | 1.3 (f) | 33.126 is the word's own sense "name" | S21 | confirmed | 33.126: "the proper name of a person or object", gloss "name". |
| 28 | 1.3 (f) | The article τὸ between them keeps its own code | S08 | confirmed | `LUK 6:22!16` ln `92.24`. |
| 29 | 1.3 (f) | Louw-Nida 53.62 is "carried in the same way on both of its content words at 2 Timothy 2:19" | S08, S21 | corrected | 53.62 is on ὀνομάζων (word 23) and ὄνομα (word 25), each alone, with no second code. κυρίου (word 26), part of the collocation ὀνομάζω τὸ ὄνομα κυρίου, carries `12.9{N:001}`, not 53.62. Corrected: at 2 Timothy 2:19 the idiom number is on the verb and on "name" only, and neither carries a second code. |
| 30 | 1.3 (f) | "In Macula Greek an idiom is recorded by giving its number to each of its content words" | S08, S21 | corrected | Following row 29: in the two idioms examined the number is on the verb and the noun "name"; at 2 Timothy 2:19 it is not on κυρίου. Corrected: on some, not necessarily all, of the idiom's content words. |
| 31 | 1.3 (f) | 2,396 words carry more than one `ln` value | S08 | confirmed | Recounted: 2,396. |
| 32 | 1.3 (g) | SDBG gives Ἰούδας ten numbers, 93.173a–h, 93.174 and 93.488, glossed "Judas" or "Judah" | S11 | confirmed | 93.173a–f "Judas"; 93.173g, 93.173h, 93.174 and 93.488 "Judah". |
| 33 | 1.3 (g) | Matthew 1:2 word 14 has 93.173h "Judah"; Matthew 10:4 word 5 has 93.173a "Judas" | S08 | confirmed | `MAT 1:2!14` ln `93.173h`, gloss "Judah"; `MAT 10:4!5` ln `93.173a`, gloss "Judas". |
| 34 | 1.3 (g) | The Greek file has no register of persons with relations, as TIPNR has | S08, S27 | confirmed | S08 has no relation fields; S27's header fields include "Parents", "Siblings", "Partners", "Offspring". |
| 35 | 1.3 (h) | 311 words carry an SDBG sense with no Louw-Nida number | S11 | confirmed | Recounted: 311 records. |
| 36 | 1.3 (h) | Glosses include "in the name of, by/with/on the authority of" on ὄνομα, and "building stone" on λίθος | S11 | confirmed | `ὄνομα;;in the name of, by/with/on the authority of` (27 records); `λίθος;;building stone` (19). |
| 37 | 1.3 (h) | The Greek dictionary numbers "22 of these meanings" in a series 94.x | S21, S11 | corrected | S21 has 22 meanings numbered 94.1–94.22, but they do not coincide with the unnumbered SDBG senses: μόνος (94.15–94.17) and ὀπίσω (94.21) are not among them, and αἰώνιος "eternal life", unnumbered in S11, has no 94 number. Corrected: the dictionary has 22 meanings in a 94 series, which overlap with the unnumbered SDBG senses. |
| 38 | 1.3 (h) | Louw-Nida "does not have" the 94 series; "its last domain is 93" | S21 | corrected | The domain file of the Greek release lists domains 001 to 093 and none numbered 094. Louw-Nida itself was not consulted. Corrected: the release's own domain table ends at 93. |
| 39 | 1.3 (h) | Two meanings have no number at all | S21 | confirmed | Λευής (gloss "Levi") and παραλογίζομαι ("NO DATA YET"). |
| 40 | 1.3 (h) | The meaning "in the name of" has no definition and no domain, only glosses and the collocation ἐν τῷ ὀνόματι | S21 | confirmed | Meaning 94.20: empty `DefinitionShort`, no `LEXDomain`, collocation ἐν τῷ ὀνόματι. |
| 41 | 1.3 (i) | רֵאשִׁית is 006653 in the Genesis 1 lowfat file, 006652 in the "source mapping (2024)", 006658 in the open dictionary | S02, S04, S17 | corrected | The three numbers are confirmed. `macula-marble-domains.xml` carries no date; the 2024 date belongs to the README of the separate `mappings/` folder (S06). Corrected: drop "(2024)". |
| 42 | 1.3 (i) | רוּחַ is 006718, 006717 and 006723 in the three files | S02, S04, S17 | confirmed | `sdbh="006718001001000 ..."`; `SDBH="006717001001000 ..."`; `Lexicon_Entry Id="006723000000000" Lemma="רוּחַ"`. |
| 43 | 1.3 (i) | Brannan's README confirms that "MARBLE identifiers had some changes" and that the mapping was rebuilt for that reason | S06 | confirmed | "MARBLE identifiers had some changes ... So it became necessary to re-create the mapping using new sources." The README speaks of MARBLE identifiers, not of SDBH sense numbers. |
| 44 | 1.3 (i) | `ContextualDomain` values in the mapping do not appear in the Genesis 1 lowfat file | S02 | confirmed | No `contextualdomain` attribute in the file. |
| 45 | 1.3 (i) | "no lowfat file I searched has a `contextualdomain` attribute" | S02 | unread | Only the Genesis 1 lowfat file is in the library; the other lowfat files were not downloaded. Confirmed for Genesis 1 only. |
| 46 | 1.3 (i) | The `LexDomain` values differ between the lowfat file and the mapping | S02, S04 | confirmed | רוּחַ at Genesis 1:2: lowfat `001001001 001006001`; mapping `001001001 001001001>001006001`. |
| 47 | 1.3 (i) | The per-word index names the lemma, for example `SDBH:רוּחַ:000003:Air` | S22 | confirmed | Word `o010010020092`. |
| 48 | 1.3 (j) | 35,466 of 214,988 mapping records have a `LexDomain` of the form "A>B" | S04 | confirmed | Recounted: 214,988 records, 35,466 with ">". |
| 49 | 1.3 (j) | At Genesis 1:2, "001001001>001006001" is "Deities > Air" | S04, S05 | confirmed | `001001001` "Deities"; `001006001` "Air". |
| 50 | 1.3 (j) | The contextual domain "Action": "This contextual domain is only used in extensions of meaning, such as Body > Action ..." | S19 | confirmed | Entry "Action", `Description`, word for word. |
| 51 | 1.3 (j) | The open dictionary records the same thing as a `Source` attribute on the domain | S17 | confirmed | `<LEXDomain Code="001003001003004" Source="Vegetation" ...>Fruits</LEXDomain>` (entry אֵב). |
| 52 | 1.3 (k) | The `door43` folders hold the Translation Notes rows whose support reference begins "figs-" | S12 | confirmed | "We have collected just the rows that start with 'figs-'". |
| 53 | 1.3 (k) | New Testament: 18,229 rows, each with `OrigQuote`, `Occurrence` and the figure type | S12 | confirmed | Recounted: 18,229; columns include `SupportReference`, `OrigQuote`, `Occurrence`. |
| 54 | 1.3 (k) | The most frequent types are explicit (2,755), metaphor (2,679), activepassive (2,080), metonymy (1,468) and idiom (1,102) | S12 | corrected | The counts are right, but `figs-abstractnouns` (1,307) comes fifth; `figs-idiom` is sixth. |
| 55 | 1.3 (k) | Old Testament: 27,286 rows, only 5,112 with a Hebrew quotation | S13 | confirmed | Recounted: 27,286 rows; 5,112 have a non-empty `OrigQuote`, all in Hebrew script. |
| 56 | 1.3 (k) | "No lowfat file and no mapping script refers to these rows" | S02, S14 | unread | Neither the Genesis 1 lowfat file nor `lowfat-macula-hebrew.xquery` refers to them. The other lowfat files and scripts are not in the library. |
| 57 | 1.3 (l) | The SDBG README says only that SDBG "provides word-sense assignments for each word occurrence in the Greek New Testament" | S10 | confirmed | "What it is" section, word for word. |
| 58 | 1.3 (l); 2.3 | The Greek dictionary's references were "created and kindly made available by the Summer Institute of Linguistics (SIL)" | S20 | confirmed | README, word for word. |
| 59 | 1.3 (l) | Neither document says whether the assignment was done by reading or by machine | S10, S20 | confirmed | Neither states a method. |
| 60 | 1.3 (l) | Louw-Nida and domain values are missing for words not in the Nestle 1904 edition ("Supply Louw-Nida references where LN attribute is missing") | S09 | confirmed | "Future Work", for nodes marked `unmapped` or `refs-mapped`, which are "readings not present in the N1904". |
| 61 | 2.2 | The release "is extracted from the Semantic Dictionary of Biblical Hebrew ... lexical semantic domains"; "to date around 90%" | S16 | confirmed | README, word for word. |
| 62 | 2.2 | The version history says "now at 99%" from version 0.9.2 | S15 (`dictionaries/README.md`) | confirmed | "version 0.9.2 - entries added (now at 99%)". |
| 63 | 2.2 | Entry structure: `Lexicon_Entry` attributes `Id`, `Lemma`, `Version`, `HasAramaic`, `InLXX`, `AlphaPos`; `StrongCodes` H0003 and A0004; `Authors` "Reinier de Blois"; `Contributors`, `AlternateLemmas`, `Notes`, `BaseForms` | S17 | confirmed | Entry אֵב, lines 3–14. The entry also has `MainLinks` and `ContributorNote`. |
| 64 | 2.2 | `LEXMeaning` fields: `Id`, `Indent`, `LEXDomains` (`Code`, `Source`, `SourceCode`), optional collocations, valencies, synonyms and antonyms, `LEXSense` (`DefinitionShort`, `DefinitionLong`, `Glosses`, `Comments`), `LEXReferences` | S17 | confirmed | Entry אֵב and counts in rows 81–82. |
| 65 | 2.2 | `LEXSense` carries `LastEdited`, `LastEditedBy`, `AIGenerated`, `AIGeneratedDate`, `HumanCheckRecommended` | S17 | confirmed | Entry אֵב, each `LEXSense`. |
| 66 | 2.2 | The three senses of אֵב, with their definitions, glosses, domains, `Source` and the collocation בְּאֵב | S17 | confirmed | Entry אֵב, as quoted in R5. |
| 67 | 2.2 point 1 | Only 4 of 16,645 definitions are empty | S17 | confirmed | Recounted: 16,645 senses; 4 empty `DefinitionShort`. |
| 68 | 2.2 point 2 | "A definition begins with '=' before the core statement" | S17 | corrected | 12,301 of 16,645 definitions begin with "="; many extended senses begin "literally: ...; hence: =". Corrected: most definitions begin with "=". |
| 69 | 2.2 point 2 | "►" in 4,170 definitions, "≈" in 1,316, "◄" in 4,440 | S17 | confirmed | Recounted: identical. |
| 70 | 2.2 point 2 | אַב: "= direct male progenitor; ► who normally provides protection, care, instruction, and discipline; ≈ ..." | S17 | confirmed | Entry אַב, first sense. |
| 71 | 2.2 point 2 | The release does not explain the symbols | S16, S15 | confirmed | The README's "Special Encodings" explain `{N:}`, `{L:}`, `{S:}` and `{A:}`, not ►, ≈ or ◄. |
| 72 | 2.2 point 3 | 5,447 of 17,040 domain assignments carry a `Source` domain | S17 | confirmed | Recounted: identical. |
| 73 | 2.2 point 3 | 3,622 definitions contain "literally" | S17 | confirmed | Recounted: identical. |
| 74 | 2.2 point 4 | Entry סתר: Strong's H5641, Aramaic A5642a and A5642b | S17 | confirmed | `StrongCodes` of entry `005188000000000`. |
| 75 | 2.2 point 4 | Eight Hebrew senses: four literal with domain Hide, four extended | S17 | corrected | Three senses have domain Hide ("to be hidden"; "to hide oneself"; "to hide, to conceal"). Five are extended: Non-See, Non-Feel, two Non-Know, Unwilling. Corrected: three literal, five extended. |
| 76 | 2.2 point 4 | The extended senses' definitions; collocation סתר פָּנִים under Non-See and Unwilling; 28 references under Unwilling | S17 | confirmed | "literally: to hide (one's) face; hence: = causative action by which humans cover their face ..." (Non-See); Unwilling has 28 `LEXReference`. |
| 77 | 2.2 point 4 | 2,237 collocations under 2,055 senses | S17 | confirmed | Recounted: identical. |
| 78 | 2.2 point 5 | References use BBBCCCVVVSSWWW; "Words are counted using even numbers only"; words written together count separately | S16 | confirmed | "Special Encodings" section. |
| 79 | 2.2 point 5 | 291,439 references in all | S17 | confirmed | Recounted: identical. |
| 80 | 2.2 point 5 | Deuteronomy 31:17: sense Unwilling on the verb only; פָּנִים carries `SDBH:פָּנֶה:000000:` with an empty domain | S22 | confirmed | `o050310170072` `SDBH:סתר:000007:Unwilling`; `o050310170081` `SDBH:פָּנֶה:000000:`. |
| 81 | 2.2 point 5 | Deuteronomy 31:18: the sense is on two verb forms, "the infinitive and the finite verb" | S22 | corrected | Two consecutive words carry `SDBH:סתר:000007:Unwilling` (`o050310180021`, `o050310180031`). The index gives no morphology, and the library's Macula table is a placeholder file, so their forms were not checked. Corrected: on two consecutive verb words. |
| 82 | 2.2 point 6 | `Indent` 0 for 16,026 senses, 1 for 555, 2 for 60, 3 for 4 | S17 | confirmed | Recounted: identical. |
| 83 | 2.2 point 7 | `LEXValency` 77 (for example "v X"); `LEXSynonym` 5,774; `LEXAntonym` 770 | S17 | confirmed | Recounted: identical. |
| 84 | 2.2 point 8 | No contextual gloss or contextual-domain assignment appears in any entry | S17 | confirmed | No contextual element anywhere in the file. |
| 85 | 2.2 point 8 | The contextual domain table has "235 labels with descriptions" | S19, S05 | corrected | The table in the release has 216 domains, 174 of them with a description. The number 235 is the count of entries in Macula's `domain-label-mapping-2.json`. |
| 86 | 2.2 point 8 | The mapping's `CoreDomain` and `ContextualDomain` values "draw on this table" | S04, S05, S19 | not supported | No file read states which table the numeric codes in the mapping use. |
| 87 | 2.2 point 9 | Every entry has `InLXX="false"` | S17 | confirmed | All 7,943 entries. |
| 88 | 2.2 point 9 | The abbreviation list includes LXX, HALOT and DCH | S16 | confirmed | "LXX Septuagint"; "HALOT Hebrew and Aramaic Lexicon ..."; "DCH Dictionary of Classical Hebrew (Clines)". |
| 89 | 2.2 point 10 | In סתר the Aramaic "pe'al" is a second `BaseForm` with one sense, "= causative action by which one puts an end to the existence of something by damaging it", glossed "to destroy" | S17 | corrected | The second base form and its sense are confirmed. Its part of speech is given only as "verb"; the file does not name the stem. Corrected: drop "pe'al". |
| 90 | 2.2 point 10 | This differs from BDB and HALOT, which put the Aramaic in a separate section | S38 | corrected | For HALOT: "Aramaic words are treated separately at the end of the Hebrew section" (S38, section 2.1). No source on BDB is cited. Corrected: confirmed for HALOT only. |
| 91 | 2.2 point 11 | "Every sense has a last-edited date" | S17 | corrected | 540 of 16,645 senses have an empty `LastEdited`. Corrected: most senses (16,105) carry a last-edited date. |
| 92 | 2.2 point 11 | `AIGenerated` and `HumanCheckRecommended` are "false" for all 16,645 senses | S17 | confirmed | Recounted: all "false". |
| 93 | 2.2 point 11 | "The `Authors` field names the editor" | S17 | corrected | `Authors` names the author of each entry, and it varies: "Reinier de Blois" for אֵב and אַב, "Steve Berneking" for סתר. 7,879 of 7,943 entries name an author. |
| 94 | 2.2 point 12 | Descriptions of "Objects" and "Deities" | S18 | confirmed | "All animate and inanimate entities, both natural and supernatural, ..."; "All supernatural beings and their manifestations." |
| 95 | 2.2 point 12 | "The four top domains are Objects, Events, Referents and Markers" | S18, S05 | corrected | The release's lexical-domain file has three top-level domains: Objects (001), Events (002) and Reference (003). The four labels Objects, Events, Referents, Markers are in Macula's `domain-label-mapping-1.json`. |
| 96 | 2.3 | The Greek README: "a revised and reformatted edition of Johannes Louw's and Eugene Nida's ... (SIL)" | S20 | confirmed | README, word for word. |
| 97 | 2.3 | Each `LEXMeaning` carries `EntryCode`, domain, subdomain, `DefinitionShort`, glosses, comments and word-level references (128,993) | S21 | confirmed | Recounted: 128,993 references. |
| 98 | 2.3 | "449 definitions begin '(an idiom, literally: …)'" | S21 | corrected | 449 short definitions contain "an idiom"; 438 begin "(an idiom, literally". |
| 99 | 2.3 | "361 contain '(a figurative extension of meaning of …)'" | S21 | corrected | 361 short definitions contain "figurative extension of meaning"; 296 contain the bracketed "(a figurative extension of meaning of". |
| 100 | 2.3 | The figurative definitions link to the sense extended | S21 | confirmed | 9.19: "(a figurative extension of meaning of {L:ὄνομα<SDBG:ὄνομα:000000>}[a] 'name,' ...)". |
| 101 | 2.3 | The Greek release never uses the `Source` attribute | S21 | confirmed | `Source` is present but empty throughout. |
| 102 | 2.3 | The seven meanings of ὄνομα: 33.126, 9.19, 33.265, 58.22, 53.62, 94.20, 33.396, with the definitions, glosses and collocations given | S21 | confirmed | Entry ὄνομα, as listed in R5. |
| 103 | 2.4 | de Blois, "The Semantic Structure of Biblical Hebrew", in Loopstra and Sokoloff (eds.), *Foundations for Syriac Lexicography V* (Gorgias Press, 2013), pp. 3–20 | S25 | confirmed | Contents: chapter 1 begins page 3, conclusion page 20; "Copyright © 2013 by Gorgias Press LLC"; "Jonathan Loopstra and Michael Sokoloff, volume editors". |
| 104 | 2.4 | The UBS page says the dictionary "is based on semantic domains, comparable to Louw and Nida's" lexicon; names de Blois as editor "assisted by Prof. Dr Enio R. Mueller" | S26 | confirmed | Page text, word for word. |
| 105 | 2.4 | Sources of meaning: context, etymology, ancient versions, older dictionaries, extra-biblical evidence; "the most reliable source of information regarding the meaning of a word is the context" (p. 4) | S25 | confirmed | Sections 1.1–1.5, pages 4–5; quotation on page 4. |
| 106 | 2.4 | Four basic cognitive domains "for Hebrew events": POSITION, CONNECTION, PERCEPTION, DESCRIPTION (pp. 6–8) | S25 | corrected | The four domains are confirmed (pages 7–8): "the following four basic domains cover the Hebrew semantic field quite adequately". He does not limit them to events; the chapter's focus is "relations". Corrected: four basic domains of Hebrew meaning, applied in the chapter to relations. |
| 107 | 2.4 | The second level of the released Events domain is Description, Position, Connection, Perception | S18 | confirmed | 002001 Description, 002002 Position, 002003 Connection, 002004 Perception. |
| 108 | 2.4 | The grid's axes: physical, non-physical, relation; and state or process, action, causative | S25 | confirmed | Section 2.3, pages 9–10. |
| 109 | 2.4 | "most metaphors are not accidents that happen occasionally, but … a structural part of language" (p. 9) | S25 | confirmed | Page 9. |
| 110 | 2.4 | Case study of שמט: starts from an undisputed use, places other passages by context and by comparison with the ancient versions (pp. 14–20) | S25 | confirmed | "it is always good to start with a meaning that is uncontested" (page 17); the ancient versions are tabled for 2 Samuel 6:6 and 1 Chronicles 13:9 (page 19). |
| 111 | 2.4 | The chapter does not address idioms or use the dictionary's definition symbols | S25 | confirmed | No occurrence of "idiom", ►, ≈ or ◄ in the chapter. |
| 112 | 3.3 | Header: "Proper Nouns in the ESV (+ differences in KJV & NIV) with unique tag ..."; "Lists all forms of the names ..." | S27 | confirmed | Lines 3–4. |
| 113 | 3.3 | The decision rule, and "(?) indicates a decision based on an ambiguity e.g. Jahdai@1Ch.2.47(?)" | S27 | confirmed | Header, word for word. |
| 114 | 3.3 | Records end with an `@Ambiguity=` field | S27 | confirmed | 4,246 occurrences; the Aaron record ends with it. |
| 115 | 3.3 | Record format: "$" separators; header line fields; sub-record lines beginning "–"; a "– Total" line; `@Briefest`, `@Brief`, `@Short`, `@Article` | S27 | confirmed | Field descriptions and records. Sub-records also carry a "STEPBible link for first Refs" column. |
| 116 | 3.3 | The values of "Significance", with the definitions of "LXX addition" and "Mentioned" | S27 | confirmed | Header list, word for word. |
| 117 | 3.3 | The Aaron record: header line, "– Named" with H0175, "– Greek" with G0002 and five New Testament references, "– Total" with "H0175, G0002" | S27 | confirmed | Lines 162–166: Luke 1:5; Acts 7:40; Hebrews 5:4; 7:11; 9:4. |
| 118 | 3.3 | The values of "Type" | S27 | confirmed | "Type: Male, Female, Group, Place, Language, Time ..., Title (of a leader eg Rabbi, Governor), Other". |
| 119 | 3.3 | Counts by type: Male 2,854; Place 1,006; Female 199; Group 88; Supernatural 39; Musical 16; Other 12; Time 10; Title 7; Language 4; Star 4 | S27 | corrected | Counted by the Type field of every record: Female 200 and Time 18 (the eighteen are months and festivals, for example Abib, Passover, Sabbath). The other counts are confirmed. |
| 120 | 3.3 | The seven Title records "are capitalised words that some translations leave untranslated" | S27 | corrected | The seven are Apharsachite, Messiah, Raca, Tarpelite, Asiarch, Candace and Rabbi. The file calls four "Title of a leader", Raca "Title of disrespect", and two a "Word sometimes translated as a title". It does not say they are left untranslated. The two examples R5 quotes are accurate. |
| 121 | 3.3 | Variant abbreviations NA, TR, LXX, LC, LQ, LK, MT, MV, ME | S27 | confirmed | Lines 150–159. |
| 122 | 3.3 | `@Brief`, `@Short`, `@Article` "Adapted from the output by Claude 3 Opus AI in April 2024"; `@Briefest` "frequently missing" | S27 | confirmed | Field descriptions, word for word. |
| 123 | 3.4 | "Disambiguated tagging" lists eight aims, including "Joining together Strong numbers that refer to the same word" and "Separating different meanings of the same word" | S29 | confirmed | Read from the document text embedded in the saved page; section "The aims of Disambiguated tagging", eight aims. |
| 124 | 3.4 | Other aims: joining Hebrew and Aramaic forms of a name, separating people who share a name, separating verb stems | S29 | confirmed | Aims 1, 3 and 7 (the example of aim 1 is Aramaic and Hebrew "Daniel"). |
| 125 | 3.4 | H0639 "can mean 'face', or 'nose' or 'anger'"; H1540 "to uncover" (Qal), "to strip naked" (Piel), "to exile" (Hiphil) | S29 | confirmed | Aims 6 and 7. |
| 126 | 3.4 | "~" is explained because "most differences are due to human tagging" | S29 | confirmed | "'~' before each number shows it is approximate. ... most differences are due to human tagging". |
| 127 | 3.4 | "country" and "planet" were not separated because the distinction is "often uncertain" | S29 | confirmed | "(The meanings of 'country' and 'planet' have not been separated because this is often uncertain." |
| 128 | 3.4 | The document gives no figures and no account of whether sub-meanings were assigned by machine or by hand | S29 | corrected | No figures, confirmed. But the document attributes count differences to "human tagging - mostly judgement calls and sometimes errors", so the tagging was done by people. It gives no fuller account of the procedure. |
| 129 | 3.4 | Multi-word units and idioms are not discussed | S29 | confirmed | No such discussion in the document. |
| 130 | 3.4 | "Using Instances": a method for aligning tags by instance ("_A", "_B"); mismatched counts flagged "for manual checking"; examples Luke 6:48, Mark 14:46, Matthew 7:18, John 1:1 | S30 | confirmed | "If the count in the text is different from the count of upper-case instances, mark it for manual checking." All four examples are present. |
| 131 | 3.4 | TAHOT header: "+" "indicates the same tag also covers the next Hebrew word"; "Conjoin word" "Not yet implemented"; sub-meaning "after ' » ' where appropriate" | S28 | confirmed | Header lines 40, 49, 50. |
| 132 | 3.4 | TAHOT: unique name identifiers; "The ID and the accompanying dStrong number belongs to only one individual ..."; text type "X" for "extra words based on LXX, expressed in Hebrew as in the apparatus of BHS pr BHK" | S28 | confirmed | Header lines 51 and 57. |
| 133 | 3.4 | Instone-Brewer's article: *HIPHIL Novum* 5, no. 2 (2019): 102–125, DOI 10.7146/hn.v5i2.142739 | S31 | confirmed | Page metadata: volume 5, issue 2, pages 102–125, that DOI. |
| 134 | 3.4 | R4 section 5.1 cites the article as "2.2" | S47 | confirmed | R4, line 258: "*HIPHIL Novum* 2.2 (2019) 102–125". |
| 135 | 4.2 | The Hebrew University record confirms *Revue Biblique* 83.4 (1976) 529–544 and the 1999 reprint; it has no abstract | S32 | unread | The saved page is a browser check ("Enable JavaScript and cookies to continue"), not the record. |
| 136 | 4.2 | Tov's "Some Thoughts on a Lexicon of the LXX" appears in BIOSCS 9 (1976), hosted by the society | S33 | confirmed | Volume contents: "Some Thoughts on a Lexicon of the LXX ... Emanuel Tov", page 14. |
| 137 | 4.2 | Rösel's essay contains no account of "Three Dimensions" | S34 | unread | Not downloaded (index: "HTTP 000"). |
| 138 | 4.2 | Whittle's thesis contains no account of "Three Dimensions" | S35 | confirmed | All 418 pages read by text search: no occurrence of "Dimensions" or of "Greek Words and Hebrew Meanings". |
| 139 | 4.2; 9 | Tov's 2016 essay (*Textus* 26) contains no account of it | S36 | confirmed | "[Textus 26 (2016)]"; the essay concerns the textual transmission of the Torah and has no such account. |
| 140 | 4.3 | Aim: "recovering the meanings of the words in the translation which were intended by the translator" (p. 23) | S33 | confirmed | Present in the scanned text, which is damaged by optical character recognition ("aims at Jte.c.ovelU.ng .the. me.a.n.i.ng.6 ... .intended by the tMMUtoJt"). The page numbers given in R5 could not be checked exactly in the two-column scan. |
| 141 | 4.3 | "The main purpose of the lexicon is to record those meanings … which probably were intended by the translators" (p. 42) | S33 | confirmed | "The main purpose of the lexicon is to reoord those mea.n.ing.6 ..." (damaged scan). |
| 142 | 4.3 | Two levels: "should describe the meanings of LXX words on two different levels"; the first "relates to the meaning of the word before it entered the LXX"; the second "refers to the stage when the word came to be used as a stereotyped equivalent" | S33 | confirmed | "The first level of notation relates to the rreaning of the word before it"; "The second level or di.nension refers to the stage when the word came to be used. as a ... stereotyped equivalent". |
| 143 | 4.3 | Stereotyped rendering: "a rendering which represents a certain Hebrew word" in most of its occurrences | S33 | confirmed | "A stereotyped rendering may be defined as a rendering which represents ... a certain Hebrew W)rd in the majority of its occurrences". |
| 144 | 4.3 | διαθήκη: the translators "hardly used the Greek noun for other Hebrew words", so its meaning "would have to be expressed as berit" | S33 | confirmed | "the translators hardly used the Greek noun for other Hebrew words"; "the lexical rreaning of, e.g., cU.a:theke, has to be expressed as beill" (damaged scan; wording "has to be"). |
| 145 | 4.3 | "ideally, we might expect statistical data to show clearly ... main equivalent", but they "need to be used with great caution" | S33 | confirmed | "Ideally, we might expect statistical data to shew clearly that the Greek I word in question is the main equivalent"; "to be used with great caution". |
| 146 | 4.3 | Etymologizing renderings: "depends on the recognition of the etymologizing process"; "must be indicated as such"; "that meaning of the Hebrew word which the translator had in mind" | S33 | confirmed | All three phrases present (damaged scan). |
| 147 | 4.3 | Entry contents: Hebrew equivalents when "the Hebrew word expresses best the content"; "Lexical Hebraisms", "LXX neologisms", "Specific statistical details", "Full coverage ... concordance"; the card records "either the one found in the MT or the presumed one" | S33 | confirmed | All present: "Its Hebrew equivalent, either the one found in the MI' or the presUllEd one, if this can be reconstructed satisfactorily." |
| 148 | 5.2–5.3 | Danker: "The etymological feature, enclosed in square brackets, includes a gloss or translation equivalent, ordinarily one word" (p. v) | S37 | confirmed | Preface, page v. The sentence continues "for terms outside the New Testament vocabulary". |
| 149 | 5.3 | Samples: "[Heb. 'father of a multitude']" under Ἀβραάμ, "[Aram.]" under ἀββά, "[Heb.]" under Ἁγάρ; the preface does not mention the Septuagint | S37 | confirmed | Sample pages; no occurrence of "Septuagint" or "LXX" in the seven pages. |
| 150 | 5.3 | Each meaning unit is "introduced by a defining phrase or statement of meaning in light font within single quotation marks"; the bold-italic gloss may serve as the meaning (p. vi) | S37 | confirmed | Preface, page vi. |
| 151 | 5.3 | "Special phrases in the Greek text may be included and rendered in italics (ἀγανακτέω, κολλάω)" (p. vi) | S37 | confirmed | Preface, page vi. |
| 152 | 5.3 | In ἀβαρής and ἀγαλλιάω, phrases stand after the definition and before the references | S37 | corrected | ἀβαρής has no defining statement: the phrase follows the gloss and precedes its one reference (2 Corinthians 11:9). In ἀγαλλιάω the phrase follows other references and precedes its own (John 5:35). Corrected: a phrase stands after the gloss or definition, followed by the reference it illustrates. |
| 153 | 5.2 | Mounce's page has no sample entry | S39 | confirmed | The page gives product details and publisher's descriptions. It quotes one definition of ἐπίσκοπος as an example, not an entry. |
| 154 | 5.2 | A Scribd copy and a mirrored journal PDF could not be reached | none | unread | No address is given in R5 and none is in the library. |
| 155 | 5.3 | Ferris: bold primary glosses; cognates and extra-biblical usage "may be instructive but not determinative"; "A dagger (†) marks an entry that cites all occurrences of the word"; derived forms have alphabetical entries; Aramaic at the end | S38 | confirmed | Sections 2.1–2.4. The guide's wording is "an entry marked by a † cites all occurrences of the word". |
| 156 | 5.3 | The guide does not describe how senses, phrases or the Septuagint appear | S38 | confirmed | Not described. |
| 157 | 5.4 | HALOT is arranged alphabetically, with derived forms entered separately | S38 | confirmed | "HALOT uses alphabetical arrangement of both the shoresh and any derived forms. In most cases, derived words have an alphabetical entry of their own" (section 2.1). |
| 158 | 5.4 | HALOT lists every occurrence only for dagger entries; "for other entries the references are a selection" | S38 | corrected | The guide says only that dagger entries cite all occurrences. It says nothing of other entries. Corrected: the selective citation of other entries is an inference. |
| 159 | 6.1 | The OpenText.org v0.11 annotations "that were given to Logos Bible Software ... in 2005", migrated by Christopher Land and moved to Nestle-Aland 28 | S40 | confirmed | README "History"; the base text was corrected by Land "and Ryder Wishart". |
| 160 | 6.1 | Editors Porter, O'Donnell and Reed; licence CC BY-SA 4.0 | S40 | confirmed | File header `<editor>` elements; LICENSE.md "Attribution-ShareAlike 4.0 International". |
| 161 | 6.1 | Clause, word group and word levels; word-group functions head, definer, qualifier, specifier, relator; clause functions subject, predicator, complement, adjunct, connector, addressee, conjunction | S40 | confirmed | README ("'cl'= clause and 'wg' = wordgroup") and the Philemon file's `function` values. |
| 162 | 6.1 | "For discontinuous units, @next and @prev have been used ..." | S40 | confirmed | README, word for word. |
| 163 | 6.1 | Words carry `domains` and `subdomains`; Philemon has 93.294, 37.117 and "93.387 53.82" | S40 | confirmed | All three values present. |
| 164 | 6.1 | Context trees from OpenText 2.0: `turn` ("each time someone speaks"), `seg`, `move`; projected speech in a distinct turn; "up to 4 levels"; Mark 1:2–3; `clearId` matches Macula Greek; "manually reviewed at least once" | S41 | confirmed | README, all quoted phrases present. |
| 165 | 6.1 | OpenText keeps the Macula word identifiers, so OpenText, Macula and the matrix can share them | S40, S41 | corrected | Only the context-annotation files carry `clearId`. The `GNT_annotation_v1.0` files use their own identifiers (for example `NA28.Phlm.1.1.w1`). |
| 166 | 6.1 | The OpenText website and its GitHub Pages site were not reachable | none | unread | No address is given in R5 and none is in the library. |
| 167 | 6.2 | Per-word index fields: `LexicalLinks`, `ThematicLinks`, `TextualLinks`, `ImageLinks`, `MapLinks`, `ArticleLinks`, `SectionLinks` | S22 | confirmed | Every record has these keys and `ID`. |
| 168 | 6.2 | In Genesis 15,964 of 16,010 words have one lexical link and 46 have two | S22 | confirmed | Recounted: identical. |
| 169 | 6.2 | `ThematicLinks` such as "Flora:5.1.2"; `TextualLinks` such as "HOTTP0", pointing to the Hebrew Old Testament Text Project | S22, S24 | confirmed | Values present; S24 is the "Preliminary and Interim Report for the Hebrew Old Testament Text Project (HOTTP)". |
| 170 | 6.2 | Parallel passages: "numberings mark the words that have a more or less exact match"; 0 none, 1 partial, 2 full; higher digits add line-break hints | S23 | confirmed | README, as quoted. |
| 171 | 6.2 | For a New Testament quotation, "the actual text that is quoted is from ... the Septuagint (LXX). So the numbering applies to the LXX words, not the Hebrew." | S23 | confirmed | README, word for word. |
| 172 | 6.2 | 2,193 passage groups, 249 joining Old and New Testament passages | S23 | confirmed | Recounted: identical. |
| 173 | 6.2 | The dataset "does record the fact that a quotation follows the Septuagint, by numbering the Septuagint words" | S23 | corrected | The README states one convention for all such passages: the Old Testament numbering "applies to the LXX words". The dataset does not record, passage by passage, what form of text a quotation follows. |
| 174 | 6.3 | Open Scriptures Hebrew Bible word attributes `lemma`, `morph`, `id`; the `id` is "a unique, immutable id for every word in the Hebrew Bible", meant to let software "easily associate other data with particular words" | S42 | confirmed | "Word tag attributes", word for word. |
| 175 | 6.3 | Macula has taken over the Open Scriptures morphology | S01 | confirmed | `morph`: "Copy of the code OSHB used for parsing the Hebrew text". |
| 176 | 6.3 | The project has no sense layer and no expression layer | S42 | confirmed | The README describes only the three word attributes. |
| 177 | 6.4 | Silva's essay, 10 November 2014: dictionaries "may reinforce our tendency to view words as isolated entities"; it does not describe the sections of an article | S43 | confirmed | Page, as quoted; the page is an excerpt that does not describe article structure. |
| 178 | 6.5 | The Logos product page "redirected to a sign-in page" | S44 | corrected | The saved page is the product page itself. It says "This reverse interlinear aligns Rahlfs' edition of the Septuagint with the Lexham Hebrew Bible" (Chip McDaniel, Lexham Press, 2009) and describes no method. |
| 179 | 6.5 | The Logos forum thread concerns the English-Greek interlinear of the *Lexham English Septuagint*; Brannan calls it "a work in progress" | S45 | unread | The saved page is a browser check ("Enable JavaScript and cookies to continue"). |
| 180 | 6.8 | The InterVarsity Press excerpt is *The Authority of the Septuagint* (2025) and has no "How to Use" section | S46 | confirmed | "Copyright © 2025 edited by William A. Ross and Gregory R. Lanier"; no such section. |
| 181 | 4.3; 7 | Tov, "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings" | none | unread | Copyrighted essays; not consulted. |
| 182 | 5; 7 | BDAG, HALOT itself, DCH (sample entries) | none | unread | Copyrighted works; not consulted. |
| 183 | 6.4; 7 | NIDNTTE article structure | none | unread | Copyrighted work; not consulted. |
| 184 | 6.6; 7 | HALOT and Vogt on Aramaic cognates | none | unread | Copyrighted works; not consulted. |
| 185 | 6.7–6.8; 7 | United Bible Societies Handbooks; book-length studies of conceptual metaphor; Mettinger; Barr, *The Semantics of Biblical Language*; the InterVarsity Press "How to Use This Dictionary" | none | unread | Not consulted (copyrighted, or not identified by address). |
| 186 | 7 | The MARBLE site needs JavaScript | none | unread | No address is given in R5 and none is in the library. |

## Counts

| Verdict | Rows |
|---|---|
| confirmed | 143 |
| corrected | 29 |
| not supported | 1 |
| unread | 13 |
| total | 186 |
