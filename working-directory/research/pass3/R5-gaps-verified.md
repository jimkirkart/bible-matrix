# R5, verified. Gap report: closing the gaps left by R1 to R4

This is the verified version of `R5-gaps.md`. Every statement below that rests on a source was checked against the local copy of that source in the shared library (`/mnt/project-files/sources/`). The checks are recorded row by row in `R5-gaps-ledger.md`, and the row numbers are given in brackets. Statements the sources did not support have been removed. Corrected statements appear only in their corrected form. Works that could not be read are marked **not consulted**. The original report is unchanged.

## 0. Scope, method and limits

### 0.1 What this report does

Four earlier reports list sources they could not read: R1 (lexicons), section 0 and closing remarks; R2 (expressions), section 4; R3 (titles, names and concepts), "Gaps in this research"; R4 (cross-language), section 6. This report takes each gap in turn. For each it states what was read, what was found, and whether the finding confirms, corrects or adds to the earlier report, with the requirement it bears on.

### 0.2 Sources and how they were read

All sources were read from the shared library. The GitHub repositories are kept there as clones at these commits [1]:

| Repository | Commit | Date of commit |
|---|---|---|
| Clear-Bible/macula-hebrew | 47db250 | 24 April 2026 |
| Clear-Bible/macula-greek | 8423afe | 7 July 2026 |
| STEPBible/STEPBible-Data | 5de0a47 | 2 November 2026 |
| ubsicap/ubs-open-license (United Bible Societies) | cead258 | 22 December 2026 |
| OpenText-org/GNT_annotation_v1.0 | fbbe894 | 1 October 2018 |
| OpenText-org/context-annotation | d9f159c | 27 February 2023 |

Some Macula files are not in those clones, which hold only part of each repository. They were downloaded once for this verification from the same repositories and added to the library index: the Hebrew `mappings/README.md` and `mappings/lowfat-macula-hebrew.xquery`, and the Greek `sources/MARBLE/SDBG/README.md`, `sdbg-domains-glosses.xml` and `sources/door43/` files.

Counts were made by short programs that count the records of a given kind. Every judgement was made by reading the records.

Copyrighted works that the project does not own were not consulted: the Bauer–Danker Greek lexicon (BDAG), Koehler and Baumgartner's *Hebrew and Aramaic Lexicon of the Old Testament* (HALOT), the *Dictionary of Classical Hebrew* (DCH), the *New International Dictionary of New Testament Theology and Exegesis* (NIDNTTE), Barr's *The Semantics of Biblical Language*, Tov's essays "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings", Mettinger's monograph, Vogt's Aramaic lexicon, and the United Bible Societies Handbooks.

### 0.3 A discovery that changes several gaps at once

The United Bible Societies have released the Semantic Dictionary of Biblical Hebrew (SDBH) and a semantic dictionary of the Greek New Testament as open data in the repository ubsicap/ubs-open-license. The licence is the Creative Commons Attribution-ShareAlike 4.0 licence (CC BY-SA 4.0) [2]. The same repository holds a per-word index of the Hebrew text and a database of parallel passages, which includes Old Testament quotations in the New Testament [3]. These files let the SDBH be read at first hand, entry by entry (sections 2 and 6.2).

---

## 1. Macula Hebrew and Macula Greek: field documentation, and how sense, domain and referent codes were assigned

### 1.1 The gaps

- **R1, section 1.12.** How the SDBH sense codes were attached to single Hebrew words, and the method behind the Louw-Nida codes on Greek words.
- **R2, section 1.10.** Whether a Louw-Nida idiom number is carried on each word of the idiom.
- **R3, section 1.14.** Whether the Greek file shows which individual a shared name designates.
- **R4, section 6, item 4, and section 5.2.** The Macula field documentation, in particular any Septuagint correspondence field.

### 1.2 What was read

Macula Hebrew: the documentation by Randall Tan and Andi Wu, "MACULA Hebrew Treebank for Open Scriptures Hebrew Bible" (31 March 2022); `sources/README.md`; `mappings/README.md` by Rick Brannan (4 April 2024); `mappings/lowfat-macula-hebrew.xquery`; `sources/door43/UTN-figures-of-speech-OT.tsv`; `sources/MARBLE/SDBH/` (`sdbh-senses.xml`, `macula-marble-domains.xml`, `domain-label-mapping-1.json`, `domain-label-mapping-2.json`); and the lowfat file for Genesis 1.

Macula Greek: `SBLGNT/README.md`; `SBLGNT/tsv/macula-greek-SBLGNT.tsv`; `sources/MARBLE/SDBG/README.md` and `sdbg-domains-glosses.xml`; `sources/door43/README.md` and `figures-of-speech/UTN-figures-of-speech-NT.tsv`.

### 1.3 What was found

**(a) The Septuagint field exists, and its makers call it unchecked.** Section 2.1 of the Hebrew documentation defines `Greek` and `GreekStrong`. They give the Greek of each Hebrew word "through a tentative alignment to the Septuagint". The `Greek` field is blank when "the Hebrew word didn't get translated in the Septuagint; or (2) it failed to be aligned". Of both fields the documentation says: "This data has never been manually checked and is released as a starting point for further work." [4–6]

At Genesis 1:1 the `greek` value for רֵאשִׁית (*rēʾšît*, "beginning") is "ἀρξῇ" [7]. That spelling is not a Greek word form; the expected form is ἀρχῇ. Macula Greek has no Septuagint field [8].

**(b) Clear's own sense numbers were made by machine and never checked.** `SenseNumber` is a "Tentative probabilistic grouping of the different senses of the Hebrew word". The grouping "is created by a data-driven clustering algorithm where the granularity can be adjusted". It "is token-based rather than type-based". "This data has never been manually checked." [9] Function words and certain high-frequency words, such as the verb "to be", have the value 0 [10].

**(c) Referents were checked by hand; semantic frames only in part.** `Ref` (pronoun antecedents) and `SubjRef` (implied subjects of verbs) are each a "Manually-checked dataset". `Frame` (agent and patient) is a "Partially checked, tentative dataset" modelled on the PropBank project [11].

**(d) The SDBH senses come from MARBLE. Clear carried them across by aligning word identifiers.** MARBLE is the United Bible Societies platform behind the SDBH and its Greek counterpart [14].

- `sources/MARBLE/SDBH/sdbh-senses.xml` is Macula's copy of SDBH sense labels, kept in the folder of source data "as modified for inclusion into MACULA". It is keyed by MARBLE word identifiers. No file states that it is itself a United Bible Societies release [12]. Each label has the form `SDBH:lemma:sense-number:domain`; the first is `SDBH:רֵאשִׁית:000000:Begin` [13].
- `macula-marble-domains.xml` pairs each Macula word identifier (`maculaId`) with a MARBLE identifier (`marbleId`). It carries `SDBH`, `LexDomain`, `CoreDomain` and `ContextualDomain` values [15]. It bears no date.
- Brannan's `mappings/README.md` documents a separate mapping, rebuilt in 2024, in the `mappings/` folder. That mapping "maps between `xml:id` in the Macula Hebrew data and MARBLE (UBS) identifiers" [16]. Pairs "may be one-to-one, one-to-many, many-to-one, or many-to-many" [17]. Unmapped MARBLE identifiers are marked `kethiv`, `qere` or `subsumed-article` [18]. (The Kethiv is the written Hebrew text; the Qere is the reading the scribes marked to be read instead.) Of "over 420,000" alignment units, 29 differ in their consonants, and the README lists them [19].

So the senses were assigned to words in MARBLE, and Clear carried them across by aligning word identifiers, not by matching verse references to lemmas [20].

The United Bible Societies' own per-word index (section 6.2) carries largely the same assignments on Macula identifiers, but the sense numbers and labels often differ. In Genesis, 10,781 of 16,010 index records carry exactly the labels of `sdbh-senses.xml`. Another 1,796 have the same lemmas with a different sense number or domain label. At Genesis 1:2, for example, רוּחַ has `000004:Air` in one file and `000003:Air` in the other [21].

