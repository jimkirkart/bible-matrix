# R5. Gap report: closing the gaps left by R1 to R4

## 0. Scope, method and limits

### 0.1 What this report does

Four earlier reports list sources they could not read, because a shared web-fetch allowance ran out. The gap lists are these:

- R1 (lexicons): section 0 and its closing remarks;
- R2 (expressions): section 4;
- R3 (titles, names and concepts): "Gaps in this research";
- R4 (cross-language): section 6.

This report takes each gap in turn. For each one it states:

- what the gap was, and in which report;
- what I read, with the links I opened;
- what I found;
- whether the finding confirms, corrects or adds to the earlier report, with the requirement number it bears on (for example "R2 requirement R14").

It does not rewrite the earlier reports. Section 7 lists the gaps I could not close.

### 0.2 How the sources were reached

This machine's network allowed only GitHub (github.com and raw.githubusercontent.com). Every other host refused direct connection. Other sites were reached only through a web-fetch tool with a small shared allowance. That tool returns a condensed reading of the page, not the page itself. Wording below marked as quoted from a web page is the wording the tool returned as a quotation. It should be checked against the page before it is published.

GitHub material was read directly. I cloned these repositories and read the files in them:

| Repository | Commit read | Date of commit |
|---|---|---|
| [Clear-Bible/macula-hebrew](https://github.com/Clear-Bible/macula-hebrew) | 47db250b | 24 April 2026 |
| [Clear-Bible/macula-greek](https://github.com/Clear-Bible/macula-greek) | 8423afe4 | 7 July 2026 |
| [STEPBible/STEPBible-Data](https://github.com/STEPBible/STEPBible-Data) | 5de0a47f | 2 November 2026 |
| [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license) (United Bible Societies) | cead258c | 22 December 2026 |
| [OpenText-org/GNT_annotation_v1.0](https://github.com/OpenText-org/GNT_annotation_v1.0) | fbbe8947 | 1 October 2018 |
| [OpenText-org/context-annotation](https://github.com/OpenText-org/context-annotation) | d9f159c7 | 27 February 2023 |

File paths below are paths inside these repositories at these commits.

I used small programs only to fetch files, to find a record by its identifier, and to count records of a given kind. Every judgement below was made by reading the records themselves.

I did not use copies of copyrighted books posted without the publisher's leave. Searches offered such copies of Tov's collected essays. I did not open them.

### 0.3 A discovery that changes several gaps at once

The United Bible Societies (UBS) have released the Semantic Dictionary of Biblical Hebrew (SDBH) and the Semantic Dictionary of the Greek New Testament as open data. They are in the repository ubsicap/ubs-open-license, under the Creative Commons Attribution-ShareAlike 4.0 licence (CC BY-SA 4.0). The same repository holds a per-word index of the Hebrew text and a database of parallel passages, including Old Testament quotations in the New Testament.

R1 could not read the SDBH, because its website needs JavaScript. These files now let the SDBH be read at first hand, entry by entry. Sections 2 and 6.2 report them.

---

## 1. Macula Hebrew and Macula Greek: field documentation, and how sense, domain and referent codes were assigned

### 1.1 The gaps

- **R1, section 1.12.** R1 could not find out how the SDBH sense codes were attached to single Hebrew words. It inferred, and marked as inference, "a mechanical attachment stage that did not always resolve to one sense". It said the method behind the Louw-Nida codes on Greek words was not stated.
- **R2, section 4.** R2 had not read the Macula Hebrew data. In section 1.10 it could not confirm "whether a Louw-Nida idiom number is carried on each word of the idiom".
- **R3, "Gaps in this research".** R3 could not open the Macula documentation folder. In section 1.14 it said nothing in the Greek file shows which individual a shared name designates.
- **R4, section 6, item 4.** R4 asked for the Macula field documentation, "in particular any Septuagint correspondence field". In section 5.2 it could not confirm that Macula Hebrew carries a Septuagint equivalent.

### 1.2 What I read

In [macula-hebrew](https://github.com/Clear-Bible/macula-hebrew):

- `README.md` and `LICENSE.md`;
- `doc/MACULA Hebrew Treebank for Open Scriptures Hebrew Bible.pdf`, by Randall Tan and Andi Wu, 31 March 2022. This is the initial release documentation. Section 2.1 is the table of attributes;
- `mappings/README.md`, by Rick Brannan, 4 April 2024;
- `sources/README.md`, `sources/door43/README.md` and `sources/door43/UTN-figures-of-speech-OT.tsv`;
- `sources/MARBLE/SDBH/`: `sdbh-senses.xml`, `macula-marble-domains.xml`, `domain-label-mapping-1.json` and `domain-label-mapping-2.json`;
- `sources/Clear/annotations/annotations.xml` (first records);
- `WLC/lowfat/01-Gen-001-lowfat.xml`.

In [macula-greek](https://github.com/Clear-Bible/macula-greek):

- `README.md`;
- `doc/MACULA Greek Treebank for the Nestle 1904 Greek New Testament.pdf`, by Randall Tan and Andi Wu, 31 March 2022;
- `SBLGNT/README.md` and `SBLGNT/tsv/README.md`;
- `sources/MARBLE/SDBG/README.md`, with its four data files;
- `sources/Clear/wordsense/README.md` and `sources/Clear/synonyms/README.md`;
- `sources/door43/README.md` and `sources/door43/figures-of-speech/UTN-figures-of-speech-NT.tsv`;
- `SBLGNT/tsv/macula-greek-SBLGNT.tsv`.

### 1.3 What I found

**(a) The Septuagint field exists, and its makers call it unchecked.** The Hebrew documentation (section 2.1) defines two attributes, `Greek` and `GreekStrong`. These are the `greek` and `greekstrong` fields R1 saw in the files. The table gives the Greek of each Hebrew word "through a tentative alignment to the Septuagint". It says the Greek field is "Blank when the Hebrew word did not align to any Greek word in the Septuagint for one of the following reasons: (1) the Hebrew word didn't get translated in the Septuagint; or (2) it failed to be aligned." Of both fields it says: "This data has never been manually checked and is released as a starting point for further work."

The first record shows the problem. At Genesis 1:1 the `greek` value for רֵאשִׁית (*rēʾšît*, "beginning") is "ἀρξῇ". That is not a correct Greek form; the expected form is ἀρχῇ (*archē*, "beginning", dative). Macula Greek has no Septuagint field, because it covers the New Testament only.

**(b) Clear's own sense numbers were made by machine and never checked.** The Hebrew documentation defines `SenseNumber` as a "Tentative probabilistic grouping of the different senses of the Hebrew word". It says three things about it:

- "the grouping is created by a data-driven clustering algorithm where the granularity can be adjusted";
- it "is token-based rather than type-based";
- "This data has never been manually checked".

Function words and verbs like "to be" get the value 0, because no grouping was attempted.

**(c) Referents were checked by hand; semantic frames only in part.** The documentation describes `Ref` (pronoun antecedents) and `SubjRef` (the implied subjects of verbs) as "Manually-checked". It describes `Frame` (agent and patient) as a "Partially checked, tentative dataset" modelled on the PropBank project.

**(d) The SDBH codes come from UBS's own word-by-word assignments. Clear carried them across by aligning word identifiers.** This corrects R1's inference.

- The file `sources/MARBLE/SDBH/sdbh-senses.xml` is UBS data. It is keyed by MARBLE word identifiers (MARBLE is the UBS platform that hosts the SDBH). For each word it gives one or more sense labels in the form `SDBH:lemma:sense-number:domain`. Its first record is `SDBH:רֵאשִׁית:000000:Begin`.
- The file `macula-marble-domains.xml` pairs each Macula word identifier (`maculaId`) with a MARBLE identifier (`marbleId`). It carries `SDBH`, `LexDomain`, `CoreDomain` and `ContextualDomain` values.
- Brannan's `mappings/README.md` explains the pairing. The mapping "maps between `xml:id` in the Macula Hebrew data and MARBLE (UBS) identifiers". Pairs "may be one-to-one, one-to-many, many-to-one, or many-to-many". Some MARBLE identifiers stay unmapped for stated reasons: `kethiv`, `qere` or `subsumed-article`. (The Kethiv is the written Hebrew text; the Qere is the reading the scribes marked to be read instead.) Of "over 420,000" alignment units, 29 disagree on the consonants. The README lists them.

So UBS assigned the senses to words, and Clear carried those assignments across to its own word identifiers. Clear did not match verse references to lemmas. UBS's own per-word index (section 6.2) gives the same assignments on Macula identifiers.

**(e) Two or more senses on one Hebrew word come from UBS, not from the transfer.** In UBS's `sdbh-senses.xml` I counted the word records by how many senses each carries:

| Senses on the word | Number of word records |
|---|---|
| none | 23,251 |
| one | 226,824 |
| two | 1,640 |
| three | 67 |
| four | 4 |

The same doubled senses appear in UBS's own per-word index (section 6.2). At Genesis 1:2, רוּחַ (*rûaḥ*, "wind, spirit") carries two senses in both places. The files do not say whether two senses on a word are alternatives, or both intended.

**(f) In the Greek data, two codes on one word can mean a word sense plus an idiom sense.** This answers R2's open question. It also corrects how R1 and R3 read multiple codes. R1 section 1.12 read them as "alternatives rather than a single decision". R3 requirement R25 cites them as alternatives.

The UBS Greek dictionary (section 2.3) records an idiom with the Louw-Nida number 33.396. Its definition reads: "(an idiom, literally: to throw out the name) to insult or slander". Its collocation is ἐκβάλλω τὸ ὄνομα (*ekballō to onoma*, "throw out the name").

In the Macula SBLGNT file, Luke 6:22 has two words carrying 33.396:

- word 15, ἐκβάλωσιν (*ekbalōsin*, "they throw out"), has `ln` 33.396 alone;
- word 17, ὄνομα (*onoma*, "name"), has `ln` "33.126 33.396". 33.126 is that word's own sense "name". 33.396 is the idiom's sense.

The article between them, τὸ (*to*, "the"), keeps its own code. The second idiom in the same entry, Louw-Nida 53.62, is carried in the same way on both of its content words at 2 Timothy 2:19.

So in Macula Greek an idiom is recorded by giving its number to each of its content words. Where a word keeps its own sense as well, it carries two numbers. Nothing in the file says which kind of double code a given word has: two alternatives, or a word sense plus an idiom sense. In the whole SBLGNT file, 2,396 words carry more than one `ln` value.

**(g) Lettered Louw-Nida numbers distinguish individuals who share a name.** This corrects R3 section 1.14. The SDBG file `sdbg-domains-glosses.xml` (SDBG is the Semantic Dictionary of Biblical Greek) gives the name Ἰούδας (*Ioudas*) ten different numbers: 93.173a to 93.173h, 93.174 and 93.488. Each has its own gloss, either "Judas" or "Judah". The same lettered numbers appear in the `ln` column of the Macula SBLGNT file. For example:

- Matthew 1:2, word 14 has 93.173h, glossed "Judah";
- Matthew 10:4, word 5 has 93.173a, glossed "Judas".

So the Greek file does say which individual a shared name designates, through the lettered Louw-Nida number. It does so only where Louw-Nida or SDBG separate the individuals. It has no register of persons with relations, as the STEPBible list of proper names (TIPNR) has.

**(h) SDBG adds senses that Louw-Nida lacks, some of them multi-word.** In `sdbg-domains-glosses.xml`, 311 words carry a SDBG sense with no Louw-Nida number. Their glosses include phrase meanings, for example "in the name of, by/with/on the authority of" on ὄνομα (*onoma*, "name"), and "building stone" on λίθος (*lithos*, "stone"). The UBS Greek dictionary numbers 22 of these meanings in a series 94.x, which Louw-Nida does not have (its last domain is 93). Two of its meanings have no number at all. The meaning "in the name of" has no definition and no domain. It has only glosses and the collocation ἐν τῷ ὀνόματι (*en tō onomati*, "in the name").

**(i) The SDBH code numbers change between releases.** I compared the same Hebrew entry in three files:

| File | Number for the entry רֵאשִׁית (*rēʾšît*, "beginning") |
|---|---|
| Macula Hebrew Genesis 1 lowfat file | 006653… |
| Macula Hebrew source mapping (2024) | 006652… |
| UBS open dictionary (2026) | 006658… |

רוּחַ (*rûaḥ*) likewise has 006718, 006717 and 006723 in the three files. Brannan's README confirms that "MARBLE identifiers had some changes". It says the 2024 mapping was rebuilt for that reason.

The lowfat files therefore carry older numbers than the source mapping in the same repository. The `ContextualDomain` values in the source mapping do not appear in the Genesis 1 lowfat file, and no lowfat file I searched has a `contextualdomain` attribute. The `LexDomain` values differ between the two as well.

UBS's own per-word index avoids the problem by naming the lemma: `SDBH:רוּחַ:000003:Air`. A sense label of this kind still depends on the order of the senses in its release.

**(j) A ">" between two lexical domains marks an extension of meaning.** In the source mapping, 35,466 of 214,988 records have a `LexDomain` value of the form "A>B". An example at Genesis 1:2 is "001001001>001006001", that is, "Deities > Air". The UBS contextual-domain file explains the notation. Its entry for the domain "Action" reads: "This contextual domain is only used in extensions of meaning, such as Body > Action. It covers cases where a part of the body is used to denote the action that it performs." The open dictionary records the same thing as a `Source` attribute on the domain (section 2.2, point 3). This is the SDBH's way of marking a figurative or extended sense against the sense it extends.

**(k) Macula holds a figures-of-speech file from unfoldingWord. It is not merged into the trees.** The `sources/door43` folders hold the rows of the unfoldingWord *Translation Notes* whose support reference begins "figs-".

- **New Testament.** 18,229 rows. Each has the Greek quotation (`OrigQuote`), an occurrence number (`Occurrence`) and the figure type. The most frequent types are `figs-explicit` (2,755), `figs-metaphor` (2,679), `figs-activepassive` (2,080), `figs-metonymy` (1,468) and `figs-idiom` (1,102).
- **Old Testament.** 27,286 rows. Only 5,112 of them carry a Hebrew quotation. The rest give only the English quotation.

No lowfat file and no mapping script refers to these rows. They are a set of figure records tied to spans of original-language text. They are not attached to word identifiers.

**(l) Nothing documents how the Greek Louw-Nida codes were assigned word by word.** The SDBG README says only that the SDBG "provides word-sense assignments for each word occurrence in the Greek New Testament". The UBS Greek dictionary says its "exhaustive list of Scripture references for each lexical meaning … was created and kindly made available by the Summer Institute of Linguistics (SIL)" (section 2.3). Neither says whether this was done by reading or by machine. The SBLGNT README adds that Louw-Nida and domain values are missing for words not present in the Nestle 1904 edition ("Supply Louw-Nida references where LN attribute is missing").

### 1.4 What this confirms, corrects or adds

- **R1 section 1.12, inference about the transfer: corrected.** UBS assigned the SDBH senses to words itself. Clear carried them across by aligning word identifiers, with documented exceptions. The double codes are in UBS's own data. This strengthens **R1 requirement R4**: neither source says whether two senses on one word are alternatives. It also bears on **R1 requirement R5**: the provenance of each layer is now documented. Referents were checked by hand. Frames were partly checked. Clear's sense numbers and the Septuagint field were made by machine and never checked.
- **R1 requirement R14 and R4 requirement R2: confirmed, with a warning.** Macula Hebrew does link each Hebrew word to a Septuagint word. Its makers call the link tentative and unchecked, so it cannot be taken over as a reading. It is a machine proposal in the sense of **R1 requirement R5**. It also has no field for any of the kinds of correspondence that **R4 requirement R4** asks for.
- **R1 requirement R16: added to.** Macula's word identifiers are stable. The SDBH sense numbers are not, and differed in three releases. The matrix should store an outside sense code together with the release it came from. It should never use such a code as a permanent key.
- **R1 requirement R10 and R2 requirement R7: added to.** The SDBH marks an extended meaning against the domain of the meaning it extends, with the notation "A>B".
- **R2 section 1.10: answered.** A Louw-Nida idiom number is carried on each content word of the idiom.
- **R2 requirement R24: qualified.** The word-level sense data does contain expression meanings, as numbers spread over the words of the expression. Macula's sources also contain unfoldingWord figure records tied to Greek spans. What is missing is an expression *unit*: an identifier for the expression, its span as one record, and a way to tell an expression sense from an alternative. R2's conclusion stands, that the expression layer must be built by reading. But the existing codes can be used to find candidate expressions.
- **R3 requirement R25: the trace needs correcting; the requirement stands.** Macula's multiple values are not always alternatives. The matrix must record three different situations and keep them apart: (1) undecided between senses; (2) a word sense together with the sense of an expression the word belongs to; (3) a word belonging to two expressions at once.
- **R3 section 1.14: corrected.** The Greek file does name the individual a shared name designates, through lettered Louw-Nida numbers. This is relevant to **R3 requirement R16** and **R3 requirement R20**.
- **R2 requirement R14: confirmed and added to.** The unfoldingWord rows in Macula use a quotation plus an occurrence number to fix a span. That kind of span cannot be checked against word identifiers without a further alignment step.

---

## 2. The Semantic Dictionary of Biblical Hebrew and the Greek dictionary, read as open data; de Blois's own account of the method

### 2.1 The gaps

- **R1, section 0 and section 1.4.** R1 could not read de Blois's current statement of the SDBH framework. It found the domain codes "opaque without the dictionary's own tables, which I could not read".
- **The task's priority 5.** De Blois's own account of the SDBH method.
- **R2, sections 1.6 and 4** depend on the same sources.

### 2.2 The Hebrew dictionary as released by UBS

**What I read.**

- `README.md`, `dictionaries/README.md` and `dictionaries/hebrew/README.md` in [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license);
- `dictionaries/hebrew/XML/UBSHebrewDic-v0.9.4-en.XML`;
- `UBSHebrewDicLexicalDomains-v0.9.4-en.XML` and `UBSHebrewDicContextualDomains-v0.9.4-en.XML`.

The README says the release "is extracted from the **Semantic Dictionary of Biblical Hebrew** … and contains the lexical analysis for each available entry, with definitions, glosses, all Scripture references, and lexical semantic domains". It also says: "to date around 90% of all words found in the Old Testament are included". The version history in `dictionaries/README.md` says "now at 99%" from version 0.9.2.

**Structure of an entry, field by field.** The first entry in the file, in its own order, is אֵב (*ʾēb*, "blossom"). It shows the structure:

- `Lexicon_Entry` has the attributes `Id`, `Lemma`, `Version`, `HasAramaic`, `InLXX` and `AlphaPos`. Inside it are `StrongCodes` (Strong's numbers, here H0003 and A0004, one Hebrew and one Aramaic), `Authors` (here "Reinier de Blois"), `Contributors`, `AlternateLemmas`, `Notes` and `BaseForms`.
- Each `BaseForm` has a part of speech and its `LEXMeanings`.
- Each `LEXMeaning` (a lexical sense) has:
  - an `Id` and an `Indent` level;
  - one or more `LEXDomains`, each with a `Code`, a `Source` and a `SourceCode`;
  - optional `LEXCollocations`, `LEXValencies`, `LEXSynonyms` and `LEXAntonyms`;
  - a `LEXSense` holding `DefinitionShort`, `DefinitionLong`, `Glosses` and `Comments`;
  - `LEXReferences`.
- `LEXSense` carries the attributes `LastEdited`, `LastEditedBy`, `AIGenerated`, `AIGeneratedDate` and `HumanCheckRecommended`.

For אֵב the three senses are:

- "= part of a plant or tree that is typically surrounded by brightly colored petals and will eventually develop into a fruit", glossed "blossom" and "flower", domain Vegetation;
- "= part of a plant or tree that carries the seed and is often edible", glossed "fruit", domain Fruits, with `Source="Vegetation"`;
- "= state in which a plant or tree has developed blossoms", glossed "blossom", domain Stage, with `Source="Vegetation"` and the collocation בְּאֵב (*bĕʾēb*, "in blossom").

**What the release shows about the method.**

1. **The sense is defined, not only glossed.** Every sense has a `DefinitionShort` that names a class and what sets it apart, followed by glosses. Only 4 of 16,645 definitions are empty. This confirms R1's description, now at first hand.

2. **Definitions follow a notation.** A definition begins with "=" before the core statement. Further parts are introduced by "►" (4,170 definitions), "≈" (1,316) and "◄" (4,440). The entry for אַב (*ʾab*, "father", Aramaic) shows two of them: "= direct male progenitor; ► who normally provides protection, care, instruction, and discipline; ≈ is usually regarded with respect and associated with wisdom, security, and comfort". In the examples I read, "◄ as if …" states the picture behind an extended meaning. The release does not explain the symbols, and I did not find their key (section 7).

3. **Extended meanings are recorded against the meaning they come from.** 5,447 of 17,040 domain assignments carry a `Source` domain. For many such senses the definition has the form "literally: …; hence: = …" (3,622 definitions contain "literally").

4. **Idioms are senses of a head word, with the multi-word form recorded as a collocation.** De Blois's own early article used the verb "hide" (R1 section 1.4). Its SDBH entry is סתר (*str*, "hide"), Strong's H5641, with Aramaic A5642a and A5642b. It has eight lexical senses for the Hebrew verb. Four are literal, with domain Hide:
   - "to be hidden";
   - "to hide oneself";
   - "to hide, to conceal";
   - and one more of the same domain.

   Four are extended. Each has its own domain and `Source="Hide"`:
   - Non-See: "literally: to hide (one's) face; hence: = causative action by which humans cover their face in order to be unable to see or be seen", with the collocation סתר פָּנִים (*str pānîm*, "hide face");
   - Non-Feel: "literally: to be hidden; hence: = state by which the effect of something is not perceived physically";
   - Non-Know: two senses, each with "◄ as if it were physically hidden" or "◄ as if by physically hiding it";
   - Unwilling: "literally: to hide (one's) face (from someone); hence: = action by which a deity does not engage with people …", with the same collocation, 28 references.

   So the same two-word expression is recorded under two different senses, separated by what it means in context. The expression is not an entry of its own. 2,237 collocations are recorded under 2,055 senses.

5. **Senses are assigned to words, not only to verses.** References have the form BBBCCCVVVSSWWW: book, chapter, verse, segment and word. The README explains this. "Words are counted using even numbers only", and a prefix written together with its word counts as a separate word. There are 291,439 references in all. The UBS per-word index uses the same assignments (section 6.2).

   The idiom "hide face" shows what this means. In the index, at Deuteronomy 31:17, the sense Unwilling is on the verb only. The noun פָּנִים (*pānîm*, "face") carries its own label, `SDBH:פָּנֶה:000000:`, with an empty domain. At Deuteronomy 31:18 the sense is on two verb forms, the infinitive and the finite verb. So the expression sense sits on the head word. It is not spread over the whole span.

6. **Sense hierarchy is recorded.** `Indent` is 0 for 16,026 senses, 1 for 555, 2 for 60 and 3 for 4.

7. **Construction and lexical relations are recorded, sparsely.** `LEXValency` occurs 77 times, for example "v X". `LEXSynonym` occurs 5,774 times and `LEXAntonym` 770 times.

8. **Contextual meanings are not in this release.** The release has only the lexical meanings. The contextual domain table is there (235 labels with descriptions), but no contextual gloss or contextual-domain assignment appears in any entry. Per-word contextual domains are found only in Macula's source mapping (section 1.3 (d)). Its `CoreDomain` and `ContextualDomain` values draw on this table of 235 labels.

9. **The Septuagint field is unused.** Every entry has `InLXX="false"`. The abbreviation list in the Hebrew README includes LXX, HALOT and DCH (the Dictionary of Classical Hebrew), so these are cited in notes. The dictionary records no Greek equivalents as data.

10. **Aramaic is a separate base form inside the same entry.** In the entry סתר the Aramaic pe'al is a second `BaseForm` with one sense, "= causative action by which one puts an end to the existence of something by damaging it", glossed "to destroy". This differs from BDB and HALOT, which put the Aramaic in a separate section.

11. **Provenance is recorded per sense.** Every sense has a last-edited date. The flags `AIGenerated` and `HumanCheckRecommended` are present, and in this release all 16,645 are "false". The `Authors` field names the editor.

12. **The lexical domains are defined.** The lexical-domain file gives each domain a label, a description and a level. Examples:
   - "Objects": "All animate and inanimate entities, both natural and supernatural, either created or pre-existent before creation, either as part of the natural world or human-made";
   - "Deities": "All supernatural beings and their manifestations".

   The four top domains are Objects, Events, Referents and Markers. R1 reported the early article's Objects, Events and Relationals.

### 2.3 The Greek dictionary as released by UBS

**What I read.** `dictionaries/greek/README.md` and `dictionaries/greek/XML/UBSGreekNTDic-v1.1-en.XML` in [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license).

The README calls it "a revised and reformatted edition of Johannes Louw's and Eugene Nida's **Greek-English Lexicon of the New Testament Based on Semantic Domains** … amplified with an exhaustive list of Scripture references for each lexical meaning, which was created and kindly made available by the Summer Institute of Linguistics (SIL)".

**Structure.** Each `LEXMeaning` carries:

- the Louw-Nida number as `EntryCode`;
- a domain and a subdomain;
- `DefinitionShort`;
- glosses;
- comments, often Louw-Nida's own translation notes;
- word-level references (128,993 in all).

**Idioms and figurative extensions.** These are marked in the definition text. 449 definitions begin "(an idiom, literally: …)". 361 contain "(a figurative extension of meaning of …)", with a link to the sense extended. The idiom's form is given as a collocation. Unlike the Hebrew release, the Greek release never uses the `Source` attribute.

The entry ὄνομα (*onoma*, "name") shows the pattern. It has seven meanings:

- 33.126 "the proper name of a person or object";
- 9.19, "a figurative extension of meaning of" 33.126, glossed "person, people";
- 33.265 "reputation";
- 58.22 "category or kind";
- 53.62, an idiom with the collocation ὀνομάζω τὸ ὄνομα κυρίου (*onomazō to onoma kyriou*, "name the name of the Lord");
- 94.20, with no definition, glossed "in the name of, by/with/on the authority of", collocation ἐν τῷ ὀνόματι (*en tō onomati*);
- 33.396, an idiom with the collocation ἐκβάλλω τὸ ὄνομα (*ekballō to onoma*, "throw out the name").

### 2.4 De Blois's own account of method

**What I read.**

- R. de Blois, "The Semantic Structure of Biblical Hebrew", in J. Loopstra and M. Sokoloff (eds.), *Foundations for Syriac Lexicography V* (Gorgias Press, 2013), pp. 3–20. This is the publisher's open-repository copy ([Gorgias Open Repository PDF](https://www.gorgiaspress.com/images/uploaded/Gorgias%20Open%20Repository/978-1-61719-027-8_QAOK.pdf)). The fetch tool read the first 100,000 characters.
- The UBS page on the SDBH ([translation.bible](https://translation.bible/tools-resources/semantic-dictionary-of-biblical-hebrew/)). It says only that the dictionary "is based on semantic domains, comparable to Louw and Nida's" lexicon. It names de Blois as editor, "assisted by Prof. Dr Enio R. Mueller".

**What the chapter says, as the fetch tool reported it.**

- **Sources of meaning.** De Blois lists context, etymology, the ancient versions, older dictionaries and extra-biblical evidence. He ranks context first: "the most reliable source of information regarding the meaning of a word is the context" (p. 4).
- **Four cognitive domains.** He proposes four basic cognitive domains for Hebrew events: POSITION, CONNECTION, PERCEPTION and DESCRIPTION (pp. 6–8). The second level of the released Events domain matches these: Description, Position, Connection and Perception.
- **A semantic grid.** He proposes a grid for analysing a root. One axis runs from physical, to non-physical, to relation. The other axis runs from state or process, to action, to causative.
- **Metaphor.** "most metaphors are not accidents that happen occasionally, but … a structural part of language" (p. 9).
- **Method in a case study.** In a study of the root שמט (*šmṭ*), he starts from a use whose sense is not disputed. He places the other passages in the grid by context and by comparison with the ancient versions (pp. 14–20).
- **Not covered.** The chapter does not address idioms. It does not use the definition symbols of the released dictionary.

### 2.5 What this confirms, corrects or adds

- **R1 section 1.4: confirmed and made first-hand.** The SDBH defines each sense, classifies it by lexical domain, and assigns references under each sense. R1's remark that the codes are "opaque" no longer holds: the domain tables are open.
- **R1 requirement R2 and R1 requirement R3: confirmed, with a working model.** The released definitions show one way to meet these requirements. They state a core class ("="), then typical function or association ("►", "≈"), and for an extension the image behind it ("◄ as if …"). The matrix could adopt a notation of this kind. Its symbols should be defined in the matrix's own documentation, since the SDBH key was not found.
- **R1 requirement R7 and R2 requirement R20: confirmed in principle; one point corrected.** The SDBH keeps lexical and contextual domains apart, but the open release carries only the lexical half. Anyone using the open data gets the contextual domain per word only through Macula's mapping, which uses older code numbers.
- **R1 requirement R10, R2 requirement R7 and R3 requirement R24: confirmed and added to.** The SDBH sets up an extended meaning as a separate sense. It records the source domain of the extension, and often a literal paraphrase with "literally: …; hence: …". The "hide face" senses show a further point. One expression can have two different extended senses in different contexts, so an expression needs its own sense inventory. This also supports **R2 requirement R9**.
- **R2 requirements R1 and R2: confirmed as unmet by the existing works.** Both UBS dictionaries record idioms only as senses of one head word, with a collocation string. The Hebrew index puts the expression sense on the head word alone.
- **R1 requirement R12: confirmed.** The SDBH records sense hierarchy by an `Indent` level.
- **R1 requirement R5 and R1 requirement R19: added to.** The SDBH carries per-sense edit dates and flags for machine-generated text and for recommended human checking. This is a model for recording provenance at the level of the sense.
- **R4 requirement R11: added to.** The SDBH puts Aramaic in the same entry as the Hebrew, as a separate base form with its own senses. HALOT and BDB use a separate section. Either way, Aramaic senses are kept distinct.
- **R3 requirement R9: confirmed.** The SDBH domains are defined by semantic features ("All supernatural beings and their manifestations"). They are not theological categories.

---

## 3. STEPBible: the proper-name data (TIPNR) and the documentation of its sense tags

### 3.1 The gaps

- **R3, "Gaps in this research".** The STEPBible "Proper Nouns" folder could not be opened, "so no raw record is reproduced here".
- **R1, section 1.13.** R1 could not open the methodology document at TinyURL.com/UpgradingTags. It did not find the documentation of the disambiguated Strong's numbers.
- **The task's priority 2.**

### 3.2 What I read

- `Proper Nouns/TIPNR - Translators Individualised Proper Names with all References - STEPBible.org CC BY.txt`: its header in full, and a sample of records;
- `README.md`;
- the header of `Translators Amalgamated OT+NT/TAHOT Gen-Deu - Translators Amalgamated Hebrew OT - STEPBible.org CC BY.txt` (TAHOT is the Translators Amalgamated Hebrew Old Testament);
- the document "Disambiguated tagging in STEPBible", reached from [TinyURL.com/STEP-Disambiguated](https://tinyurl.com/STEP-Disambiguated), which redirects to a [Google document](https://docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/preview). I read it through the fetch tool's text export;
- the document "Using Instances in STEPBible for upgrading tags", reached from [TinyURL.com/UpgradingTags](https://TinyURL.com/UpgradingTags), which redirects to a [Google document](https://docs.google.com/document/d/1wVZPX1ROtUt53Ur5bkzKcDjKwwynbqOl-ZMpokX0R3Q/preview). I read it the same way;
- the record of Instone-Brewer's article ([HIPHIL Novum](https://tidsskrift.dk/hiphilnovum/article/view/142739)).

### 3.3 What I found: TIPNR

**Header.** The file calls itself "Proper Nouns in the ESV (+ differences in KJV & NIV) with unique tag for each individual and location". It "Lists all forms of the names with Hebrew/Greek and an exhaustive list of occurences". (ESV is the English Standard Version; KJV the King James Version; NIV the New International Version.)

**Decision rule and uncertainty.** The header states the rule: "Decisions are based on maximum links, minimum anonymous individuals, and maximum coherence with the Hebrew text, in that order." It also says: "(?) indicates a decision based on an ambiguity e.g. Jahdai@1Ch.2.47(?)". Records end with an `@Ambiguity=` field. R3 did not report this field.

**Record format for persons.** Records are separated by "$".

- **Header line.** It holds:
  - the unified name with its identifier, for example `Aaron@Exo.4.14-Heb=H0175`;
  - a description;
  - "Parents Male+Female", "Siblings", "Partners" and "Offspring", each given as unique names;
  - "Tribe/Nation of father";
  - a summary description beginning "#";
  - "Type".
- **Sub-record lines.** Each begins "–". It holds the "Significance" (the kind of name form), the unique name, "dStrong«eStrong=Heb/Grk", the translated name and "All Refs".
- **A "– Total" line.** It merges all forms.
- **Four description fields.** `@Briefest`, `@Brief`, `@Short` and `@Article`.

**Kinds of name form.** The header defines these values of "Significance": Named, Name combined, Spelled, Spelled combined, Aramaic, Aramaic combined, Greek, "LXX addition", "(same form with Variant)", "(same form with alt. meaning)", "(same ref[s] with alt Tags)", "(same ref[s] with Variant)", "Form (verb) OR (adjective)", "Mentioned" and Total. "LXX addition" is defined as "a name that occurs in the LXX but not in the Hebrew OT. LXX variants of names are NOT normally listed." "Mentioned" is "an individual that has no name or specific referent in the Bible, or someone needed to link people in in genealogies".

**Sample record, the header's own example.** The record for Aaron has these lines:

- the header line, `Aaron@Exo.4.14-Heb=H0175`, "High Priest living at the time of Egypt and Wilderness", with parents, siblings, partner, offspring and "Tribe of Levi";
- a line "– Named", with `H0175«H0175=אַהֲרֹן` (*ʾahărōn*) and the full list of Hebrew references;
- a line "– Greek", with `G0002«G0002=Ἀαρών` (*Aarōn*) and five New Testament references;
- a line "– Total", with "H0175, G0002".

So a person's Hebrew and Greek name forms are joined under one record. Each keeps its own list of references.

**Types.** The header lists these values of "Type": Male, Female, Group, Place, Language, Time, Supernatural, Musical, Star, Title ("of a leader eg Rabbi, Governor") and Other. The counts are:

| Type | Records |
|---|---|
| Male | 2,854 |
| Place | 1,006 |
| Female | 199 |
| Group | 88 |
| Supernatural | 39 |
| Musical | 16 |
| Other | 12 |
| Time | 10 |
| Title | 7 |
| Language | 4 |
| Star | 4 |

The seven "Title" records are capitalised words that some translations leave untranslated. The file's own examples include Asiarch (Ἀσιάρχης, *Asiarchēs*), "Title of a leader", and Tarpelite, a "Word sometimes translated as a title".

**Variants.** The header defines abbreviations for text forms: NA (Nestle-Aland 27/28), TR (Textus Receptus), LXX, LC (Leningrad Codex), LQ (Leningrad Qere), LK (Leningrad Ketiv), MT (Masoretic Text), MV and ME.

**Machine-written text.** The header says `@Brief`, `@Short` and `@Article` are "Adapted from the output by Claude 3 Opus AI in April 2024". `@Briefest` is "frequently missing".

### 3.4 What I found: the documentation of the sense tags

**"Disambiguated tagging in STEPBible".** As the fetch tool reported it, the document lists eight aims of the disambiguated numbers. Two are quoted directly: "Joining together Strong numbers that refer to the same word" and "Separating different meanings of the same word". Other aims cover:

- joining Hebrew and Aramaic forms of a name;
- separating people who share a name;
- separating verb stems.

Its examples are H0639 (*ʾap*), which "can mean 'face', 'nose', or 'anger'", and H1540 (*gālâ*), "to uncover" in Qal, "to strip naked" in Piel and "to exile" in Hiphil. The document explains a "~" approximation marker because "most differences are due to human tagging". It says "country" and "planet" were not separated because the distinction is "often uncertain". The tool found no figures, and no account of whether sub-meanings were assigned by machine or by hand. Multi-word units and idioms are not discussed.

**"Using Instances in STEPBible for upgrading tags".** This is not a method for choosing senses. It is a method for aligning simply-tagged translations with the disambiguated data, instance by instance. If the same simple Strong's number occurs twice in a verse, the instances are marked "_A", "_B" and so on. The tags are aligned by a sequence of rules. Cases where the counts do not match are flagged "for manual checking". The examples are Luke 6:48, Mark 14:46, Matthew 7:18 and John 1:1.

**TAHOT header, read directly.** It confirms R1:

- a "+" in the dStrongs column "indicates the same tag also covers the next Hebrew word";
- "Conjoin word" is "Not yet implemented";
- the "Expanded Strong tags" column gives each tag "its sub-meaning after ' » ' where appropriate".

It adds that names carry unique identifiers such as "Abram»Abraham@Gen.11.26-1Pe". It says "The ID and the accompanying dStrong number belongs to only one individual who is distinct from anyone else who shares any of their names". It also records Septuagint-based additions to the Hebrew as text type "X": "extra words based on LXX, expressed in Hebrew as in the apparatus of BHS pr BHK" (BHS is *Biblia Hebraica Stuttgartensia*; BHK is *Biblia Hebraica* edited by Kittel).

**Citation of Instone-Brewer's article.** The journal page gives "*HIPHIL Novum* 5, no. 2 (2019): 102–125", DOI 10.7146/hn.v5i2.142739. R1 cites it as 5.2. R4 section 5.1 cites it as "2.2", which is wrong.

### 3.5 What this confirms, corrects or adds

- **R3 section 1.12: confirmed, with first-hand records.** It adds the `@Ambiguity` field, the "LXX addition" and "Mentioned" kinds of name form, and the full list of types. This supports **R3 requirements R16, R17, R18, R21, R22 and R23**.
- **R1 requirement R15 and R3 requirements R11 and R14: qualified.** TIPNR's "Title" type has only seven records. They are untranslated capitalised words, not titles in the sense R3 discusses. TIPNR cannot serve as a register of titles or designations. R1's remark that STEPBible is "the only place among the works studied where *titles* are a marked category" holds only in this narrow sense.
- **R3 requirement R21: confirmed.** The ranked decision rule and the "(?)" marker are stated in the file itself.
- **R1 requirement R5: added to.** TIPNR's descriptions are machine text, adapted by the editors. The identifications are editorial decisions under a stated rule. The two must be kept apart if the matrix draws on TIPNR.
- **R1 section 1.13: the UpgradingTags gap is closed.** That document aligns tags by instance and flags mismatches for manual checking. It does not show how a sense was chosen for an occurrence. The sense-assignment method remains documented only by Instone-Brewer's article, as R1 reported.
- **R4 section 5.1: citation corrected** to *HIPHIL Novum* 5.2 (2019) 102–125. This bears on **R4 requirement R13** only as a matter of citation.
- **R2 requirement R14: confirmed as unmet by STEPBible.** The only multi-word device in TAHOT is "+" for the next word. Conjoining is not implemented.

---

## 4. Tov on Septuagint words that carry Hebrew meanings

### 4.1 The gap

- **R4, section 6, item 1.** Tov, "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings": "what his dimensions are, and his criteria for when a Greek word carries a Hebrew meaning".
- **The task's priority 3.**

### 4.2 What I read

- The Hebrew University record of "Three Dimensions of LXX Words" ([CRIS record](https://cris.huji.ac.il/en/publications/three-dimensions-of-lxx-words/)). It confirms *Revue Biblique* 83.4 (1976) 529–544 and the reprint in *The Greek and Hebrew Bible* (1999). It has no abstract.
- Emanuel Tov, "Some Thoughts on a Lexicon of the LXX", in the *Bulletin of the International Organization for Septuagint and Cognate Studies* (BIOSCS) 9 (1976). The society hosts the volume ([BIOSCS 9, PDF](https://septuaginta.uni-goettingen.de/static/ioscs/pdf/volumes/bioscs9.pdf)). I read it through the fetch tool. The tool warned that the scan is garbled by optical character recognition in places, and that it had restored a few words.

The fetch tool was also used on three other documents, in search of an account of the "Three Dimensions" essay. None contained one:

- Rösel's essay on Gesenius and the Septuagint ([Tübingen repository](https://publikationen.uni-tuebingen.de/xmlui/bitstream/10900/160638/1/Roesel_084.pdf));
- Whittle's 2021 University College London thesis ([UCL Discovery](https://discovery.ucl.ac.uk/10144380/2/BW%20PhD%20FULL%20corrected%20redacted.pdf)), first 100,000 characters only;
- a 2016 essay by Tov on the Torah ([Hebrew University Bible Project](https://bibleproject.huji.ac.il/sites/default/files/he_bible_project/files/e._tov1.pdf)).

### 4.3 What I found

The BIOSCS article is from the same year as "Three Dimensions". It sets out Tov's view of what a Septuagint lexicon must record. The fetch tool returned these points, with page numbers:

- **The aim.** Septuagint lexicography aims at "recovering the meanings of the words in the translation which were intended by the translator" (p. 23). "The main purpose of the lexicon is to record those meanings … which probably were intended by the translators" (p. 42).
- **Two levels.** The lexicographer "should describe the meanings of LXX words on two different levels" (p. 38). The first "relates to the meaning of the word before it entered the LXX" (p. 39). The second "refers to the stage when the word came to be used as a stereotyped equivalent" (pp. 39–40).
- **Stereotyped renderings.** A stereotyped rendering is "a rendering which represents a certain Hebrew word" in most of its occurrences (p. 35). Tov's example is διαθήκη (*diathēkē*, in ordinary Greek "testament, disposition"). Because "the translators hardly used the Greek noun for other Hebrew words", "the meaning of diatheke in the LXX would have to be expressed as berit" (p. 35). (בְּרִית, *bĕrît*, is usually translated "covenant".)
- **The criterion and its limit.** "ideally, we might expect statistical data to show clearly that the Greek word in question is the main equivalent", but "the statistical data need to be used with great caution" (p. 36).
- **Etymologizing renderings.** "the description of the meaning of such a rendering depends on the recognition of the etymologizing process" (p. 37). Such renderings "must be indicated as such in a lexicon of the LXX" (p. 37). Such a word reflects "that meaning of the Hebrew word which the translator had in mind" (p. 38).
- **What an entry records.** "Hebrew equivalents are mentioned when the editor believes that the Hebrew word expresses best the content" of the Greek word (p. 42). Marked details include "Lexical Hebraisms", "LXX neologisms", "Specific statistical details", and "Full coverage of the words, that is the lexicon serves as a concordance" (p. 43). The working card records the Greek word in context and "its Hebrew equivalent, either the one found in the MT or the presumed one" (p. 43).

I could not read "Three Dimensions" or "Greek Words and Hebrew Meanings". The three dimensions are therefore not stated here (section 7).

### 4.4 What this confirms, corrects or adds

- **R4 requirement R7: confirmed and sharpened.** Tov does not assume that a regular rendering carries the Hebrew meaning. He asks for the case to be shown, with statistics used "with great caution". He also names the cases where it does happen: stereotyped renderings and etymologizing renderings. A recorded judgement that a Greek word carries a Hebrew sense should state which of these kinds it is.
- **R4 requirement R10: added to.** Tov's two levels mean a Septuagint word needs two descriptions: its meaning in Greek before the Septuagint, and its meaning as a stereotyped equivalent. The matrix should be able to record both against a Septuagint occurrence, marked as separate kinds of statement.
- **R4 requirement R1: confirmed.** Tov's working card keeps the Hebrew equivalent apart from the meaning. It also distinguishes the equivalent "found in the MT" from "the presumed one". This bears on **R4 requirement R4** (the Greek may reflect a different Hebrew text) and on **R4 requirement R5** (certainty).
- **R4 requirement R6: confirmed.** Tov asks for "Specific statistical details".
- **R1 requirement R14: confirmed as inference.** Tov's aim, the meaning intended by the translator in each place, requires the link between the Hebrew and the Greek to be made at the level of the occurrence and the sense.

---

## 5. Sample entries of BDAG, HALOT and DCH

### 5.1 The gaps

- **R2, section 4.** R2 lists "BDAG, HALOT and DCH entries themselves". (BDAG is Bauer, Danker, Arndt and Gingrich's Greek-English lexicon of the New Testament; HALOT is Koehler and Baumgartner's *Hebrew and Aramaic Lexicon of the Old Testament*; DCH is the *Dictionary of Classical Hebrew*.)
- **R4, section 6, item 2.** "A sample BDAG entry … whether and how Hebrew equivalents appear".
- **R1, section 1.2.** R1 marked as unverified that HALOT is arranged alphabetically. It did not know whether every occurrence is listed.
- **The task's priority 4.**

### 5.2 What I read

- The preface and first sample pages of Danker's *Concise Greek-English Lexicon of the New Testament* (2009), from the publisher ([University of Chicago Press PDF](https://chicagoreference.com/Misc/Chicago/9780226136158_preface.pdf)). R2 had used this preface. I read it again for the sample entries and for any mention of Hebrew or the Septuagint.
- Paul W. Ferris Jr., "A Guide to the Use of HALOT", Bethel Seminary ([PDF](https://people.bethel.edu/~pferris/otcommon/Hebrew/hebrew-guides/HEBSTGD012.pdf)).
- Searches for a publisher's sample of BDAG proper. These found Bill Mounce's page on BDAG ([billmounce.com](https://billmounce.com/bdag)), which has no sample entry. Other candidates (a Scribd copy, a JETS PDF on a mirror host) could not be reached.

### 5.3 What I found

**Danker's Concise Lexicon.** As the tool reported it:

- **Etymology.** "The etymological feature, enclosed in square brackets, includes a gloss or translation equivalent, ordinarily one word" (p. v).
- **Hebrew and Aramaic origins.** These are tagged in that bracket. The sample entries show "[Heb. 'father of a multitude']" under Ἀβραάμ (*Abraam*, Abraham), "[Aram.]" under ἀββά (*abba*, "father"), and "[Heb.]" under Ἁγάρ (*Hagar*). The preface does not mention the Septuagint.
- **Definitions.** Each meaning unit is "introduced by a defining phrase or statement of meaning in light font within single quotation marks". "Sometimes an extended definition is not necessary, and the initial gloss itself (in bold italics) serves as the meaning" (p. vi).
- **Phrases.** "Special phrases in the Greek text may be included and rendered in italics (ἀγανακτέω, κολλάω)" (p. vi). (*aganakteō*, "be indignant"; *kollaō*, "join".) In the sample entries ἀβαρής (*abarēs*, "not burdensome") and ἀγαλλιάω (*agalliaō*, "rejoice"), phrases stand after the definition and before the references.

**HALOT.** As the tool reported Ferris's guide:

- primary glosses are in bold type after the word class;
- cognates and extra-biblical usage come right after the headword, and "may be instructive but not determinative";
- "A dagger (†) marks an entry that cites all occurrences of the word";
- derived forms have their own alphabetical entries, with a cross-reference from the root;
- the Aramaic words are treated separately, at the end of the Hebrew section.

The guide does not describe how senses, phrases or the Septuagint appear in an entry.

**DCH and BDAG proper.** I found no sample entry of either that I could open. The SDBH's abbreviation list cites both HALOT and DCH (section 2.2), so the SDBH compares itself with them in notes.

### 5.4 What this confirms, corrects or adds

- **R1 section 1.2: two unverified points closed.** HALOT is arranged alphabetically, with derived forms entered separately. It lists every occurrence only for entries marked with a dagger. For other entries the references are a selection.
- **R4 section 6, item 2: partly closed.** In Danker's Concise Lexicon a Hebrew or Aramaic link appears only as an etymological note in brackets, mostly on names and loanwords. It does not appear as a Septuagint equivalent within a sense. Whether BDAG proper cites Hebrew equivalents within senses remains unconfirmed.
- **R2 requirements R1 and R5: confirmed.** In Danker's practice a phrase is placed inside the sense of one word, in italics, after the definition. It is not a headword of its own.
- **R1 requirement R6: confirmed.** HALOT's partial citation for most entries is one more reason the matrix must derive its occurrence lists from its own reading. It must not copy them from a lexicon.

---

## 6. The remaining items in the gap lists

### 6.1 OpenText.org (R4, section 6, item 5; R4 section 5.3)

**What I read.**

- In [OpenText-org/GNT_annotation_v1.0](https://github.com/OpenText-org/GNT_annotation_v1.0): `README.md`, `LICENSE.md` and `18_philemon_full.xml` (the shortest book).
- In [OpenText-org/context-annotation](https://github.com/OpenText-org/context-annotation): `README.md`.

**What I found.** The annotation is the "OpenText.org v0.11 syntax annotations that were given to Logos Bible Software … in 2005". Christopher Land migrated it to an inline XML format and moved it to the text of Nestle-Aland 28. The file header names the editors as Stanley E. Porter, Matthew Brook O'Donnell and Jeffrey T. Reed. The licence is CC BY-SA 4.0.

- **Units.** There are three levels: clause (`seg type="cl"`), word group (`seg type="wg"`) and word (`w`). Within a word group, words have the functions head, definer, qualifier, specifier and relator. At clause level the functions are subject, predicator, complement, adjunct, connector, addressee and conjunction.
- **Discontinuous units.** "For discontinuous units, @next and @prev have been used with reference to the @xml:id value of the following or preceding part."
- **Semantic domains.** Each word carries `domains` and `subdomains` attributes. In Philemon the `subdomains` values are Louw-Nida entry numbers, for example 93.294 and 37.117. One word can carry more than one, for example "93.387 53.82".
- **Context annotation.** The second repository gives OpenText 2.0 "context" trees. These have `turn` units ("each time someone speaks"), turn segments with titles, and `move` units. "projected speech is enclosed in a distinct turn element", with "up to 4 levels of discourse". The README's example is Mark 1:2–3. There, the words introduced by "as it is written in Isaiah the prophet" form a second-order turn, and the words of "the voice" within it form a third-order turn. Each word has a `clearId` matching Macula Greek. "The projection data has been manually reviewed at least once."

**What it confirms, corrects or adds.**

- **R4 section 5.3: confirmed.** The units are word groups and clauses, in the New Testament only, with Louw-Nida domains, and no link to Hebrew.
- **R2 requirement R14: confirmed.** OpenText's `next` and `prev` links are a working model for discontinuous spans.
- **R4 requirement R8: added to.** The context trees mark a quotation as embedded speech, a span with its own speaker. They do not link it to its source passage.
- **R3 requirement R19: confirmed.** OpenText keeps the Macula word identifiers, so OpenText, Macula and the matrix can share them.

**Still open.** I did not find an "annotation guide" as such. The OpenText website and its GitHub Pages site were not reachable.

### 6.2 UBS per-word index and parallel passages (new; bears on R4 section 6 and R2)

**What I read.**

- In [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license): `parallel passages/README.md` and `parallel passages/ParallelPassages.xml`;
- `index/WLC/JSON/MARBLELinks-GEN.json` and `index/WLC/JSON/MARBLELinks-DEU.json`.

**Per-word index.** Each Hebrew word, keyed by its Macula identifier, has these fields: `LexicalLinks`, `ThematicLinks`, `TextualLinks`, `ImageLinks`, `MapLinks`, `ArticleLinks` and `SectionLinks`.

- In Genesis, 15,964 of 16,010 words have one lexical link, and 46 have two.
- `ThematicLinks` point to UBS thematic resources, for example "Flora:5.1.2".
- `TextualLinks` point to the UBS Hebrew Old Testament Text Project, for example "HOTTP0".

This is the UBS source of the per-word senses that Macula carries. It also shows that UBS links words to themes and images separately from their senses.

**Parallel passages.** The README describes "a database with parallel passages in the Old and New Testament including OT quotes in the NT". In it "numberings mark the words that have a more or less exact match in the other passage(s)". Each word gets a digit: 0 means no match, 1 a partial match, 2 a full match. Higher digits repeat these with line-break hints for display.

For a New Testament quotation, "the actual text that is quoted is from the Greek translation of the Hebrew text, the Septuagint (LXX). So the numbering applies to the LXX words, not the Hebrew." The file holds 2,193 passage groups. 249 of them join Old and New Testament passages.

**What it confirms, corrects or adds.**

- **R4 requirements R8 and R9: added to.** This is an open dataset of Old Testament passages quoted in the New Testament. Its unit is the verse group, with word-level match flags. It does not record which word matches which, and it does not name the form of text cited. It does, though, record the fact that a quotation follows the Septuagint, by numbering the Septuagint words. The matrix could use it as a list of candidates for links between corpora. The kind of correspondence (**R4 requirement R4**) and the form of text cited (**R4 requirement R9**) would still have to be recorded by reading.
- **R3 requirements R1 and R2: confirmed.** UBS keeps lexical links and thematic links as separate fields on each word.

### 6.3 Open Scriptures Hebrew Bible (R2, section 4)

**What I read.** The project README ([raw README](https://raw.githubusercontent.com/openscriptures/morphhb/master/README.md)).

**What I found.** Each word carries three attributes: `lemma` ("an augmentation of Strong's numbers", for example `c/m/6529`), `morph` (for example `HC/R/Ncmsc`), and `id`. The `id` is "a unique, immutable id for every word in the Hebrew Bible". It is meant to let "software … easily associate other data with particular words". The project has no sense layer and no expression layer.

**What it confirms, corrects or adds.**

- **R2 requirement R24: confirmed.** The project has no expression layer.
- **R1 requirement R16: confirmed and added to.** The project offers immutable word identifiers, and Macula has taken over its morphology. The matrix should key its occurrence records to such identifiers.

### 6.4 NIDNTTE sample article (R4, section 6, item 3)

**What I read.** Moisés Silva's essay on Zondervan Academic, dated 10 November 2014 ([Zondervan Academic](https://zondervanacademic.com/blog/why-biblical-dictionaries-are-a-mixed-blessing-new-nidntte-introduction)). (NIDNTTE is the *New International Dictionary of New Testament Theology and Exegesis*.)

**What I found.** The essay does not describe the sections of an article or the form of the Hebrew-equivalent data. It warns that dictionaries "may reinforce our tendency to view words as isolated entities". This supports **R3 requirement R2**. The gap remains open.

### 6.5 Lexham reverse-interlinear Septuagint and *Lexham Theological Wordbook* (R4, section 6, item 6)

**What I read.**

- The Logos product page for the Greek-Hebrew reverse interlinear Septuagint ([Logos](https://www.logos.com/product/25553/the-greek-hebrew-reverse-interlinear-septuagint)). It redirected to a sign-in page, as R4 found.
- A Logos community thread ([Logos forum](https://community.logos.com/forums/t/92730.aspx)). It concerns a different resource, the English-Greek interlinear of the *Lexham English Septuagint* with Swete's text. Rick Brannan calls that resource "a work in progress".

The gap remains open.

### 6.6 HALOT and Vogt on Aramaic cognates (R4, section 6, item 7)

Ferris's guide confirms only that HALOT treats Aramaic separately, at the end (section 5.3). The SDBH puts Aramaic as a separate base form within the Hebrew entry, under a shared lemma (section 2.2, point 10). The entry סתר (*str*) shows that the Aramaic sense ("to destroy") can differ wholly from the Hebrew senses ("hide"). This supports R4's caution under **R4 requirement R11**: "A shared root … is a relation of form. It is not a statement of shared sense."

How HALOT and Vogt cite Hebrew cognates in Aramaic entries was not read. The gap remains open.

### 6.7 UBS Handbooks; book-length conceptual-metaphor studies (R2, section 4)

Not attempted, for lack of fetch allowance. These remain open.

### 6.8 IVP "How to Use This Dictionary"; Mettinger; Barr (R3; R4, section 6, item 8)

A publisher's excerpt that a search offered from InterVarsity Press ([IVP excerpt](https://ivpress.com/Media/Default/Downloads/Excerpts-and-Samples/A0972-excerpt.pdf)) turned out to be *The Authority of the Septuagint* (2025). It has no "How to Use" section. Mettinger's monograph and Barr's *The Semantics of Biblical Language* were not available in any copy I could confirm as legitimate. These remain open.

---

## 7. Gaps not closed, and why

| Gap | Report | Why not closed |
|---|---|---|
| The key to the SDBH definition symbols ►, ≈, ◄ | R1 (new from this report) | Not in the open release. The MARBLE site needs JavaScript. De Blois's 2013 chapter does not use the symbols. |
| The SDBH contextual meanings and glosses | R1 1.4; R2 R20 | The open release has only lexical meanings. Per-word contextual domains exist only in Macula's older-numbered mapping. |
| How the Greek Louw-Nida codes were assigned word by word, by reading or by machine | R1 1.12; R3 1.14 | The UBS README credits SIL with the references. No document read states the method. |
| Whether two senses on one Hebrew word are alternatives or both intended | R1 R4; R3 R25 | No document read explains it. |
| Tov, "Three Dimensions of LXX Words" and "Greek Words and Hebrew Meanings" | R4 6.1 | No legitimate copy was reachable. Copies offered by search appeared to be unauthorised and were not opened. Tov's 1976 BIOSCS article was read instead. |
| BDAG and DCH sample entries | R2 4; R4 6.2 | No publisher sample was reachable. Danker's Concise Lexicon was read as the nearest substitute. |
| NIDNTTE article structure | R4 6.3 | The publisher's excerpt does not show it. |
| Lexham reverse interlinear method; *Lexham Theological Wordbook* arrangement | R4 6.6 | Product pages need sign-in. |
| HALOT and Vogt on Aramaic cognates | R4 6.7 | No sample was reachable. |
| Barr, *The Semantics of Biblical Language*, read directly | R3; R4 6.8 | Under copyright; no legitimate copy online. |
| IVP "How to Use This Dictionary"; Mettinger's method | R3 | Not reachable. |
| UBS Handbooks; book-length conceptual-metaphor studies | R2 4 | Not attempted, for lack of fetch allowance. |
| The OpenText.org annotation guide itself | R4 6.5 | Its website and its GitHub Pages site were refused by the network. The data and READMEs were read. |

---

## 8. Summary of effects on the earlier requirements

**Confirmed.**

- R1 requirements R2, R3, R6, R12 and R14;
- R2 requirements R1, R2, R5, R14 and R24 (the last qualified; see below);
- R3 requirements R1, R2, R9, R16–R19, R21 and R23;
- R4 requirements R1, R6, R7, R10 and R11.

**Corrected.**

- R1 section 1.12, inference about the SDBH transfer. UBS assigned the senses to words. Clear aligned identifiers.
- R3 section 1.14. Lettered Louw-Nida numbers do name individuals.
- R3 requirement R25, its trace. Multiple codes are not always alternatives.
- R4 section 5.1, citation. *HIPHIL Novum* 5.2, not 2.2.
- R1 section 1.13. The UpgradingTags document is an alignment method, not a sense-choice method.

**Added to.**

- **R1 requirement R4 and R3 requirement R25.** Distinguish three cases: undecided senses; a word sense plus an expression sense; membership of two expressions.
- **R1 requirement R5.** The provenance of each Macula layer is now documented: hand-checked, partly checked, or machine-made and unchecked. The SDBH records per-sense machine-text flags.
- **R1 requirement R16.** Outside sense codes are not stable across releases. Store the release with the code, and key occurrences to immutable word identifiers.
- **R1 requirement R10, R2 requirement R7 and R3 requirement R24.** Record the source of an extended sense, as the SDBH does. Allow one expression to have more than one sense.
- **R1 requirement R15 and R3 requirements R11 and R14.** TIPNR's "Title" type is too narrow to serve as a register of titles.
- **R4 requirements R7 and R10.** Tov's two levels, and his stereotyped and etymologizing renderings, as kinds of recorded judgement.
- **R4 requirements R8 and R9.** The UBS parallel-passages data, and the OpenText context trees, as sources of candidates for quotation links.
- **R4 requirement R11.** In the SDBH the Aramaic is a separate base form, and its senses may differ wholly from the Hebrew.

---

## 9. Sources opened

Repositories, read from clones at the commits given in section 0.2:

- [Clear-Bible/macula-hebrew](https://github.com/Clear-Bible/macula-hebrew)
- [Clear-Bible/macula-greek](https://github.com/Clear-Bible/macula-greek)
- [STEPBible/STEPBible-Data](https://github.com/STEPBible/STEPBible-Data)
- [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license)
- [OpenText-org/GNT_annotation_v1.0](https://github.com/OpenText-org/GNT_annotation_v1.0)
- [OpenText-org/context-annotation](https://github.com/OpenText-org/context-annotation)
- [Open Scriptures Hebrew Bible README](https://raw.githubusercontent.com/openscriptures/morphhb/master/README.md)

Web pages, read through the fetch tool:

- [Tov, "Some Thoughts on a Lexicon of the LXX", BIOSCS 9 (1976)](https://septuaginta.uni-goettingen.de/static/ioscs/pdf/volumes/bioscs9.pdf)
- [Hebrew University record, "Three Dimensions of LXX Words"](https://cris.huji.ac.il/en/publications/three-dimensions-of-lxx-words/)
- [Rösel, Tübingen repository](https://publikationen.uni-tuebingen.de/xmlui/bitstream/10900/160638/1/Roesel_084.pdf) (no relevant content)
- [Whittle, UCL thesis](https://discovery.ucl.ac.uk/10144380/2/BW%20PhD%20FULL%20corrected%20redacted.pdf) (no relevant content in the part read)
- [Tov, *Textus* 26 (2016), Hebrew University Bible Project](https://bibleproject.huji.ac.il/sites/default/files/he_bible_project/files/e._tov1.pdf) (no relevant content)
- [Danker, *Concise Greek-English Lexicon*, preface and sample pages](https://chicagoreference.com/Misc/Chicago/9780226136158_preface.pdf)
- [Ferris, "A Guide to the Use of HALOT"](https://people.bethel.edu/~pferris/otcommon/Hebrew/hebrew-guides/HEBSTGD012.pdf)
- [Mounce on BDAG](https://billmounce.com/bdag) (no sample entry)
- [de Blois, "The Semantic Structure of Biblical Hebrew" (2013), Gorgias Open Repository](https://www.gorgiaspress.com/images/uploaded/Gorgias%20Open%20Repository/978-1-61719-027-8_QAOK.pdf)
- [UBS, Semantic Dictionary of Biblical Hebrew page](https://translation.bible/tools-resources/semantic-dictionary-of-biblical-hebrew/)
- ["Disambiguated tagging in STEPBible"](https://docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/preview), via [TinyURL](https://tinyurl.com/STEP-Disambiguated)
- ["Using Instances in STEPBible for upgrading tags"](https://docs.google.com/document/d/1wVZPX1ROtUt53Ur5bkzKcDjKwwynbqOl-ZMpokX0R3Q/preview), via [TinyURL](https://TinyURL.com/UpgradingTags)
- [Instone-Brewer, *HIPHIL Novum* 5.2 (2019)](https://tidsskrift.dk/hiphilnovum/article/view/142739)
- [Silva, Zondervan Academic, 2014](https://zondervanacademic.com/blog/why-biblical-dictionaries-are-a-mixed-blessing-new-nidntte-introduction)
- [Logos product page](https://www.logos.com/product/25553/the-greek-hebrew-reverse-interlinear-septuagint) (redirected to sign-in)
- [Logos community thread](https://community.logos.com/forums/t/92730.aspx)
- [IVP excerpt, *The Authority of the Septuagint*](https://ivpress.com/Media/Default/Downloads/Excerpts-and-Samples/A0972-excerpt.pdf) (not the item sought)

---

I prayed in secret before beginning and again at the close, with thanksgiving and in the name of Jesus, that the Lord would guide this work by His Spirit, keep it correct and free from error, and let it introduce no error into His word.