**(e) Two or more senses on one Hebrew word are already in the MARBLE data.** In `sdbh-senses.xml` the word records carry these numbers of senses [22]:

| Senses on the word | Word records |
|---|---|
| none | 23,251 |
| one | 226,824 |
| two | 1,640 |
| three | 67 |
| four | 4 |

The doubled senses appear in the per-word index too. At Genesis 1:2, רוּחַ (*rûaḥ*, "wind, spirit") carries two senses in both files [23]. No file says whether two senses on a word are alternatives or are both intended [24].

**(f) In the Greek data, two codes on one word can be a word sense plus an idiom sense.** The United Bible Societies Greek dictionary (section 2.3) records an idiom with the Louw-Nida number 33.396: "(an idiom, literally: to throw out the name) to insult or slander". Its collocation is ἐκβάλλω τὸ ὄνομα (*ekballō to onoma*, "throw out the name") [25].

In the Macula SBLGNT file, at Luke 6:22 [26–28]:

- word 15, ἐκβάλωσιν (*ekbalōsin*, "they throw out"), has 33.396 alone;
- word 17, ὄνομα (*onoma*, "name"), has "33.126 33.396". 33.126 is the word's own sense, "the proper name of a person or object". 33.396 is the idiom's sense;
- the article τὸ between them keeps its own code, 92.24.

The second idiom in the same entry, 53.62, has the collocation ὀνομάζω τὸ ὄνομα κυρίου ("name the name of the Lord"). At 2 Timothy 2:19, 53.62 is on ὀνομάζων (word 23) and on ὄνομα (word 25), each alone. κυρίου (word 26) carries its own code, not 53.62 [29].

So in Macula Greek an idiom's number is given to some of its content words, not necessarily all. A word may also keep its own sense and so carry two numbers [30]. Nothing in the file says which kind of double code a word has: two alternatives, or a word sense plus an idiom sense. In the whole SBLGNT file, 2,396 words carry more than one Louw-Nida value [31].

**(g) Lettered Louw-Nida numbers distinguish individuals who share a name.** The SDBG file `sdbg-domains-glosses.xml` gives Ἰούδας (*Ioudas*) ten numbers: 93.173a to 93.173h, 93.174 and 93.488. Their glosses are "Judas" (93.173a–f) or "Judah" (the rest). (SDBG is the Semantic Dictionary of Biblical Greek.) [32] The same lettered numbers appear in the Macula SBLGNT file: Matthew 1:2, word 14, has 93.173h, glossed "Judah"; Matthew 10:4, word 5, has 93.173a, glossed "Judas" [33]. So the Greek file does say which individual a shared name designates, wherever Louw-Nida or SDBG separate the individuals. It has no register of persons with relations of the kind the STEPBible list of proper names (TIPNR) has [34].

**(h) SDBG adds senses that Louw-Nida lacks, some of them multi-word.** In `sdbg-domains-glosses.xml`, 311 words carry an SDBG sense with no Louw-Nida number [35]. The glosses include "in the name of, by/with/on the authority of" on ὄνομα and "building stone" on λίθος (*lithos*, "stone") [36]. The United Bible Societies Greek dictionary has 22 meanings numbered in a series 94.1–94.22. These overlap with the unnumbered SDBG senses but do not coincide with them [37]. The release's own domain table ends at domain 93 [38]. Two meanings in the dictionary have no number at all [39]. The meaning "in the name of" (94.20) has no definition and no domain, only glosses and the collocation ἐν τῷ ὀνόματι (*en tō onomati*, "in the name") [40].

**(i) The SDBH code numbers differ between files.** The same Hebrew entries carry different numbers in three files [41, 42]:

| File | רֵאשִׁית (*rēʾšît*) | רוּחַ (*rûaḥ*) |
|---|---|---|
| Macula Hebrew Genesis 1 lowfat file | 006653… | 006718… |
| Macula Hebrew `macula-marble-domains.xml` | 006652… | 006717… |
| United Bible Societies open dictionary | 006658… | 006723… |

Brannan's README says, of MARBLE word identifiers, that they "had some changes", and that the mapping had to be re-created for that reason [43]. The Genesis 1 lowfat file has no `contextualdomain` attribute, so the `ContextualDomain` values of `macula-marble-domains.xml` do not appear in it [44]. (The other lowfat files are not in the library and were not checked [45].) The `LexDomain` values also differ: at Genesis 1:2 the lowfat file has `001001001 001006001`, and the mapping has `001001001 001001001>001006001` [46]. The per-word index names the lemma in each label, for example `SDBH:רוּחַ:000003:Air` [47]. Such a label still depends on the order of senses in its release.

**(j) A ">" between two lexical domains marks an extension of meaning.** In `macula-marble-domains.xml`, 35,466 of 214,988 records have a `LexDomain` of the form "A>B" [48]. At Genesis 1:2, "001001001>001006001" is "Deities > Air" [49]. The United Bible Societies contextual-domain file explains the notation in its entry "Action": "This contextual domain is only used in extensions of meaning, such as Body > Action. It covers cases where a part of the body is used to denote the action that it performs." [50] The open dictionary records the same thing as a `Source` attribute on the domain [51].

**(k) Macula holds a figures-of-speech file from unfoldingWord.** The `sources/door43` folders hold the rows of the unfoldingWord *Translation Notes* that start with "figs-" [52].

- **New Testament.** 18,229 rows, each with the Greek quotation (`OrigQuote`), an occurrence number (`Occurrence`) and the figure type [53]. The most frequent types are `figs-explicit` (2,755), `figs-metaphor` (2,679), `figs-activepassive` (2,080), `figs-metonymy` (1,468), `figs-abstractnouns` (1,307) and `figs-idiom` (1,102) [54].
- **Old Testament.** 27,286 rows, of which 5,112 carry a Hebrew quotation [55].

Neither the Genesis 1 lowfat file nor the Hebrew lowfat-building script refers to these rows. The other lowfat files and scripts were not read [56]. The rows are tied to spans of original-language text by quotation and occurrence number, not to word identifiers.

**(l) Nothing read documents how the Greek Louw-Nida codes were assigned word by word.** The SDBG README says that SDBG "provides word-sense assignments for each word occurrence in the Greek New Testament" [57]. The Greek dictionary's README says its list of references "was created and kindly made available by the Summer Institute of Linguistics (SIL)" [58]. Neither says whether the work was done by reading or by machine [59]. The SBLGNT README lists, as future work for readings not present in the Nestle 1904 edition: "Supply Louw-Nida references where LN attribute is missing" [60].

### 1.4 What this confirms, corrects or adds

- **R1 section 1.12, inference about the transfer: corrected.** The SDBH senses were assigned to words in MARBLE, and Clear carried them across by aligning word identifiers, with documented exceptions. The double codes are already in the MARBLE data. This strengthens **R1 requirement R4**: no source says whether two senses on one word are alternatives. It bears on **R1 requirement R5**: referents were checked by hand; frames were partly checked; Clear's sense numbers and the Septuagint field were made by machine and never checked.
- **R1 requirement R14 and R4 requirement R2: confirmed, with a warning.** Macula Hebrew links each Hebrew word to a Septuagint word, but its makers call the link tentative and unchecked. It is a machine proposal in the sense of **R1 requirement R5**, and it has no field for the kinds of correspondence that **R4 requirement R4** asks for.
- **R1 requirement R16: added to.** Macula's word identifiers are stable. The SDBH sense numbers are not: they differ across three files. The matrix should store an outside sense code together with the release it came from, and never use such a code as a permanent key.
- **R1 requirement R10 and R2 requirement R7: added to.** The SDBH marks an extended meaning against the domain of the meaning it extends ("A>B").
- **R2 section 1.10: answered, in a qualified form.** A Louw-Nida idiom number is carried on some of the idiom's content words (in the two idioms examined, the verb and the noun "name"), not necessarily on all.
- **R2 requirement R24: qualified.** The word-level sense data contain expression meanings, as numbers spread over some words of the expression. Macula's sources also contain unfoldingWord figure records tied to Greek spans. What is missing is an expression unit: an identifier for the expression, its span as one record, and a way to tell an expression sense from an alternative. The expression layer must be built by reading. The existing codes can be used to find candidate expressions.
- **R3 requirement R25: the trace needs correcting; the requirement stands.** Multiple values are not always alternatives. The matrix must keep three situations apart: (1) undecided between senses; (2) a word sense together with the sense of an expression the word belongs to; (3) a word belonging to two expressions at once.
- **R3 section 1.14: corrected.** The Greek file names the individual a shared name designates, through lettered Louw-Nida numbers. This bears on **R3 requirements R16 and R20**.
- **R2 requirement R14: confirmed and added to.** The unfoldingWord rows fix a span by quotation and occurrence number. Such a span cannot be checked against word identifiers without a further alignment step.

---

## 2. The Semantic Dictionary of Biblical Hebrew and the Greek dictionary, read as open data; de Blois's own account of the method

### 2.1 The gaps

- **R1, sections 0 and 1.4.** De Blois's current statement of the SDBH framework; the domain codes, which R1 found "opaque" without the dictionary's tables.
- **R2, sections 1.6 and 4**, which depend on the same sources.

### 2.2 The Hebrew dictionary as released

**What was read.** `README.md`, `dictionaries/README.md` and `dictionaries/hebrew/README.md`; `UBSHebrewDic-v0.9.4-en.XML`; `UBSHebrewDicLexicalDomains-v0.9.4-en.XML`; `UBSHebrewDicContextualDomains-v0.9.4-en.XML`.

The README says the release "is extracted from the **Semantic Dictionary of Biblical Hebrew** … and contains the lexical analysis for each available entry, with definitions, glosses, all Scripture references, and lexical semantic domains", and that "to date around 90% of all words found in the Old Testament are included" [61]. The version history says "now at 99%" from version 0.9.2 [62].

**Structure of an entry.** The first entry, אֵב (*ʾēb*, "blossom"), shows it [63–66]:

- `Lexicon_Entry` has the attributes `Id`, `Lemma`, `Version`, `HasAramaic`, `InLXX` and `AlphaPos`. Inside it are `StrongCodes` (here H0003 and A0004), `Authors` (here "Reinier de Blois"), `Contributors`, `AlternateLemmas`, `MainLinks`, `Notes`, `ContributorNote` and `BaseForms`.
- Each `BaseForm` has a part of speech and its `LEXMeanings`.
- Each `LEXMeaning` has an `Id` and an `Indent` level; one or more `LEXDomains`, each with a `Code`, a `Source` and a `SourceCode`; optional `LEXCollocations`, `LEXValencies`, `LEXSynonyms` and `LEXAntonyms`; a `LEXSense` with `DefinitionShort`, `DefinitionLong`, `Glosses` and `Comments`; and `LEXReferences`.
- `LEXSense` carries `LastEdited`, `LastEditedBy`, `AIGenerated`, `AIGeneratedDate` and `HumanCheckRecommended`.

The three senses of אֵב are: "= part of a plant or tree that is typically surrounded by brightly colored petals and will eventually develop into a fruit" ("blossom", "flower"; domain Vegetation); "= part of a plant or tree that carries the seed and is often edible" ("fruit"; domain Fruits, `Source="Vegetation"`); "= state in which a plant or tree has developed blossoms" ("blossom"; domain Stage, `Source="Vegetation"`, collocation בְּאֵב, "in blossom").

**What the release shows about the method.**

1. **The sense is defined, not only glossed.** Only 4 of 16,645 definitions are empty [67].
2. **Definitions follow a notation.** Most definitions (12,301 of 16,645) begin with "=" before the core statement [68]. Further parts are introduced by "►" (4,170 definitions), "≈" (1,316) and "◄" (4,440) [69]. The entry אַב (*ʾab*, "father", Aramaic) has: "= direct male progenitor; ► who normally provides protection, care, instruction, and discipline; ≈ is usually regarded with respect and associated with wisdom, security, and comfort" [70]. In the examples read, "◄ as if …" states the picture behind an extended meaning. The release does not explain the symbols [71], and their key was not found (section 7).
3. **Extended meanings are recorded against the meaning they come from.** 5,447 of 17,040 domain assignments carry a `Source` domain [72]. Many such definitions take the form "literally: …; hence: = …"; 3,622 definitions contain "literally" [73].
4. **Idioms are senses of a head word, with the multi-word form as a collocation.** The entry סתר (*str*, "hide"), Strong's H5641 with Aramaic A5642a and A5642b [74], has eight senses for the Hebrew verb. Three have the domain Hide: "to be hidden", "to hide oneself", and "to hide, to conceal". Five are extended, each with its own domain and `Source="Hide"` [75, 76]:
   - Non-See: "literally: to hide (one's) face; hence: = causative action by which humans cover their face in order to be unable to see or be seen", with the collocation סתר פָּנִים (*str pānîm*, "hide face");
   - Non-Feel: "literally: to be hidden; hence: = state by which the effect of something is not perceived physically";
   - Non-Know, two senses, with "◄ as if it were physically hidden" and "◄ as if by physically hiding it";
   - Unwilling: "literally: to hide (one's) face (from someone); hence: = action by which a deity does not engage with people …", with the same collocation and 28 references.

   The same two-word expression is thus recorded under two senses. The expression is not an entry of its own. In the whole release, 2,237 collocations are recorded under 2,055 senses [77].
5. **Senses are assigned to words, not only to verses.** References have the form BBBCCCVVVSSWWW (book, chapter, verse, segment, word). "Words are counted using even numbers only", and Hebrew words written together count as separate words [78]. There are 291,439 references [79]. In the per-word index, at Deuteronomy 31:17, the sense Unwilling is on the verb only, and the noun פָּנִים (*pānîm*, "face") has its own label, `SDBH:פָּנֶה:000000:`, with an empty domain [80]. At Deuteronomy 31:18 the sense is on two consecutive verb words [81]. The expression sense sits on the verb, not on the whole span.
6. **Sense hierarchy is recorded.** `Indent` is 0 for 16,026 senses, 1 for 555, 2 for 60 and 3 for 4 [82].
7. **Construction and lexical relations are recorded, sparsely.** `LEXValency` occurs 77 times (for example "v X"), `LEXSynonym` 5,774 times and `LEXAntonym` 770 times [83].
8. **Contextual meanings are not in this release.** No entry has a contextual gloss or contextual-domain assignment [84]. The contextual-domain table is included, with 216 domains, 174 of them described [85]. Per-word contextual domains are found only in Macula's `macula-marble-domains.xml` (section 1.3 (d)).
9. **The Septuagint field is unused.** Every entry has `InLXX="false"` [87]. The abbreviation list includes LXX, HALOT and DCH [88], so these are cited in notes. No Greek equivalents are recorded as data.
10. **Aramaic is a separate base form inside the same entry.** In סתר the Aramaic verb is a second `BaseForm` with one sense, "= causative action by which one puts an end to the existence of something by damaging it", glossed "to destroy" [89]. HALOT, by Ferris's account, treats Aramaic words "separately at the end of the Hebrew section" [90].
11. **Provenance is recorded per sense.** Most senses (16,105 of 16,645) carry a last-edited date [91]. The flags `AIGenerated` and `HumanCheckRecommended` are present and are "false" for all senses [92]. The `Authors` field names the author of each entry, which varies: Reinier de Blois for אֵב and אַב, Steve Berneking for סתר [93].
12. **The lexical domains are defined.** Each domain has a label, a description and a level. "Objects": "All animate and inanimate entities, both natural and supernatural, either created or pre-existent before creation, either as part of the natural world or human-made". "Deities": "All supernatural beings and their manifestations." [94] The release has three top-level domains: Objects, Events and Reference. (Macula's label file lists four: Objects, Events, Referents and Markers.) R1 reported the early article's Objects, Events and Relationals [95].

### 2.3 The Greek dictionary as released

**What was read.** `dictionaries/greek/README.md`; `UBSGreekNTDic-v1.1-en.XML`; `UBSGreekNTDicLexicalDomains-v1.1-en.XML`.

The README calls the dictionary "a revised and reformatted edition of Johannes Louw's and Eugene Nida's **Greek-English Lexicon of the New Testament Based on Semantic Domains** … amplified with an exhaustive list of Scripture references for each lexical meaning, which was created and kindly made available by the Summer Institute of Linguistics (SIL)" [96].

**Structure.** Each `LEXMeaning` carries the Louw-Nida number as `EntryCode`, a domain and subdomain, `DefinitionShort`, glosses, comments and word-level references (128,993 in all) [97].

**Idioms and figurative extensions** are marked in the definition text. 449 short definitions contain "an idiom", 438 of them beginning "(an idiom, literally" [98]. 361 contain "figurative extension of meaning", 296 of them in the bracketed form "(a figurative extension of meaning of …)" [99], with a link to the sense extended [100]. The idiom's form is given as a collocation. The Greek release never fills the `Source` attribute [101].

The entry ὄνομα (*onoma*, "name") has seven meanings [102]: 33.126 "the proper name of a person or object"; 9.19, a figurative extension of 33.126, glossed "person, people"; 33.265 "reputation"; 58.22 "category or kind"; 53.62, an idiom with the collocation ὀνομάζω τὸ ὄνομα κυρίου; 94.20, with no definition, glossed "in the name of, by/with/on the authority of", collocation ἐν τῷ ὀνόματι; 33.396, an idiom with the collocation ἐκβάλλω τὸ ὄνομα.

### 2.4 De Blois's own account of method

**What was read.** R. de Blois, "The Semantic Structure of Biblical Hebrew", in J. Loopstra and M. Sokoloff (eds.), *Foundations for Syriac Lexicography V* (Gorgias Press, 2013), pp. 3–20, the whole chapter, from the publisher's open-repository copy [103]. The United Bible Societies page on the SDBH, which says the dictionary "is based on semantic domains, comparable to Louw and Nida's" lexicon, and names de Blois as editor, "assisted by Prof. Dr Enio R. Mueller" [104].

**What the chapter says.**

- **Sources of meaning.** De Blois lists context, etymology and philology, the ancient versions, older dictionaries and extra-biblical information. He ranks context first: "the most reliable source of information regarding the meaning of a word is the context" (p. 4) [105].
- **Four basic domains.** "The following four basic domains cover the Hebrew semantic field quite adequately": POSITION, CONNECTION, PERCEPTION and DESCRIPTION (pp. 7–8). The chapter applies them to relations [106]. The second level of the released Events domain is Description, Position, Connection and Perception [107].
- **A semantic grid.** One axis runs from relations with a thing as trajector, physical, to the same non-physical, to relations with a relation as trajector. The other runs from state or process, to action, to causative (pp. 9–10) [108].
- **Metaphor.** "most metaphors are not accidents that happen occasionally, but that they are a structural part of language" (p. 9) [109].
- **Method in a case study.** In a study of the root שמט (*šmṭ*) he begins with an uncontested use ("it is always good to start with a meaning that is uncontested", p. 17). He places the other passages by context and compares the ancient versions (pp. 14–20) [110].
- **Not covered.** The chapter does not address idioms and does not use the released dictionary's definition symbols [111].

### 2.5 What this confirms, corrects or adds

- **R1 section 1.4: confirmed and made first-hand.** The SDBH defines each sense, classifies it by lexical domain, and assigns references under each sense. The domain tables are open, so the codes are no longer opaque.
- **R1 requirements R2 and R3: confirmed, with a working model.** The released definitions state a core class ("="), then typical function or association ("►", "≈"), and for an extension the picture behind it ("◄ as if …"). The matrix could adopt a notation of this kind, defined in its own documentation, since the SDBH key was not found.
- **R1 requirement R7 and R2 requirement R20: confirmed in principle.** The SDBH keeps lexical and contextual domains apart, but the open release carries only the lexical half. Users of the open data get per-word contextual domains only through Macula's file, whose code numbers differ from the open release.
- **R1 requirement R10, R2 requirement R7 and R3 requirement R24: confirmed and added to.** The SDBH sets up an extended meaning as a separate sense, records the source domain, and often gives a literal paraphrase ("literally: …; hence: …"). The "hide face" senses show that one expression can have two different senses, so an expression needs its own sense inventory. This also supports **R2 requirement R9**.
- **R2 requirements R1 and R2: confirmed as unmet by the existing works.** Both dictionaries record idioms only as senses of a head word with a collocation string. The Hebrew index puts the expression sense on the verb alone.
- **R1 requirement R12: confirmed.** The SDBH records sense hierarchy by an `Indent` level.
- **R1 requirements R5 and R19: added to.** The SDBH carries, for most senses, an edit date, and for every sense flags for machine-generated text and for recommended human checking. This is a model for recording provenance at the level of the sense.
- **R4 requirement R11: added to.** The SDBH puts Aramaic in the same entry as the Hebrew, as a separate base form with its own senses. HALOT treats Aramaic separately. Either way, Aramaic senses are kept distinct.
- **R3 requirement R9: confirmed.** The SDBH domains are defined by semantic features ("All supernatural beings and their manifestations"), not by theological categories.

---

## 3. STEPBible: the proper-name data (TIPNR) and the documentation of its sense tags

### 3.1 The gaps

- **R3, "Gaps in this research".** The STEPBible "Proper Nouns" folder could not be opened.
- **R1, section 1.13.** The methodology document at TinyURL.com/UpgradingTags, and the documentation of the disambiguated Strong's numbers.

### 3.2 What was read

The TIPNR file ("Translators Individualised Proper Names with all References"): its header and records. The header of TAHOT Genesis–Deuteronomy (Translators Amalgamated Hebrew Old Testament). "Disambiguated tagging in STEPBible" and "Using Instances in STEPBible for upgrading tags", both Google documents, read from the document text embedded in the saved pages. The journal page of Instone-Brewer's article in *HIPHIL Novum*.

### 3.3 What was found: TIPNR

**Header.** "Proper Nouns in the ESV (+ differences in KJV & NIV) with unique tag for each individual and location." It "Lists all forms of the names with Hebrew/Greek and an exhaustive list of occurences" [112]. (ESV is the English Standard Version; KJV the King James Version; NIV the New International Version.)

**Decision rule and uncertainty.** "Decisions are based on maximum links, minimum anonymous individuals, and maximum coherence with the Hebrew text, in that order." "(?) indicates a decision based on an ambiguity e.g. Jahdai@1Ch.2.47(?)" [113]. Records end with an `@Ambiguity=` field, which R3 did not report [114].

**Record format for persons** [115]. Records are separated by "$".

- The header line holds the unified name with its identifier (for example `Aaron@Exo.4.14-Heb=H0175`), a description, "Parents Male+Female", "Siblings", "Partners", "Offspring", "Tribe/Nation of father", a summary description beginning "#", and "Type".
- Sub-record lines, beginning "–", hold the "Significance" (the kind of name form), the unique name, "dStrong«eStrong=Heb/Grk", the translated name, a link for the first references, and "All Refs".
- A "– Total" line merges all forms.
- Four description fields follow: `@Briefest`, `@Brief`, `@Short` and `@Article`.

**Kinds of name form** [116]. Named, Name combined, Spelled, Spelled combined, Aramaic, Aramaic combined, Greek, "LXX addition", "(same form with Variant)", "(same form with alt. meaning)", "(same ref[s] with alt Tags)", "(same ref[s] with Variant)", "Form (verb) OR (adjective)", "Mentioned" and Total. "LXX addition" is "a name that occurs in the LXX but not in the Hebrew OT. LXX variants of names are NOT normally listed." "Mentioned" is "an individual that has no name or specific referent in the Bible, or someone needed to link people in in genealogies".

**Sample record.** The record for Aaron has a header line (`Aaron@Exo.4.14-Heb=H0175`, "High Priest living at the time of Egypt and Wilderness", with parents, siblings, partner, offspring and "Tribe of Levi"); a line "– Named" with `H0175«H0175=אַהֲרֹן` and the Hebrew references; a line "– Greek" with `G0002«G0002=Ἀαρών` and five New Testament references; and a line "– Total" with "H0175, G0002" [117]. A person's Hebrew and Greek name forms are joined under one record, and each keeps its own references.

**Types** [118, 119]. The header lists Male, Female, Group, Place, Language, Time, Supernatural, Musical, Star, Title ("of a leader eg Rabbi, Governor") and Other. Counted by the Type field of each record:

| Type | Records |
|---|---|
| Male | 2,854 |
| Place | 1,006 |
| Female | 200 |
| Group | 88 |
| Supernatural | 39 |
| Time | 18 |
| Musical | 16 |
| Other | 12 |
| Title | 7 |
| Language | 4 |
| Star | 4 |

The seven "Title" records are Apharsachite, Messiah, Raca, Tarpelite, Asiarch, Candace and Rabbi. The file calls four of them "Title of a leader" (Messiah, Asiarch, Candace, Rabbi), Raca "Title of disrespect", and two (Apharsachite, Tarpelite) a "Word sometimes translated as a title" [120].

**Variants.** The header defines NA (Nestle-Aland 27/28), TR (Textus Receptus), LXX, LC (Leningrad Codex), LQ (Leningrad Qere), LK (Leningrad Ketiv), MT (Masoretic Text), MV (a variant in Dead Sea or Samaritan manuscripts) and ME (an emendation from non-Hebrew ancient sources) [121].

**Machine-written text.** `@Brief`, `@Short` and `@Article` are "Adapted from the output by Claude 3 Opus AI in April 2024". `@Briefest` is "frequently missing" [122].

### 3.4 What was found: the documentation of the sense tags

**"Disambiguated tagging in STEPBible"** lists eight aims, among them "Joining together Strong numbers that refer to the same word" and "Separating different meanings of the same word" [123]. Others join Hebrew and Aramaic forms (the example is the name Daniel), separate people who share a name, and separate verb stems [124]. Its examples are H0639, which "can mean 'face', or 'nose' or 'anger'", and H1540, "to uncover" in Qal, "to strip naked" in Piel and "to exile" in Hiphil [125]. Counts are marked "~" as approximate because "most differences are due to human tagging - mostly judgement calls and sometimes errors" [126]. So the tagging was done by people, though the document gives no fuller account of the procedure and no figures [128]. "Country" and "planet" were not separated because "this is often uncertain" [127]. Multi-word units and idioms are not discussed [129].

**"Using Instances in STEPBible for upgrading tags"** is not a method for choosing senses. It aligns simply-tagged translations with the disambiguated data, instance by instance. Repeated Strong's numbers in a verse are marked "_A", "_B" and so on. Where counts differ, the instruction is to "mark it for manual checking". The examples are Luke 6:48, Mark 14:46, Matthew 7:18 and John 1:1 [130].

**TAHOT header, read directly** [131, 132]. A "+" in the dStrongs column "indicates the same tag also covers the next Hebrew word". "Conjoin word" is "Not yet implemented". The expanded tags give each tag "its sub-meaning after ' » ' where appropriate". Names carry unique identifiers such as "Abram»Abraham@Gen.11.26-1Pe", and "The ID and the accompanying dStrong number belongs to only one individual who is distinct from anyone else who shares any of their names". Septuagint-based additions are text type "X": "extra words based on LXX, expressed in Hebrew as in the apparatus of BHS pr BHK" (BHS is *Biblia Hebraica Stuttgartensia*; BHK is *Biblia Hebraica* edited by Kittel).

**Citation of Instone-Brewer's article.** The journal page gives *HIPHIL Novum* volume 5, issue 2 (2019), pages 102–125, DOI 10.7146/hn.v5i2.142739 [133]. R4 section 5.1 cites it as "2.2", which is wrong [134].

### 3.5 What this confirms, corrects or adds

- **R3 section 1.12: confirmed, with first-hand records.** It adds the `@Ambiguity` field, the "LXX addition" and "Mentioned" kinds of name form, and the full list of types. This supports **R3 requirements R16, R17, R18, R21, R22 and R23**.
- **R1 requirement R15 and R3 requirements R11 and R14: qualified.** TIPNR's "Title" type has only seven records. Four are titles of leaders (among them Messiah and Rabbi), one a term of disrespect, and two words sometimes translated as titles. The category is far too small to serve as a register of titles or designations. R1's remark that STEPBible is "the only place among the works studied where *titles* are a marked category" holds, but the category is narrow.
- **R3 requirement R21: confirmed.** The ranked decision rule and the "(?)" marker are stated in the file.
- **R1 requirement R5: added to.** TIPNR's descriptions are adapted machine text; its identifications are editorial decisions under a stated rule. The matrix must keep the two apart if it draws on TIPNR.
- **R1 section 1.13: the UpgradingTags gap is closed.** That document aligns tags by instance and flags mismatches for manual checking. It does not show how a sense was chosen for an occurrence. "Disambiguated tagging" states only that the tagging was done by people.
- **R4 section 5.1: citation corrected** to *HIPHIL Novum* 5.2 (2019) 102–125. This bears on **R4 requirement R13** only as a matter of citation.
- **R2 requirement R14: confirmed as unmet by STEPBible.** The only multi-word device in TAHOT is "+" for the next word. Conjoining is not implemented.

---

## 4. Tov on Septuagint words that carry Hebrew meanings

### 4.1 The gap

R4, section 6, item 1: Tov's "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings", "what his dimensions are, and his criteria for when a Greek word carries a Hebrew meaning".

### 4.2 What was read

- Emanuel Tov, "Some Thoughts on a Lexicon of the LXX", *Bulletin of the International Organization for Septuagint and Cognate Studies* 9 (1976), from the society's scan of the volume [136]. The scan is two-column and damaged by optical character recognition. The quotations below were found in it, but the page numbers could not be checked exactly.
- Whittle's 2021 University College London thesis, read in full by search: it contains no account of "Three Dimensions" [138].
- Tov's 2016 essay in *Textus* 26, on the textual transmission of the Torah: it contains no such account [139].

**Not consulted.** "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings" (copyrighted essays). The Hebrew University research record of "Three Dimensions" could not be read: the saved page is a browser check [135]. Rösel's essay could not be downloaded [137].

### 4.3 What was found

The 1976 article sets out Tov's view of what a Septuagint lexicon must record [140–147]:

- **The aim.** The lexicography of a translation aims at recovering the meanings of the words "which were intended by the translator". "The main purpose of the lexicon is to record those meanings" probably intended by the translators.
- **Two levels.** The lexicographer "should describe the meanings of LXX words on two different levels". The first level "relates to the meaning of the word before it" entered the Septuagint. "The second level or dimension refers to the stage when the word came to be used as a stereotyped equivalent".
- **Stereotyped renderings.** "A stereotyped rendering may be defined as a rendering which represents a certain Hebrew word in the majority of its occurrences". Tov's example is διαθήκη (*diathēkē*): because "the translators hardly used the Greek noun for other Hebrew words", its lexical meaning in the Septuagint "has to be expressed as" בְּרִית (*bĕrît*).
- **The criterion and its limit.** "Ideally, we might expect statistical data to show clearly that the Greek word in question is the main equivalent", but the statistical data need "to be used with great caution".
- **Etymologizing renderings.** "The description of the meaning of such a rendering depends on the recognition of the etymologizing process"; such renderings "must be indicated as such in a lexicon". Such a word carries "that meaning of the Hebrew word which the translator had in mind".
- **What an entry records.** "Hebrew equivalents are mentioned when the editor believes that the Hebrew word expresses best the content" of the Greek word. Marked details include "Lexical Hebraisms", "LXX neologisms", "Specific statistical details", and "Full coverage of the words, that is the lexicon serves as a concordance". The working card records the Greek word in context and "Its Hebrew equivalent, either the one found in the MT or the presumed one, if this can be reconstructed satisfactorily".

The three dimensions of the 1976 essay "Three Dimensions of LXX Words" are not stated here, because the essay was not consulted (section 7).

### 4.4 What this confirms, corrects or adds

- **R4 requirement R7: confirmed and sharpened.** Tov does not assume that a regular rendering carries the Hebrew meaning. He asks for it to be shown, with statistics used "with great caution", and he names the cases where it happens: stereotyped renderings and etymologizing renderings. A recorded judgement that a Greek word carries a Hebrew sense should state which kind it is.
- **R4 requirement R10: added to.** Tov's two levels mean a Septuagint word needs two descriptions: its meaning before the Septuagint, and its meaning as a stereotyped equivalent. The matrix should be able to record both against a Septuagint occurrence, as separate kinds of statement.
- **R4 requirement R1: confirmed.** Tov's working card keeps the Hebrew equivalent apart from the meaning, and distinguishes the equivalent "found in the MT" from "the presumed one". This bears on **R4 requirement R4** (the Greek may reflect a different Hebrew text) and **R4 requirement R5** (certainty).
- **R4 requirement R6: confirmed.** Tov asks for "Specific statistical details".
- **R1 requirement R14: confirmed as inference.** Tov's aim, the meaning intended by the translator in each place, requires the link between Hebrew and Greek to be made at the level of the occurrence and the sense.

---

## 5. Sample entries of BDAG, HALOT and DCH

### 5.1 The gaps

R2 section 4 (BDAG, HALOT and DCH entries); R4 section 6, item 2 (a BDAG entry, and whether Hebrew equivalents appear); R1 section 1.2 (whether HALOT is alphabetical, and whether every occurrence is listed).

### 5.2 What was read

- The preface and first sample pages of Danker's *Concise Greek-English Lexicon of the New Testament* (2009), from the publisher.
- Paul W. Ferris Jr., "A Guide to the Use of HALOT", Bethel Seminary.
- Bill Mounce's page on BDAG, which has no sample entry [153].

**Not consulted.** BDAG, HALOT and DCH themselves (copyrighted works). Other candidate copies mentioned in R5 were not identified by address [154].

### 5.3 What was found

**Danker's Concise Lexicon** [148–152].

- **Etymology.** "The etymological feature, enclosed in square brackets, includes a gloss or translation equivalent, ordinarily one word, for terms outside the New Testament vocabulary" (p. v).
- **Hebrew and Aramaic origins** are noted in that bracket: "[Heb. 'father of a multitude']" under Ἀβραάμ, "[Aram.]" under ἀββά (*abba*), "[Heb.]" under Ἁγάρ (*Hagar*). The preface and sample pages do not mention the Septuagint.
- **Definitions.** Meaning units are "introduced by a defining phrase or statement of meaning in light font within single quotation marks". "Sometimes an extended definition is not necessary, and the initial gloss itself (in bold italics) serves as the meaning" (p. vi).
- **Phrases.** "Special phrases in the Greek text may be included and rendered in italics (ἀγανακτέω, κολλάω)" (p. vi). In the sample entries a phrase stands after the gloss or definition and is followed by the reference it illustrates: ἀβαρής (2 Corinthians 11:9) and ἀγαλλιάω (John 5:35).

**HALOT, as Ferris's guide describes it** [155–158].

- HALOT "uses alphabetical arrangement of both the shoresh and any derived forms"; derived words commonly have an alphabetical entry of their own.
- Primary glosses are in bold type after the word class.
- Cognates and extra-biblical usage follow the entry form and "may be instructive but not determinative".
- "An entry marked by a † cites all occurrences of the word."
- "Aramaic words are treated separately at the end of the Hebrew section."

The guide does not describe how senses, phrases or the Septuagint appear in an entry, and it does not say what entries without the dagger cite.

### 5.4 What this confirms, corrects or adds

- **R1 section 1.2: closed, as reported by Ferris.** HALOT is arranged alphabetically, with derived forms entered separately. It cites every occurrence in entries marked with a dagger. That other entries cite only a selection is an inference from the guide, not a statement in it.
- **R4 section 6, item 2: partly closed.** In Danker's Concise Lexicon a Hebrew or Aramaic link appears as an etymological note in brackets, in the sample pages on names and on ἀββά. It does not appear as a Septuagint equivalent within a sense. Whether BDAG itself cites Hebrew equivalents within senses was not consulted.
- **R2 requirements R1 and R5: confirmed.** In Danker's practice a phrase is placed inside the sense of one word, in italics. It is not a headword of its own.
- **R1 requirement R6: confirmed.** That a lexicon may cite all occurrences only for marked entries is one more reason the matrix must derive its occurrence lists from its own reading, not copy them from a lexicon.

---

## 6. The remaining items in the gap lists

### 6.1 OpenText.org (R4, section 6, item 5; R4 section 5.3)

**What was read.** `GNT_annotation_v1.0`: `README.md`, `LICENSE.md` and `18_philemon_full.xml`. `context-annotation`: `README.md`.

**What was found.** The annotation is the "OpenText.org v0.11 syntax annotations that were given to Logos Bible Software when they licensed the OpenText.org annotations in 2005". Christopher Land migrated it to an inline XML format, and the base text was updated to Nestle-Aland 28 by Land and Ryder Wishart. The file header names the editors as Stanley E. Porter, Matthew Brook O'Donnell and Jeffrey T. Reed. The licence is CC BY-SA 4.0 [159, 160].

- **Units.** Clause (`seg type="cl"`), word group (`seg type="wg"`) and word (`w`). Word-group functions include head, definer, qualifier, specifier and relator; clause-level functions include subject, predicator, complement, adjunct, connector, addressee and conjunction [161].
- **Discontinuous units.** "For discontinuous units, @next and @prev have been used with reference to the @xml:id value of the following or preceding part." [162]
- **Semantic domains.** Each word carries `domains` and `subdomains`. In Philemon the `subdomains` values are Louw-Nida numbers, for example 93.294 and 37.117; one word can carry more than one, for example "93.387 53.82" [163].
- **Identifiers.** The `GNT_annotation_v1.0` files use their own identifiers, for example `NA28.Phlm.1.1.w1` [165].
- **Context annotation.** The second repository gives context trees derived from OpenText 2.0 data. `turn` units represent "each time someone speaks"; there are turn segments with titles, and `move` units. "Projected speech is enclosed in a distinct turn element", with "up to 4 levels of discourse". The README's example is Mark 1:2–3, where the words introduced by "as it is written in Isaiah the prophet" form a second-order turn, and the words of "the voice" a third-order turn. Each word has a `clearId` matching Macula Greek. "The projection data has been manually reviewed at least once." [164]

**What it confirms, corrects or adds.**

- **R4 section 5.3: confirmed.** The units are word groups and clauses, in the New Testament only, with Louw-Nida domains and no link to Hebrew.
- **R2 requirement R14: confirmed.** OpenText's `next` and `prev` links are a working model for discontinuous spans.
- **R4 requirement R8: added to.** The context trees mark a quotation as embedded speech, a span with its own speaker. They do not link it to its source passage.
- **R3 requirement R19: confirmed in part.** The OpenText context trees carry Macula word identifiers, so they, Macula and the matrix can share identifiers. The syntactic annotation uses its own identifiers and would need mapping.

**Still open.** An OpenText annotation guide as such was not found [166].

### 6.2 United Bible Societies per-word index and parallel passages (bears on R4 section 6 and R2)

**What was read.** `parallel passages/README.md` and `ParallelPassages.xml`; `index/WLC/JSON/MARBLELinks-GEN.json` and `MARBLELinks-DEU.json`; `HOTTP/README.md`.

**Per-word index.** Each Hebrew word, keyed by its Macula identifier, has `LexicalLinks`, `ThematicLinks`, `TextualLinks`, `ImageLinks`, `MapLinks`, `ArticleLinks` and `SectionLinks` [167]. In Genesis, 15,964 of 16,010 words have one lexical link and 46 have two [168]. `ThematicLinks` point to thematic resources (for example "Flora:5.1.2"); `TextualLinks` point to the Hebrew Old Testament Text Project report (for example "HOTTP0") [169]. The index thus keeps a word's links to themes and images apart from its sense. Its sense labels largely match those Macula carries, with differences in numbering (section 1.3 (d)).

**Parallel passages.** The README describes "a database with parallel passages in the Old and New Testament including OT quotes in the NT", in which "numberings mark the words that have a more or less exact match". Each word gets 0 (no match), 1 (partial match) or 2 (full match); higher digits repeat these with line-break hints for display [170]. For Old Testament passages quoted in the New, "the actual text that is quoted is from the Greek translation of the Hebrew text, the Septuagint (LXX). So the numbering applies to the LXX words, not the Hebrew." [171] This is a general convention of the database, not a record, passage by passage, of the form of text a quotation follows [173]. The file holds 2,193 passage groups; 249 join Old and New Testament passages [172].

**What it confirms, corrects or adds.**

- **R4 requirements R8 and R9: added to.** This is an open dataset of Old Testament passages quoted in the New Testament. Its unit is the verse group, with word-level match flags. It does not record which word matches which, and it does not record the form of text cited in each passage. The matrix could use it as a list of candidates for links between corpora. The kind of correspondence (**R4 requirement R4**) and the form of text cited (**R4 requirement R9**) would still have to be recorded by reading.
- **R3 requirements R1 and R2: confirmed.** The index keeps lexical links and thematic links as separate fields on each word.

### 6.3 Open Scriptures Hebrew Bible (R2, section 4)

**What was read.** The project README.

**What was found.** Each word carries `lemma` ("an augmentation of Strong's numbers", for example `c/m/6529`), `morph` (for example `HC/R/Ncmsc`) and `id`. The `id` is "a unique, immutable id for every word in the Hebrew Bible", which "allows software to easily associate other data with particular words" [174]. The README describes no sense layer and no expression layer [176]. Macula Hebrew's `morph` field is a "Copy of the code OSHB used for parsing the Hebrew text" [175].

**What it confirms, corrects or adds.**

- **R2 requirement R24: confirmed.** The project has no expression layer.
- **R1 requirement R16: confirmed and added to.** The project offers immutable word identifiers, and Macula has taken over its morphology. The matrix should key its occurrence records to such identifiers.

### 6.4 NIDNTTE sample article (R4, section 6, item 3)

**What was read.** Moisés Silva's essay on the Zondervan Academic blog, 10 November 2014.

**What was found.** The page does not describe the sections of an article or the form of Hebrew-equivalent data. It warns that dictionaries "may reinforce our tendency to view words as isolated entities" [177]. This supports **R3 requirement R2**. NIDNTTE itself was not consulted; the gap remains open.

### 6.5 Lexham reverse-interlinear Septuagint and *Lexham Theological Wordbook* (R4, section 6, item 6)

**What was read.** The Logos product page for *The Greek-Hebrew Reverse Interlinear Septuagint*. It says: "This reverse interlinear aligns Rahlfs' edition of the Septuagint with the Lexham Hebrew Bible" (Chip McDaniel, Lexham Press, 2009). It describes no method [178].

**Not consulted.** The Logos community thread R5 cites could not be read; the saved page is a browser check [179].

The gap remains open.

### 6.6 HALOT and Vogt on Aramaic cognates (R4, section 6, item 7)

Ferris's guide says only that HALOT treats Aramaic separately, at the end of the Hebrew section (section 5.3). The SDBH puts Aramaic as a separate base form within the Hebrew entry (section 2.2, point 10). The entry סתר shows that the Aramaic sense ("to destroy") can differ wholly from the Hebrew senses ("hide"). This supports R4's caution under **R4 requirement R11**: "A shared root … is a relation of form. It is not a statement of shared sense." How HALOT and Vogt cite Hebrew cognates in Aramaic entries was not consulted. The gap remains open.

### 6.7 United Bible Societies Handbooks; book-length studies of conceptual metaphor (R2, section 4)

Not consulted. These remain open.

### 6.8 InterVarsity Press "How to Use This Dictionary"; Mettinger; Barr (R3; R4, section 6, item 8)

A publisher's excerpt from InterVarsity Press is *The Authority of the Septuagint* (2025), edited by William A. Ross and Gregory R. Lanier. It has no "How to Use" section [180]. The "How to Use" section, Mettinger's monograph and Barr's *The Semantics of Biblical Language* were not consulted. These remain open.

---

## 7. Gaps closed without an answer

Each gap below is closed, under the project director's standing rule that questions of source fact he cannot answer are recorded and closed, never put to him. Where no source was available, no claim is made either way: the place is marked "citation needed", with the source that would supply the citation. None of them bears on the approved specification, which rests only on sources that were read.

| Gap | Report | Status |
|---|---|---|
| The key to the SDBH definition symbols ►, ≈, ◄ | R1 (new) | Not in the open release; de Blois's 2013 chapter does not use the symbols. The MARBLE website was not consulted [186]. Citation needed: the website of the Semantic Dictionary of Biblical Hebrew (United Bible Societies). No claim is made either way. |
| The SDBH contextual meanings and glosses | R1 1.4; R2 R20 | The open release has only lexical meanings. Per-word contextual domains exist only in Macula's file, with code numbers that differ from the open release. Citation needed: the full Semantic Dictionary of Biblical Hebrew (United Bible Societies). No claim is made either way. |
| How the Greek Louw-Nida codes were assigned word by word | R1 1.12; R3 1.14 | The Greek dictionary's README credits SIL with the references; no document read states the method. Citation needed: SIL International's documentation of its reference list for the Greek dictionary. No claim is made either way. |
| Whether two senses on one Hebrew word are alternatives or both intended | R1 R4; R3 R25 | No document read explains it. Citation needed: Clear Bible's documentation of the Hebrew sense field. No claim is made either way. |
| Tov, "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings" | R4 6.1 | Not consulted (copyrighted). Tov's 1976 article in the *Bulletin* was read instead. Citation needed: Tov's two articles themselves. No claim is made either way. |
| BDAG and DCH entries | R2 4; R4 6.2 | Not consulted (copyrighted). Danker's Concise Lexicon was read as the nearest substitute. Citation needed: the printed lexicons themselves. No claim is made either way. |
| NIDNTTE article structure | R4 6.3 | Not consulted (copyrighted). Citation needed: the dictionary itself. No claim is made either way. |
| Lexham reverse-interlinear method; *Lexham Theological Wordbook* arrangement | R4 6.6 | The product page names the texts aligned but not the method. Citation needed: Lexham's own documentation of its method. No claim is made either way. |
| HALOT and Vogt on Aramaic cognates | R4 6.7 | Not consulted (copyrighted). Citation needed: the two lexicons themselves. No claim is made either way. |
| Barr, *The Semantics of Biblical Language* | R3; R4 6.8 | Not consulted (copyrighted). Citation needed: Barr's book itself. No claim is made either way. |
| InterVarsity Press "How to Use This Dictionary"; Mettinger's method | R3 | Not consulted. Citation needed: the dictionary's introduction and Mettinger's book. No claim is made either way. |
| United Bible Societies Handbooks; book-length studies of conceptual metaphor | R2 4 | Not consulted. Citation needed: the Handbooks and the metaphor studies themselves. No claim is made either way. |
| The OpenText.org annotation guide | R4 6.5 | Not consulted; the data and READMEs were read. Citation needed: the OpenText.org annotation guide. No claim is made either way. |

---

## 8. Summary of effects on the earlier requirements

**Confirmed.**

- R1 requirements R2, R3, R6, R12 and R14;
- R2 requirements R1, R2, R5, R14 and R24 (the last qualified);
- R3 requirements R1, R2, R9, R16–R18, R21 and R23; R19 in part;
- R4 requirements R1, R6, R7, R10 and R11.

**Corrected.**

- R1 section 1.12: the SDBH senses were assigned to words in MARBLE; Clear aligned word identifiers.
- R3 section 1.14: lettered Louw-Nida numbers do name individuals.
- R3 requirement R25, its trace: multiple codes are not always alternatives.
- R4 section 5.1, citation: *HIPHIL Novum* 5.2, not 2.2.
- R1 section 1.13: the UpgradingTags document is an alignment method, not a sense-choice method.
- R2 section 1.10: an idiom number is carried on some of the idiom's content words, not necessarily all.

**Added to.**

- **R1 requirement R4 and R3 requirement R25.** Distinguish three cases: undecided senses; a word sense plus an expression sense; membership of two expressions.
- **R1 requirement R5.** The provenance of each Macula layer is documented: hand-checked, partly checked, or machine-made and unchecked. The SDBH records per-sense flags for machine-generated text.
- **R1 requirement R16.** Outside sense codes are not stable across files. Store the release with the code, and key occurrences to immutable word identifiers.
- **R1 requirement R10, R2 requirement R7 and R3 requirement R24.** Record the source of an extended sense, as the SDBH does. Allow one expression to have more than one sense.
- **R1 requirement R15 and R3 requirements R11 and R14.** TIPNR's "Title" type is too small to serve as a register of titles.
- **R4 requirements R7 and R10.** Tov's two levels, and his stereotyped and etymologizing renderings, as kinds of recorded judgement.
- **R4 requirements R8 and R9.** The parallel-passages data and the OpenText context trees as sources of candidates for quotation links.
- **R4 requirement R11.** In the SDBH the Aramaic is a separate base form, and its senses may differ wholly from the Hebrew.

**Requirements whose evidence changed in verification.**

- **R2 section 1.10 and R2 requirement R24.** R5 said an idiom number is carried on each content word of the idiom. At 2 Timothy 2:19 it is not on κυρίου. The conclusion now reads "some, not necessarily all". The requirement stands.
- **R1 requirement R15 and R3 requirements R11 and R14.** R5 said the seven "Title" records are not titles in R3's sense. Four of them, among them Messiah and Rabbi, are titles of leaders in the file's own words. The conclusion stands for a different reason: the category is too small, not of the wrong kind.
- **R4 requirements R8 and R9.** R5 said the parallel-passages data record that a quotation follows the Septuagint. The README states only a general numbering convention. The data remain a source of candidates; the form of text cited must be recorded by reading.
- **R3 requirement R19.** R5 said OpenText keeps the Macula word identifiers. Only the context trees do; the syntactic annotation uses its own identifiers. The requirement is supported in part.
- **R1 requirement R7 and R2 requirement R20.** The contextual-domain table has 216 domains, not 235. That Macula's per-word codes draw on this table is not supported and has been removed. The requirement stands.
- **R1 requirements R5 and R19.** Not every sense carries an edit date (540 lack one). The model of per-sense provenance stands.
- **R4 requirement R11.** The comparison with BDB rested on no source read and has been removed. The comparison with HALOT stands, as Ferris reports it.
- **R1 requirement R6.** That HALOT cites only a selection outside dagger entries is now marked as inference. The requirement stands.
- **R1 section 1.13.** "Disambiguated tagging" states that the tagging was done by people. This adds to, and does not change, R5's conclusion that the sense-choice method is not documented in detail.

---

## 9. Sources

All sources were read from the shared library; their local paths are listed in the source key of `R5-gaps-ledger.md`.

Repositories:

- [Clear-Bible/macula-hebrew](https://github.com/Clear-Bible/macula-hebrew)
- [Clear-Bible/macula-greek](https://github.com/Clear-Bible/macula-greek)
- [STEPBible/STEPBible-Data](https://github.com/STEPBible/STEPBible-Data)
- [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license)
- [OpenText-org/GNT_annotation_v1.0](https://github.com/OpenText-org/GNT_annotation_v1.0)
- [OpenText-org/context-annotation](https://github.com/OpenText-org/context-annotation)
- [Open Scriptures Hebrew Bible README](https://raw.githubusercontent.com/openscriptures/morphhb/master/README.md)

Documents and pages:

- [Tov, "Some Thoughts on a Lexicon of the LXX", BIOSCS 9 (1976)](https://septuaginta.uni-goettingen.de/static/ioscs/pdf/volumes/bioscs9.pdf)
- [Whittle, University College London thesis](https://discovery.ucl.ac.uk/10144380/2/BW%20PhD%20FULL%20corrected%20redacted.pdf) (no relevant content)
- [Tov, *Textus* 26 (2016)](https://bibleproject.huji.ac.il/sites/default/files/he_bible_project/files/e._tov1.pdf) (no relevant content)
- [Danker, *Concise Greek-English Lexicon*, preface and sample pages](https://chicagoreference.com/Misc/Chicago/9780226136158_preface.pdf)
- [Ferris, "A Guide to the Use of HALOT"](https://people.bethel.edu/~pferris/otcommon/Hebrew/hebrew-guides/HEBSTGD012.pdf)
- [Mounce on BDAG](https://billmounce.com/bdag) (no sample entry)
- [de Blois, "The Semantic Structure of Biblical Hebrew" (2013)](https://www.gorgiaspress.com/images/uploaded/Gorgias%20Open%20Repository/978-1-61719-027-8_QAOK.pdf)
- [United Bible Societies, Semantic Dictionary of Biblical Hebrew page](https://translation.bible/tools-resources/semantic-dictionary-of-biblical-hebrew/)
- ["Disambiguated tagging in STEPBible"](https://docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/preview), via [TinyURL](https://tinyurl.com/STEP-Disambiguated)
- ["Using Instances in STEPBible for upgrading tags"](https://docs.google.com/document/d/1wVZPX1ROtUt53Ur5bkzKcDjKwwynbqOl-ZMpokX0R3Q/preview), via [TinyURL](https://TinyURL.com/UpgradingTags)
- [Instone-Brewer, *HIPHIL Novum* 5.2 (2019)](https://tidsskrift.dk/hiphilnovum/article/view/142739)
- [Silva, Zondervan Academic, 2014](https://zondervanacademic.com/blog/why-biblical-dictionaries-are-a-mixed-blessing-new-nidntte-introduction)
- [Logos product page](https://www.logos.com/product/25553/the-greek-hebrew-reverse-interlinear-septuagint)
- [InterVarsity Press excerpt, *The Authority of the Septuagint*](https://ivpress.com/Media/Default/Downloads/Excerpts-and-Samples/A0972-excerpt.pdf) (not the item sought)

Not readable from the library: [Hebrew University record, "Three Dimensions of LXX Words"](https://cris.huji.ac.il/en/publications/three-dimensions-of-lxx-words/) (browser check); [Rösel, Tübingen repository](https://publikationen.uni-tuebingen.de/xmlui/bitstream/10900/160638/1/Roesel_084.pdf) (not downloaded); [Logos community thread](https://community.logos.com/forums/t/92730.aspx) (browser check).
