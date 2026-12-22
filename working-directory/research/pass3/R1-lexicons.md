# R1. How the major lexicons of Biblical Hebrew, Aramaic, Septuagint Greek and New Testament Greek organise meaning into senses and assign occurrences to senses

Pass 3, phase 1, research report R1. Written under the common brief, /mnt/project-files/matrix/pass3/research/BRIEF-common.md.

## 0. Scope, method and limits of this report

This report studies printed lexicons and digital datasets. It asks the same questions of each one. What is its unit of meaning? How does it tell one sense from another, and how does it state a sense? How does it assign the occurrences in the text to senses? How does it handle expressions, idioms, figures, titles and images? How does it relate Hebrew, Aramaic and Greek, and the Old Testament (OT), the Septuagint (LXX) and the New Testament (NT)?

The evidence is of three kinds.

1. **Primary data that I read directly.** These are the open machine-readable files. They include the Brown-Driver-Briggs XML of the Open Scriptures project, the Perseus XML of Liddell-Scott-Jones, the Macula Hebrew and Macula Greek files of Clear Bible, and the STEPBible lexicon and tagged-text files. I quote their field names and sample records as the files present them.
2. **Statements by the makers.** These include the readme and licence files of the datasets, the Cambridge Greek Lexicon project's introduction, Reinier de Blois's early programme article for the Semantic Dictionary of Biblical Hebrew, and David Instone-Brewer's article on the STEPBible data.
3. **Published reviews and studies.** For the copyrighted printed lexicons (Koehler-Baumgartner, Clines, Bauer-Danker, Louw-Nida, Muraoka, Lust-Eynikel-Hauspie and the Cambridge Greek Lexicon), I used reviews and studies that describe the entries and quote them.

**Limits.** These limits affect how far the report can be trusted.

- The printed lexicons are under copyright and are not open online. Except for Brown-Driver-Briggs and Liddell-Scott-Jones, which are open, I describe their entries from what reviewers report and quote. I have not handled the books themselves.
- The Semantic Dictionary of Biblical Hebrew site (semanticdictionary.org, now redirecting to marble.bible) renders only through JavaScript, and my fetch tool returned an empty page. The old sdbh.org pages on the theoretical framework now redirect to the same address. I could therefore not read de Blois's current statement of the framework. What I report about it comes from his early programme article and from a 2012 study that describes the dictionary.
- The web-fetch allowance for this session was shared with other agents and ran out several times. The network allowlist also blocked several hosts. Some sources I found by search could not be opened. Those sources are named as unread, or left out.
- My web reading passed through a fetch tool that extracts and condenses page text. Wording marked as a quotation is the wording the tool returned as quoted from the page. Before any quotation is used in a published document, it should be checked against the source.
- In keeping with the brief, I chose no sample words of my own. The example words below are the examples the sources themselves use, or the first records of a data file in its own order.

---

## Part 1. The works and resources, one by one

### 1.1 Brown-Driver-Briggs (BDB)

**What it is.** Francis Brown, S. R. Driver and C. A. Briggs, *A Hebrew and English Lexicon of the Old Testament*, first published in 1906. It covers Biblical Hebrew and Biblical Aramaic. It is "based on the Hebrew-German lexicon of Wilhelm Gesenius, translated by Edward Robinson", and it is "organized by (Hebrew) alphabetical order of three letter roots" ([Wikipedia, Brown-Driver-Briggs](https://en.wikipedia.org/wiki/Brown%E2%80%93Driver%E2%80%93Briggs)). The full text is open, and the Open Scriptures project has encoded it in XML ([BrownDriverBriggs.xml, Open Scriptures HebrewLexicon](https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml)).

**Unit of meaning.** The top unit is the **root**. Words derived from a root are printed under it. In the XML, a root entry is marked `type="root"`, and derived words follow it in the same `section`. Inside a word's entry the unit is the **sense**, encoded as `<sense n="1">`, `<sense n="2">` and so on. For verbs, senses are nested under the **stem** (`<stem>Qal</stem>`, Piel, Hiphil and so on), so the effective unit is root, then word, then stem, then numbered sense.

**How senses are distinguished and recorded.** A sense is stated by one or more short English **glosses**, tagged `<def>`. The XML's first full verb entry, the root אָבַד (*ʾābad*, "perish"), runs as follows:

- the headword and part of speech: `<pos>vb</pos>`;
- the gloss `<def>perish</def>`;
- cognate evidence in parentheses: Assyrian *abâtu*, Aramaic and Syriac;
- under `<stem>Qal</stem>`, a list of the attested forms by tense and person, each with references;
- then `<sense n="1"><def>perish</def>, <def>die</def>, of individuals (mostly late)`, followed by references.

Inside a sense, BDB groups references by notes on the subject or setting. Examples are "of individuals", "emphasis on morality", "Saul & Jonath., under fig. of weapons", "lion" and "caravan". It also quotes Hebrew phrases with their own references. The noun אָבִיב (*ʾābîb*, "fresh young ears; Abib") shows a fixed phrase given its own sense. Sense 2 is the construct expression חֹדֶשׁ הָאָבִיב (*ḥōdeš hāʾābîb*, "month of ear-forming … Abib"), and the entry explains it as a month name with references.

**How occurrences are assigned.** BDB places references under the stem and sense they illustrate. For many words it is near-exhaustive. "+" marks further unlisted occurrences, and counts such as "+ 4t." are given. Assignment is by the editors' reading. Every occurrence is not always given, and the grain of assignment is the reference (book, chapter and verse), not the word token.

**Expressions, idioms, figures.** Phrases are quoted in Hebrew within the sense they belong to, or given a numbered sense of their own, as in the *ʾābîb* example above. Figurative use is marked by labels such as "fig." inside a sense, not by separate entries. Parallel terms are marked with ∥.

**Languages and corpora.** BDB is OT only. Biblical Aramaic has its own section. Cognates in other Semitic languages are given for etymology. BDB has no link to the LXX or the NT.

**Strengths.** It is detailed, its sense assignments come from reading, it covers stem and form, and it is open. In the Open Scriptures XML every reference is machine-linked (`<ref r="Num.17.27">`).

**Weaknesses and published criticism.**

- De Blois says the root order makes entries hard to find, and that BDB gives etymology too much weight ([de Blois, "Towards a New Dictionary of Biblical Hebrew Based on Semantic Domains"](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf)).
- Van der Merwe names BDB and Koehler-Baumgartner among "bilingual Biblical Hebrew–English dictionaries that provide mere translation glosses", resting on outdated semantic models ([van der Merwe, "Lexical Meaning in Biblical Hebrew and Cognitive Semantics: a Case Study", *Biblica* 87 (2006)](https://www.bsw.org/biblica/vol-87-2006/lexical-meaning-in-biblical-hebrew-and-cognitive-semantics-a-case-study/97/)).
- Hess calls BDB "the best that 19th-century lexicography had to offer" ([Hess, review of HALOT, *Themelios*](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/)).
- Lavrushko notes that the *Shorter Dictionary of Classical Hebrew Revised* is designed to replace BDB. It is arranged alphabetically, "in contrast to the BDB arrangement according to root" ([Lavrushko, review, *Journal of Language, Culture, and Religion* 6.2 (2025)](https://jlcr.diu.edu/article/146587.pdf)).

### 1.2 Koehler-Baumgartner, *The Hebrew and Aramaic Lexicon of the Old Testament* (HALOT)

**What it is.** HALOT is the English translation, made under M. E. J. Richardson, of the third German edition of Ludwig Koehler and Walter Baumgartner's lexicon (KBL3). The German fascicles appeared from 1967, and the Hebrew part was complete in 1990. Biblical Aramaic forms a separate part ([Hess, review, *Themelios*](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/)).

**Unit of meaning.** The unit is the word (lemma), arranged alphabetically rather than by root. Senses within an entry are lettered or numbered. (The alphabetical order is common knowledge about HALOT, but none of the pages I could open states it. Treat it as unverified here.)

**How senses are distinguished and recorded.** Hess describes one entry as a worked example. It records:

- occurrences and spellings in later Hebrew, Akkadian, Egyptian transcription and Arabic (cognates);
- a bibliography of semantic and theological studies;
- the word's distribution in the Masoretic Text and its Septuagint rendering;
- a brief gloss;
- senses grouped under lettered headings (A), (B), (C), each headed by a gloss phrase;
- occurrences in the published Dead Sea Scrolls.

Senses are stated by **glosses**, not definitions.

**How occurrences are assigned.** References are placed under the lettered senses. None of the sources I read says whether every occurrence is listed.

**Expressions and idioms.** Van den Heever's study of idioms in 1 and 2 Samuel finds that lexicons record most idioms, but "not done within a consistent theoretical framework". His examples follow ([van den Heever, *Idioms in Biblical Hebrew*, PhD dissertation, Stellenbosch, 2013](http://areopage.net/blog/wp-content/uploads/2022/05/VandenHeever_IdiomsBiblicalHebrew.pdf)):

- HALOT glosses עֵינָיו אֹרוּ (*ʿênāyw ʾōrû*, literally "his eyes became light") as "to be light: eyes". That gives the senses of the words but not the meaning of the idiom, which van den Heever states as "experience an increase in one's joy and vitality".
- HALOT and BDB label אזר חיל (*ʾzr ḥyl*, literally "gird strength") "metaphorical" or "figurative" without giving its meaning, "be strengthened".

**Languages and corpora.** HALOT is OT Hebrew and Aramaic. It cites cognates, the LXX equivalent, and Qumran.

**Strengths.** It uses current comparative Semitic evidence and records textual matters and bibliography.

**Weaknesses.**

- De Blois criticises Koehler-Baumgartner for many conjectural emendations and says it made little lexicographic advance on BDB ([de Blois, article cited above](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf)).
- Van der Merwe groups it with dictionaries that give "mere translation glosses" ([van der Merwe 2006](https://www.bsw.org/biblica/vol-87-2006/lexical-meaning-in-biblical-hebrew-and-cognitive-semantics-a-case-study/97/)).
- Hess notes that the English translation does not update the German work, published decades earlier ([Hess](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/)).

### 1.3 *The Dictionary of Classical Hebrew* (DCH), edited by David J. A. Clines

**What it is.** DCH is an eight-volume dictionary (Sheffield Academic Press, later Sheffield Phoenix Press). A revised edition and a *Shorter Dictionary of Classical Hebrew Revised* (2025) have followed. Its corpus is wider than Scripture: "the Hebrew Bible, Ben Sira, the Qumran manuscripts, and ancient Hebrew inscriptions" ([review of DCH vol. 1, *Andrews University Seminary Studies* 34.1 (1996)](https://www.andrews.edu/library/car/cardigital/Periodicals/AUSS/1996-1/1996-1-19.pdf); [Lavrushko 2025](https://jlcr.diu.edu/article/146587.pdf)).

**Unit of meaning.** The unit is the word, arranged alphabetically. Senses are numbered within the entry.

**Principle.** DCH is synchronic. Meaning is established from how a word is used in patterns within sentences. Cognate and etymological evidence is deliberately left out. The *Andrews University Seminary Studies* reviewer says the focus is "not so much on state-of-the-art translation equivalents as on providing comprehensive, contextually conditioned evidence".

**How senses are distinguished and recorded.** The reviews describe the entry as follows:

- part of speech, a simple translation, and a list of the attested forms;
- occurrence counts for each corpus ("the number of occurrences of a given word in the Hebrew Bible, Ben Sira, the Dead Sea Scrolls");
- the semantic analysis, with senses stated by **glosses**;
- the syntagmatic register, which "exhaustively registers for a verb the subjects, objects, and prepositions with which it is used". For nouns it lists the verbs that take the noun as subject or object and the adjectives that modify it. Section headings such as SUBJ (subject), NOM CL (noun clause) and APP (apposition) mark these lists;
- synonyms and antonyms, and for verbs "a list of words that may be morphologically derived from the verbal root".

The Shorter revised edition keeps this pattern. It has "basic and metaphorical senses, plus syntactic constructions", statistics, and a synonym list, uses glosses rather than full-sentence definitions, and adds explanatory notes ([Lavrushko](https://jlcr.diu.edu/article/146587.pdf)).

**How occurrences are assigned.** The syntagmatic lists attach references to each pattern, so the reader can see which occurrences take which subject, object or preposition. None of the sources I read says whether every occurrence is assigned to a numbered sense.

**Expressions and figures.** Metaphorical senses are listed as senses. Constructions are recorded in the syntagmatic register.

**Strengths.** It has the fullest record of collocation and construction of any Hebrew lexicon studied here, counts by corpus, and an explicit synchronic method.

**Weaknesses.**

- The syntactic detail makes information hard to find, and there is "no easily discernible, generally applicable principle" for ordering the words within a syntactic group ([*Andrews University Seminary Studies* review](https://www.andrews.edu/library/car/cardigital/Periodicals/AUSS/1996-1/1996-1-19.pdf)).
- De Blois says DCH describes senses by glosses rather than definitions, orders them by frequency, makes a subjective semantic analysis, and includes more information than needed ([de Blois](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf)).
- Van der Merwe faults "glosses supplemented with lists of syntagmatic distribution" as a narrow form of modern linguistics ([van der Merwe 2006](https://www.bsw.org/biblica/vol-87-2006/lexical-meaning-in-biblical-hebrew-and-cognitive-semantics-a-case-study/97/)).
- Lavrushko reports the view, which he attributes to Noonan (2020), that the corpus is too wide and "does not sufficiently account for language variation over time". He also reports the editors' own admission that "[t]he compiling of sets of synonyms is not an exact science" ([Lavrushko](https://jlcr.diu.edu/article/146587.pdf)).

### 1.4 *The Semantic Dictionary of Biblical Hebrew* (SDBH), United Bible Societies, edited by Reinier de Blois

**What it is.** The SDBH is a dictionary project of the United Bible Societies (UBS), launched in 2000. Its "aim is to build a new dictionary of biblical Hebrew that is based on semantic domains" ([AWOL index record for sdbh.org](https://isaw.nyu.edu/publications/awol-index/html/www.sdbh.org/www-sdbh-org.html)). It is now published online inside the UBS MARBLE platform (semanticdictionary.org redirects to marble.bible, which I could not read without JavaScript). The Macula Hebrew licence credits it as "edited by Reinier de Blois, with the assistance of Enio R. Mueller, ©2000-2021 United Bible Societies" ([Macula Hebrew LICENSE](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/LICENSE.md)).

**Theory.** De Blois's early programme article builds on Louw and Nida's semantic domains. It argues that the domains must come from the structure of Hebrew itself, not be imposed from Greek or English. Its central distinction is between **lexical meaning**, what a word contributes on its own, and **contextual meaning**, what it means in a given setting ([de Blois, "Towards a New Dictionary of Biblical Hebrew Based on Semantic Domains"](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf)).

A 2012 study describes the finished model as "based on cognitive semantics rather than componential analysis". It keeps two levels of meaning: a lexical meaning, given as a paraphrase with translation equivalents, and contextual meanings ([Alfredo, "Translating Biblical Words", *Scriptura* 109 (2012)](https://scriptura.journals.ac.za/pub/article/download/120/128)). I could not read de Blois's own statement of the cognitive framework, for the reason given in section 0.

**Unit of meaning.** The unit is the **lexical sense** of a lemma, classified in a **lexical semantic domain**. Below it is the **contextual gloss**, classified in one or more **contextual semantic domains**. The early article divides lexical domains into Objects, Events (attributes are treated as events) and Relationals. Contextual domains classify the setting of an occurrence. The article's own illustration: *soldier* and *carpenter* share one lexical domain (People) but belong to different contextual domains (Warfare, Crafts). Its Hebrew example is the word for "rope". Lexically it stays an artefact, but it takes different contextual domains when it is an instrument of measuring, of hunting, or a sign of submission ([de Blois](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf)).

**How senses are distinguished and recorded.** The sample entries in the early article have these fields:

- headword, part of speech, and stem (niphal, hiphil and so on);
- lexical senses lettered (a), (b), (c), each with a definition;
- a lexical-domain label per sense (for example "Events: Position, Object, Action");
- contextual glosses under each sense, each tagged with its contextual domains (for example "Search; Fear; Hardship");
- verse references under each contextual gloss.

The article's verb for "hide" has six lexical senses, each with several contextual glosses. An idiomatic use appears as a contextual gloss with its own explanation, "to hide oneself (of one's voice) > to become silent". The 2012 study shows the same pattern in a published entry. Senses are labelled by domain and type, with a paraphrase for each. Contextual domains follow, with Hebrew collocates and verse references, and the references are given in the form "EXO.15:13; 34:6" ([Alfredo 2012](https://scriptura.journals.ac.za/pub/article/download/120/128)).

**How occurrences are assigned.** Each passage is placed under the lexical sense and contextual gloss that fit its context ([de Blois](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf)). The dictionary is made by its editors, so its assignments are made by reading. How those references were later carried down to individual word tokens in Macula Hebrew is not documented in anything I could read (see 1.12).

**Expressions, idioms, figures.** The early article treats syntagmatic matter (idioms, prepositions, constructions) as syntax and criticises older dictionaries for mixing it with semantics. Idiomatic meanings appear as contextual glosses rather than as separate units. Van den Heever adopts the SDBH lexical and contextual domains as the best available basis for classifying Hebrew idioms. He defines an idiom as a "conventionalised multi-word symbolic unit with a verbal nucleus and a content message" whose meaning is "a semantic extension of the combined meanings" of its parts. He classifies 104 idioms of 1 and 2 Samuel by SDBH lexical domains, and in appendices by contextual domain, conceptual metaphor and body part ([van den Heever 2013](http://areopage.net/blog/wp-content/uploads/2022/05/VandenHeever_IdiomsBiblicalHebrew.pdf)). One of his examples is the phrase in Gen 31:20 meaning literally "steal the heart of someone", for which he gives the meaning "deceive someone".

**Languages and corpora.** The SDBH covers OT Hebrew and Aramaic. A sister work, the Semantic Dictionary of Biblical Greek, is "based on Louw & Nida's Greek-English Lexicon of the New Testament" ([Robie, "Many Views of the Same Text", Balisage 2022](https://www.balisage.net/Proceedings/vol27/print/Robie01/BalisageVol27-Robie01.html)).

**Strengths.**

- Senses are stated by definition, not gloss.
- What a word means and the setting it is used in are kept apart (lexical versus contextual domain).
- Every listed passage is assigned under a sense.
- It gives the best available frame for idioms.

**Weaknesses.**

- The 2012 study says the glosses still leave users uncertain about meaning, and that contextual semantics is not dealt with explicitly enough. It proposes frequency of attestation and "cognitive frames of reference" as supplements ([Alfredo 2012](https://scriptura.journals.ac.za/pub/article/download/120/128)).
- Van den Heever notes that some domain names are counter-intuitive.
- The domain codes are numeric and opaque without the dictionary's own tables, which I could not read.

### 1.5 Bauer-Danker, *A Greek-English Lexicon of the New Testament and Other Early Christian Literature*, third edition (BDAG, 2000)

**What it is.** BDAG is the third English edition of Walter Bauer's lexicon, revised and edited by Frederick W. Danker on the basis of Bauer's sixth German edition. Its corpus is the NT and other early Christian literature, with Greek parallels from outside it. The edition added "over 15,000 additional references to classical and early Christian and Jewish literature" ([Haines-Eitzen, review, *Electronic Antiquity* 6.1](https://scholar.lib.vt.edu/ejournals/ElAnt/V6N1/haines.html)).

**Unit of meaning.** The unit is the word, arranged alphabetically, with numbered and lettered senses. Senses are also separated by construction. For ἐπέχω (*epechō*), the senses are divided by whether the verb takes an accusative object, a dative or a clause, or no object ([Poythress, "Greek Lexicography and Translation: Comparing Bauer's and Louw-Nida's Lexicons", *JETS* 44 (2001)](https://frame-poythress.org/poythress_articles/2001Greek.htm)).

**The shift from glosses to extended definitions.** BDAG's main innovation is typographic and methodological. Each sense has an **extended definition** in bold roman type, followed by **formal equivalents (glosses)** in bold italic, then translations of passages in ordinary italic. Haines-Eitzen describes the extended definitions as "helpfully marked off in a boldface roman font, followed by formal equivalents, in boldface italic font". Poythress quotes Danker's foreword: "this revision [BDAG] builds on and expands Bauer's use of extended definition". Danker also says that where "a formal equivalent is sufficient", as with *marry* for γαμέω (*gameō*), the gloss stands alone ([Poythress, "Extended Definitions in the Third Edition of Bauer's Greek-English Lexicon", *JETS* 45 (2002)](https://frame-poythress.org/poythress_articles/2002Extended.htm)).

Poythress's illustration is σοφία (*sophia*): gloss "wisdom", extended definition "the capacity to understand and function accordingly". Haines-Eitzen's examples include βίβλος (*biblos*): "a specific composition or class of composition, book"; οἶνος (*oinos*): "a beverage made from fermented juice of the grape, wine"; and ἐλαία (*elaia*): "a tree that produces olives, olive tree". Haines-Eitzen says Danker drew heavily on Louw and Nida and acknowledges this in the foreword ([Haines-Eitzen](https://scholar.lib.vt.edu/ejournals/ElAnt/V6N1/haines.html)).

**How occurrences are assigned.** References are placed under each sense. BDAG aims at "completeness of citation" for all but the commonest words, so the reader can see unusual uses ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)).

**Expressions, figures.** Figurative extensions are marked as such and linked to the base sense (for example "fig. ext. of 1"), rather than set up as unrelated senses ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)). Constructions are recorded under the senses.

**Languages and corpora.** BDAG cites LXX, classical, papyrus, Jewish and early Christian parallels. It is not a Septuagint lexicon.

**Strengths.** It has full citation, construction information, literal and figurative senses kept together, and the wider Greek evidence. Poythress calls it "the main and indispensable lexicon to use for serious exegesis".

**Weaknesses and published criticism.**

- Poythress surveyed 76 consecutive entries (pages 934–943) and found the following ([Poythress 2002](https://frame-poythress.org/poythress_articles/2002Extended.htm)):
  - 39 entries had no extended definition at all;
  - 5 had wording moved from the previous edition into bold;
  - 4 had bold text that largely repeats the gloss;
  - 5 had wording resembling Louw-Nida;
  - 28 had new wording.
- Many definitions are broader and vaguer than the glosses they stand beside. Some confuse a state with an event. One example is σπεύδω (*speudō*) 1, defined "to be in a hurry" (a state) while glossed "hurry, hasten" (an event).
- He asks BDAG to decide whether definitions are to match the glosses' specificity or only mark a broad area. He calls the edition a "first attempt" with "rough edges".
- In the 2001 article he shows that some senses were "lifted from Louw-Nida", and that a sense attested in Liddell-Scott-Jones for ἐπέχω is missing.
- Haines-Eitzen finds some definitions "redundant and unnecessary". She asks, for ἐλαία, what the definition adds to the gloss. She also judges that some definitions carry the editor's positions on debated questions ([Haines-Eitzen](https://scholar.lib.vt.edu/ejournals/ElAnt/V6N1/haines.html)).

### 1.6 The theory behind definition: John A. L. Lee and Frederick Danker

**John A. L. Lee, *A History of New Testament Lexicography* (Studies in Biblical Greek 8; New York: Peter Lang, 2003).** I could not open the book. I report it through Bernard A. Taylor's review ([Taylor, review, *Andrews University Seminary Studies* 42.2 (2004)](https://www.andrews.edu/library/car/cardigital/Periodicals/AUSS/2004-2/2004-2-18.pdf)). Lee's findings, as Taylor reports them, are these:

- New Testament lexicons have long copied glosses from their predecessors without checking them against the evidence, even when the glosses are demonstrably wrong. Some go back through the Reformation translators to the Latin Vulgate. Lee traces one claim back through Danker and earlier lexicographers to a description of Modern, not ancient, Greek.
- Lexicons have mostly offered glosses because users want substitutes for Greek words. A gloss gives a translation but not "a feel for the language". Taylor quotes: "Definitions are a significant advance in facilitating this process."
- Lee sees Louw and Nida's lexicon as the clearest step forward, because it gives most words definitions.
- He sets out guidelines for future NT lexicons. Taylor says the book "lays out an agenda for the twenty-first century".

Lee's chapter "The Present State of Lexicography of Ancient Greek" appears in B. A. Taylor, J. A. L. Lee, P. R. Burton and R. E. Whitaker (eds), *Biblical Greek Language and Lexicography: Essays in Honor of Frederick W. Danker* (Grand Rapids: Eerdmans, 2004), 66–74. Its abstract says there "will be a need for tools which tell the reader of a Greek text the meaning of words not already known" ([Macquarie University record](https://researchers.mq.edu.au/en/publications/the-present-state-of-lexicography-of-ancient-greek/)). I could not read the chapter.

**Danker.** Danker's statement of principle is the foreword sentence quoted by Poythress above ("builds on and expands Bauer's use of extended definition"), with the rule that a gloss stands alone where a formal equivalent suffices ([Poythress 2002](https://frame-poythress.org/poythress_articles/2002Extended.htm)).

**The resulting doctrine.** A **gloss** is a translation label: a word in the target language that can stand in for the source word in some contexts. A **definition** states what the word means, in a sentence that names the class of thing, event or relation and its distinguishing features. Lee, Danker, Louw and Nida, the SDBH and Muraoka all treat the definition as the statement of the sense and the gloss as secondary. Poythress's criticism adds a condition: a definition must be at least as specific as the glosses it replaces, and must keep a state distinct from an event.

### 1.7 Louw and Nida, *Greek-English Lexicon of the New Testament Based on Semantic Domains* (LN; United Bible Societies)

**What it is.** LN is a lexicon of NT Greek organised not by word but by meaning. It was compiled for translators: footnote 4 of Poythress 2001 quotes it as "designed primarily for translators of the New Testament in various languages" ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)). Swanson summarises it as about 5,000 lexical forms divided into about 25,000 meanings ([Swanson, *Assessing New Testament Lexicography*, MTh thesis, University of South Africa, 1998](https://core.ac.uk/download/43175463.pdf)).

**Unit of meaning.** The unit is the **meaning**, not the word. Each meaning of each word is a separate numbered entry placed in a domain and subdomain. Entries are cited by number, for example 33.38. Vorster says "the focus is on the related meanings of different words", grouped into "ninety-three semantic areas or domains". He reports four main categories (events, objects, abstracts and discourse referentials) and an analysis by "shared or common components, distinctive or diagnostic components, and supplementary components" ([Vorster, "In what sense is the Louw/Nida dictionary authoritative?", *HTS* 47.1 (1991)](https://ajol.info/index.php/hts/article/view/148095/137600)).

A word with several meanings is scattered over several domains. Poythress's examples:

- ἐπέχω (*epechō*) at 27.59, 31.47, 24.33 and 85.59;
- πνεῦμα (*pneuma*): under Domain 26, Psychological Faculties, for one meaning, and under Domain 14, Physical Events and States, when it means "wind".

An index of Greek words leads from word to meanings ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)). Swanson's example is λόγος (*logos*), whose meanings LN places at speech (33.99), account (57.228) and reason (89.18) ([Swanson](https://core.ac.uk/download/43175463.pdf)).

**Theory: componential analysis.** Meanings are distinguished by their components. A domain is built from shared components, and the entries within it are separated by distinctive components. Swanson quotes LN's introduction: the key reason for the approach is "bringing together those meanings which are most closely related in semantic space". He gives Louw's definition of meaning as "a set of relations for which a verbal symbol is a sign". The governing theoretical work is E. A. Nida, J. P. Louw and R. B. Smith, "Semantic Domains and Componential Analysis of Meaning" (1977). I found it only as a bibliographic record and did not read it. On ordering within an entry, Poythress quotes the introduction: "For the most part, the most common or 'unmarked' meaning is listed first."

**How senses are recorded.** Each entry has an extended **definition** naming "all the main semantic features", then glosses, often an example passage, and notes on translation and culture. Vorster calls this "the description of meaning by way of definitions" and finds it "far more appropriate" than equivalents ([Vorster](https://ajol.info/index.php/hts/article/view/148095/137600)).

**How occurrences are assigned.** LN does not assign every occurrence. Poythress says it often gives only one example passage per meaning ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)). Vorster says the lexicon "is not authoritative on... the lexical meaning of each occurrence" of a word, and that the user must consult indices and nearby entries to decide ([Vorster](https://ajol.info/index.php/hts/article/view/148095/137600)). The word-by-word assignment of LN numbers to the whole NT was therefore done outside the printed lexicon (see 1.12).

**Expressions, idioms, figures, titles.** LN gives idioms their own entries and meanings. Vorster writes that the fact that "idioms are listed and treated makes L&N unique", and Swanson agrees. Vorster praises LN's separation of meaning from reference: "There is a tremendous difference between what a word means and what it refers to." He also notes entries where the two are blurred. Proper names have their own domain (93). Swanson's criticisms of the domains are below.

**Languages and corpora.** LN covers the NT only. It gives no LXX or classical evidence and no Hebrew equivalents.

**Strengths.**

- Definitions rather than glosses.
- Meanings rather than words as the unit.
- Related meanings shown together, which exposes distinctions between near-synonyms.
- Idioms treated as units.
- Meaning separated from reference.
- Written for translators into many languages.

**Weaknesses and published criticism.**

- Vorster argues that the domains were "created rather than discovered". No native speaker can be consulted to confirm them. Componential analysis may lack the competence to separate close synonyms ("we just do not have the competence to distinguish the subtle differences"). Definitions are sometimes missing or inconsistent, and some carry theological views. He cites, as his own example, a title defined as a "title with Messianic implications" ([Vorster](https://ajol.info/index.php/hts/article/view/148095/137600)).
- Poythress shows that the index, which most users start from, strips out all context. LN records almost no grammatical construction. It does not explain how context selects one meaning. It sometimes multiplies senses from what are metaphorical uses. He gives ἁρπάζω (*harpazō*), where "attack" and "gain control over" are listed as meanings, and calls the division a "false dichotomy". Its NT-only base "limited exegetical possibilities". He concludes that LN "was not really designed for use in careful exegesis" ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)).
- Swanson notes domains that are theological rather than semantic. His examples are "Pray" (33.178–179) and "Save in a Religious Sense" (21.25–32), which by consistent semantic criteria would fall under asking and causing to be safe ([Swanson](https://core.ac.uk/download/43175463.pdf)).
- A semantic-domain survey site notes the complaint that classing words into objects, events and relationals by part of speech separates closely related words ([semdom.org bibliography note](https://semdom.org/print/16980)).

### 1.8 Liddell-Scott-Jones, *A Greek-English Lexicon* (LSJ, 9th ed. 1940; Supplement 1968; Revised Supplement 1996)

**What it is.** LSJ is the standard lexicon of ancient Greek. It was first published in 1843 on the basis of Passow's German lexicon. The ninth edition is the last full revision. The 1996 Revised Supplement corrects it but has never been merged into the main text ([Wikipedia, *A Greek–English Lexicon*](https://en.wikipedia.org/wiki/A_Greek%E2%80%93English_Lexicon)). Perseus has encoded it in Text Encoding Initiative (TEI) XML ([Perseus LSJ XML, part 2](https://raw.githubusercontent.com/PerseusDL/lexica/master/CTS_XML_TEI/perseus/pdllex/grc/lsj/grc.lsj.perseus-eng2.xml)). STEPBible links its full LSJ to every Greek word of the NT and the LXX (see 1.13).

**Unit of meaning.** The unit is the word (`entryFree`), with hierarchical senses (`sense` elements carrying `n` labels such as A, I, 2, b and a `level` attribute).

**How senses are recorded.** Senses are stated by **translations** (`<tr>`), which are glosses, sometimes with a short qualifying phrase. Each is followed by citations of sample passages (`<bibl>` with author, work and place), sometimes with a quotation (`<cit><quote>`). The entry βύβλος / βίβλος (*byblos/biblos*, the word whose NT sense BDAG defines as "book") shows the pattern:

- sense A: "the Egyptian papyrus, Cyperus Papyrus", citing Herodotus, Aeschylus and Strabo, then "in pl., stalks of papyrus";
- sense 2: "rind" enclosing the pith, then "generally, bark";
- sense b: "in pl., slices of the pith used as writing-material";
- sense 3: follows, and so on.

The order traces a development from the plant to the writing material, the book and the writing.

**How occurrences are assigned.** Only sample passages are cited. LSJ makes no attempt at exhaustive assignment. NT and LXX citations are sparse.

**Expressions and figures.** Phrases are quoted inside senses, and "metaph." and similar labels mark figurative use.

**Languages and corpora.** LSJ covers the whole of ancient Greek literature, with uneven coverage of the Bible and Christian Greek.

**Strengths.** It has the widest evidence for the range of a Greek word outside Scripture, and it is open and machine-readable.

**Weaknesses.** Its definitions are antiquated and sometimes euphemistic. The Cambridge editors judged it "too antiquated in concept, design and content" to revise ([Wikipedia](https://en.wikipedia.org/wiki/A_Greek%E2%80%93English_Lexicon)). Its senses are glosses. Its Biblical coverage is thin. Poythress nonetheless recommends it as a check on BDAG, because it records senses BDAG omits ([Poythress 2001](https://frame-poythress.org/poythress_articles/2001Greek.htm)).

### 1.9 *The Cambridge Greek Lexicon* (CGL, 2021), edited by James Diggle and others

**What it is.** CGL is a new dictionary of ancient Greek, begun as a revision of the Intermediate ("Middle") Liddell and turned into an independent work. Its corpus runs from Homer to the early second century AD and includes, of the NT, only the Gospels and Acts ([Huitink and Nijk, review, *Bryn Mawr Classical Review* 2022](https://bmcr.brynmawr.edu/?p=64632); [CGL project introduction](https://www.classics.cam.ac.uk/research/projects/glp/introduction)). The LXX is excluded.

**Method.** The project states: "Each entry has been written after a reading of the passages in which the headword occurs", "without reliance on information in existing dictionaries". It adds: "There is a strong focus on identification of sense distinctions and a detailed description of them", in contrast to "general catch-all single word translations". It also says that "a wide range of contextual information has been included", such as the subjects and objects of a verb ([CGL introduction](https://www.classics.cam.ac.uk/research/projects/glp/introduction)).

**Unit and structure.** The unit is the word, with senses arranged by meaning, "to show how senses develop and relate to one another". The reviewers describe the entry as follows ([Huitink and Nijk](https://bmcr.brynmawr.edu/?p=64632)):

- "Head-words and translations are printed in bold."
- Fuller descriptions of meaning stand before the translations in roman type.
- "Each new meaning usually gets its own heading, so that entries are essentially lists of meanings."
- "Information concerning usage is generally put between brackets."
- Complex entries open with a summary that groups the senses.
- "Greek quotations have been largely sacrificed and citations have been limited to author names or genres."

**How occurrences are assigned.** Senses are attested only by author name or genre, not by passage. The CGL does not assign occurrences.

**Expressions.** Idioms are not given entries of their own. The reviewers give the example οὐκ ἔχω τί λέγω (*ouk echō ti legō*, "I do not know what to say"), which is found only under ἔχω (*echō*) sense 26, and judge this ineffective.

**Strengths.** Senses are derived by fresh reading, not inherited. It has definitions and modern translations, summaries of sense structure, and what the reviewers call good sensitivity to the difference between meaning and metaphor.

**Weaknesses.** The reviewers' criticisms:

- the sense list is flat, so relations between senses are often unclear;
- case, voice and complementation get too little attention;
- particles are described in vague terms;
- dropping citations makes rare constructions look regular;
- the canon is narrow;
- the preface says little about the editors' theory of semantic structure.

### 1.10 Muraoka, *A Greek-English Lexicon of the Septuagint* (Peeters)

**What it is.** Takamitsu Muraoka's lexicon of the whole LXX. It follows Göttingen where available and Rahlfs elsewhere, and gives both textual traditions for Esther, Tobit and Daniel ([Shaw, review, *Bryn Mawr Classical Review*](https://bmcr.brynmawr.edu/?p=27369)).

**Principle.** "We had best read the Septuagint as a Greek document", as a reader who knows no Hebrew would. Shaw contrasts this with the view of the LXX as a vehicle for the Hebrew original.

**Unit and structure.**

- The unit is the word, with senses stated by **definitions** ("wordy" definitions rather than one-word equivalents, which Shaw compares to the *Oxford Latin Dictionary*).
- Verb entries open with morphological information.
- The earlier edition gave Hebrew equivalents in a final section of each entry. Shaw reports that the new edition removes them, with a separate volume planned.

Shaw quotes sample definitions:

- τόπος (*topos*) at 1 Macc 10:40: "provincial area under direct royal administration";
- καίω (*kaiō*) at Dan 3:19: "to raise the temperature of";
- ἐνθυμέομαι (*enthymeomai*): "to take a liking to".

**How occurrences are assigned.** Muraoka claims to list all LXX instances under their senses. Shaw finds at least one omission.

**Strengths.** It covers nearly every meaning found in the LXX, uses definitions, and is the fullest sense-by-sense treatment of LXX Greek.

**Weaknesses.** Shaw finds that some entries lack an overall definition of the core sense, and gives ἀπορέω (*aporeō*) and καλός (*kalos*) as examples. He also finds that related words are treated inconsistently, that classical citation is almost absent, that cross-reference to compounds is poor, and that text choices are not always documented.

### 1.11 Lust, Eynikel and Hauspie, *A Greek-English Lexicon of the Septuagint* (LEH; Deutsche Bibelgesellschaft, Part 1 1992, Part 2 1996)

**What it is.** LEH was the first English lexicon dedicated to the LXX. It is built on the CATSS (Computer Assisted Tools for Septuagint Studies) database of the Rahlfs text ([Taylor, review, *TC: A Journal of Biblical Textual Criticism* 3 (1998)](https://jbtc.org/v03/Lust-etal1998rev.html)).

**Principle.** The editors emphasise translation technique ("Translation Greek") rather than Greek as an independent language. This is the opposite emphasis to Muraoka's.

**Structure.** Taylor lists the fields:

- alphabetical headword with a one-letter grammatical tag;
- frequency counts in six columns (Pentateuch; Early Prophets with Chronicles; Later Prophets; Hagiographa; books outside the Hebrew canon; total);
- **glosses**, for example ἀρήν (*arēn*) "lamb";
- labels for neologisms ("neol.", "neol.?"), Atticisms, Semitic loanwords, probable corruptions ("corr.?"), and divergence from the Masoretic Text (asterisk, with a note giving the Hebrew);
- compounds listed under the simple verb;
- up to five references in order of appearance;
- a closing bibliography for the word.

**How occurrences are assigned.** LEH does not assign occurrences exhaustively. It gives a few references per sense, often all from one part of the corpus.

**Strengths.** It has corpus-section counts, labels that mark translation phenomena (Semitisms, divergences from the Hebrew), and a bibliography per word. Shaw prefers LEH to Muraoka for some core definitions ([Shaw](https://bmcr.brynmawr.edu/?p=27369)).

**Weaknesses.** It uses glosses rather than descriptions. Its counts are unreliable for frequent words because of errors inherited from CATSS. Its references are concentrated in one part of the corpus. It excludes proper names ([Taylor](https://jbtc.org/v03/Lust-etal1998rev.html)).

### 1.12 Clear Bible, Macula Hebrew and Macula Greek (datasets)

**What they are.** These are open linguistic datasets of the Hebrew Bible and the Greek NT. They contain syntax trees, morphology, glosses and semantic annotation on every word, released under the Creative Commons Attribution 4.0 licence (CC BY 4.0) ([Macula Hebrew](https://github.com/Clear-Bible/macula-hebrew); [Macula Greek](https://github.com/Clear-Bible/macula-greek)).

- **Hebrew.** The text is the Westminster Leningrad Codex, with Open Scriptures morphology and Clear and Groves Center syntax. It carries "Word sense data from the United Bible Societies MARBLE project, based on the Semantic Dictionary of Biblical Hebrew", English and Mandarin glosses by Andi Wu (Cherith), "Greek equivalents drawn from the Septuagint", semantic roles and participant referents ([Macula Hebrew README](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/README.md); [LICENSE](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/LICENSE.md)).
- **Greek.** The texts are Nestle 1904 and the SBL Greek New Testament (SBLGNT), with "Word sense data from the United Bible Societies MARBLE project, based on Louw & Nida's semantic domains", English glosses from the Berean Study Bible, semantic roles and participant referents ([Macula Greek README](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/README.md)).

**Unit of meaning.** The unit is the **word token** (and, in Hebrew, the morph: prefixes and suffixes are separate `w` elements with their own identifiers). Each token carries a lemma, a Strong's number and sense codes.

**Field-by-field structure, Hebrew.** The first noun of the first file, Gen 1:1 (רֵאשִׁית, *rēʾšît*, glossed "beginning"), carries these attributes ([Macula Hebrew, Gen 1 lowfat XML](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/WLC/lowfat/01-Gen-001-lowfat.xml)):

- `xml:id="o010010010012"` and `ref="GEN 1:1!1"`: the token identifier and position;
- `lemma`, `stronglemma`, `strongnumberx="7225"`: lemma and extended Strong's number;
- `morph`, `pos`, `gender`, `number`, `state`: grammar;
- `gloss="beginning"`, `english`, `mandarin`: contextual glosses;
- `sdbh="006653001001000"`: the SDBH entry and sense code;
- `lexdomain="002003003004"`: the SDBH lexical domain code;
- `coredomain="168"`: a further SDBH domain code. The licence calls these "Semantic domains and word senses drawn from the Semantic Dictionary of Biblical Hebrew (see `@sdbh`, `@lexdomain`, `@coredomain`, `@contextualdomain`)". No `contextualdomain` attribute appears in the Genesis 1 file;
- `sensenumber="1"`: Clear's own sense number, described in the licence as "Word Senses … that are distinct from the Semantic Dictionary of Biblical Hebrew word senses";
- `greek="ἀρξῇ"`, `greekstrong="746"`: the Septuagint equivalent of this token;
- on verbs, `frame="A0:… A1:…"`: the semantic-role frame, linking agent and patient to token identifiers.

Reading Genesis 1 in this file shows several things about how senses are assigned.

- The same lemma can carry different SDBH sense codes in the same chapter. יוֹם (*yôm*, "day") appears with both `002854001001000` and `002854001002000`. עָשָׂה (*ʿāśâ*, "make, do") appears with `005698001001000` (Clear sense 2) and `005698001018000` (Clear sense 17).
- Some tokens carry two SDBH codes separated by a space. The assignment is left open between two senses.
- Pronominal suffix morphs, whose lemma is the pronoun, carry the SDBH code of the host word. For example, the suffix on צֶלֶם (*ṣelem*, "image") carries `006209001002000`, the code of צֶלֶם itself. So the sense code does not always belong to the morph it sits on.

**Field-by-field structure, Greek.** The SBLGNT TSV file has these columns: `xml:id, ref, role, class, type, english, mandarin, gloss, text, after, lemma, normalized, strong, morph, person, number, gender, case, tense, voice, mood, degree, domain, ln, frame, subjref, referent` ([Macula Greek SBLGNT TSV](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/SBLGNT/tsv/macula-greek-SBLGNT.tsv)).

- `ln` holds one or more Louw-Nida entry numbers.
- `domain` holds one or more Louw-Nida subdomain codes. A third-party guide describes these as six-digit codes that map to Louw-Nida subdomains ("089007" corresponds to "89G"), "less granular" than `ln` ([N1904 Text-Fabric documentation, feature `domain`](https://centerblc.github.io/N1904/features/domain.html); [feature `ln`](https://centerblc.github.io/N1904/features/ln.html)).

The first rows of Matthew show the pattern. At MAT 1:1, βίβλος (*biblos*) has `ln` 33.38. γένεσις (*genesis*) has `ln` "10.24 33.19", two Louw-Nida meanings on one token. Further rows give θησαυρός (*thēsauros*) "6.140 65.10" and κλαυθμός (*klauthmos*) "25.138 33.116". In crasis forms such as κἀγώ (*kagō*, "and I") the two codes belong to the two fused words, not to two alternative senses. The documentation counts 126,756 word nodes with an `ln` value and 11,023 without.

**Clear's own senses.** The Macula Greek word-sense notes state how Clear's own senses were made: "The sense data was generated by using the translation words of each Hebrew and Greek word -- a clustering process where instances with similar translations are grouped together." They add that the Greek data is sparser than the Hebrew ([Macula Greek, sources/Clear/wordsense/README.md](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/Clear/wordsense/README.md)).

**Whether assignments were made by reading or by automatic means.**

- **Clear's `sensenumber` / SenseNumber: automatic.** It was generated by clustering tokens by their translations, as quoted above.
- **SDBH codes (`sdbh`, `lexdomain`, `coredomain`): the senses come from reading; the token-level transfer is undocumented.** The SDBH's own sense assignments were made by its editors, who list passages under senses and contextual glosses. None of the Macula pages I read documents how those references were attached to individual tokens: by hand, or by matching verse references to lemmas. The presence of two codes on single tokens, and of host-word codes on suffix morphs, suggests a mechanical attachment stage that did not always resolve to one sense. That is my inference, not a documented fact.
- **Louw-Nida codes (`ln`, `domain`): source credited, method not stated.** Louw-Nida itself does not assign every NT occurrence (1.7). The per-token codes must therefore have been made in a separate annotation by the UBS MARBLE project. Neither the Macula pages nor the Text-Fabric documentation states whether it was done by reading or by machine. The multiple codes on single tokens show that the annotation often records alternatives rather than a single decision.

**Expressions, idioms, figures, titles, images.** Macula marks syntax (word groups, clause rules), semantic roles and participant referents (`referent`, `subjref`), which identify the person or thing a pronoun or noun points to. It has no unit for a multi-word expression with its own sense. Sense codes sit on single tokens only.

**Languages and corpora.** Each Hebrew token carries its Septuagint Greek equivalent (`greek`, `greekstrong`). This is a per-token cross-language link. Macula Greek covers the NT only.

**Strengths.**

- Every token carries sense and domain codes.
- Grammar, syntax, roles and referents sit in one structure.
- Hebrew tokens are linked to the LXX.
- The data is open and stable, and the identifiers are permanent.

**Weaknesses.**

- The provenance of the sense assignments is mixed and mostly undocumented.
- Many tokens carry two or more codes.
- The codes are opaque without the MARBLE tables.
- Sense codes sit on morphs that do not own them.
- Multi-word units get no sense of their own.

### 1.13 STEPBible data (Tyndale House, Cambridge): extended, disambiguated and unified Strong's numbers

**What it is.** STEPBible publishes open datasets, under CC BY 4.0, "created initially by Tyndale House Cambridge" ([STEPBible-Data README](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/README.md); [repository](https://github.com/STEPBible/STEPBible-Data)). The ones that bear on sense are these:

- **TAHOT** (Translators Amalgamated Hebrew OT): the Leningrad Codex with every word, prefix and suffix tagged.
- **TAGNT** (Translators Amalgamated Greek NT): "All words and meaning variants are tagged lexically (disambiguated Strong linked to LSJ)".
- **TBESH** (Translators Brief lexicon of Extended Strongs for Hebrew): an abridged BDB.
- **TBESG** (Translators Brief lexicon of Extended Strongs for Greek): Abbott-Smith definitions.
- **TFLSJ** (Translators Formatted full LSJ): the full LSJ entry for every Bible word.
- **TIPNR** (Translators Individualised Proper Names with all References): every proper noun, separated into individual persons, places and things.

**Three numbering systems.** The TBESG and TBESH files define them ([TBESG](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Lexicons/TBESG%20-%20Translators%20Brief%20lexicon%20of%20Extended%20Strongs%20for%20Greek%20-%20STEPBible.org%20CC%20BY.txt); [TBESH](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Lexicons/TBESH%20-%20Translators%20Brief%20lexicon%20of%20Extended%20Strongs%20for%20Hebrew%20-%20STEPBible.org%20CC%20BY.txt)):

- **eStrong (extended Strong's)** "conforms with the subdivisions of words in BDB … This was done by OS (OpenScriptures.org)". It adds about 800 Hebrew words that Strong did not distinguish, and numbers above 9000 for prefixes, suffixes and punctuation. For Greek it adds NT variants and LXX words (G6000–G9999 and further ranges).
- **dStrong (disambiguated Strong's)** "has separate numbers when a name is used for different people or places, and when a word has significantly different sub-meanings". The Hebrew file says these numbers distinguish "distinct sub-meaning of words, and distinct individuals with the same name". The Greek file illustrates with one name, G2264 (Herod), split into G2264G, G2264H and G2264I for three individuals, each with its own list of references.
- **uStrong (unified Strong's)** links together dStrongs that "can be regarded as a single word", such as Hebrew and Aramaic forms, spelling variants, and the alternative names of one individual.

**Lexicon fields.** The TBESH columns are: `eStrong#, dStrong, uStrong, Hebrew, Transliteration, Morph, Gloss, Meaning`. Its first record, H0001 אָב (*ʾāv*, "father"), has dStrong H0001G with a numbered sense outline: "1) father of an individual … 2) … 3) head or founder of a household … 4) ancestor … 4a) … 5) originator or patron of a class, profession, or art … 6) … (fig.) …". Two further dStrongs on the same eStrong, H0001H and H0001I, are not senses but **parts of personal names**.

The `Morph` field also classifies names: L = location, P = person, LG/PG = gentilic, and T = "Title (i.e. any other capitalised nouns such as titles, months, gods, planets etc)". This is the only place among the works studied where *titles* are a marked category.

The `Meaning` text is not Tyndale's. It is "based on the Abridged BDB by Online Bible … for guidance only", and the file adds: "Alignment with dStrongs is not yet completed." In the Greek file, `Meaning` is Abbott-Smith's *Manual Greek Lexicon of the New Testament* (1922), "with corrections and adapted by Tyndale Scholars". It is filled from the Middle Liddell where Abbott-Smith has no entry. The `Gloss` field is "by Tyndale scholars".

**How occurrences are assigned.** In TAHOT, each token carries its dStrong, and an "Expanded Strong tags" column gives "its sub-meaning after ' » ' where appropriate". The Gen 1:1 records show the form ([TAHOT Gen–Deu](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Translators%20Amalgamated%20OT%2BNT/TAHOT%20Gen-Deu%20-%20Translators%20Amalgamated%20Hebrew%20OT%20-%20STEPBible.org%20CC%20BY.txt)):

- `{H7225G=רֵאשִׁית=: beginning»first:1_beginning}`;
- `{H0776G=אֶ֫רֶץ=: country;_planet»land:2_country;_planet}`.

The sub-meaning is named in words and numbered against the lexicon's outline. The TAHOT header also defines a column for simple Strong's numbers with "Instance markers" ("_A" and so on), "to allow these to be upgraded to disambiguated tags". It refers to a methodology document at TinyURL.com/UpgradingTags, which I could not open.

**Whether assignments were made by reading or by automatic means.** Instone-Brewer's 2019 article is the fullest statement I found ([Instone-Brewer, "Tyndale STEPBible Data development for machine analysis and computational linguistics", *HIPHIL Novum* 5.2 (2019)](https://tidsskrift.dk/hiphilnovum/article/view/142739); [full text](https://tidsskrift.dk/hiphilnovum/article/download/142739/186441/311522)). As reported by my fetch tool:

- each occurrence of an ambiguous word is tagged with a sub-meaning according to its context;
- a human can make these decisions, but writing rules for them is very hard;
- about 22% of OT words and 3.3% of NT words received sub-meaning tags;
- the overall approach is automatic initial decisions with humans as final correctors, though the article does not break this down item by item.

The extended Strong's mapping to BDB was made by Open Scriptures. The article describes it as careful, with "only a few adjustments" by Tyndale. The README states openly that two kinds of content were written by a language model: the TIPNR individual descriptions ("created by Claude 3 AI"), and the planned TBCWG concept groups and synonym distinctions ("described by Claude 3 AI"). Neither set is sense assignment, but a reader of the data should know this.

**Expressions and figures.** A "+" in the dStrongs column indicates "the same tag also covers the next Hebrew word". This is a minimal device for a multi-word unit. The "Conjoin word" column is "Not yet implemented".

**Languages and corpora.** uStrong links Hebrew and Aramaic. eStrong extends Greek to the LXX. TAGOT (the Greek OT), which is planned, will tag the LXX to LSJ. Names get a Greek equivalent number (G10000 onwards for OT names).

**Strengths.**

- Per-token sense tags for the commonest ambiguities.
- A rigorous treatment of proper names (one number per individual).
- Backward compatibility with Strong's.
- Full links to BDB and LSJ.
- Plain tab-separated files.
- The method (machine first, human correction) is stated.

**Weaknesses.**

- Sub-meanings are tagged for only a minority of words.
- The `Meaning` outlines are inherited from older abridged lexicons and are not yet aligned with dStrong.
- The sense inventory follows BDB's outline, which is gloss-based.
- How far human correction reached is not documented per item.

### 1.14 Thayer, Strong's and Bible Hub

**Strong's.** James Strong's *Exhaustive Concordance* (1890) is "an index of every word in the King James Version". Each original-language word received a number: 8,674 Hebrew and 5,624 Greek, with gaps at Greek 2717 and 3203–3302. Only lemmas are numbered, not forms. Strong called his Hebrew and Greek dictionaries "brief and simple", not substitutes for "a more copious and elaborate Lexicon" ([Wikipedia, Strong's Concordance](https://en.wikipedia.org/wiki/Strong%27s_Concordance)).

Strong's number is therefore a **lemma identifier keyed to an English translation**. It is not a sense. Hegg's criticism is that the Strong's "Dictionary" is "not actually a dictionary at all, and clearly not a Lexicon": its entries are the English words the KJV translators chose. He also argues that matching the same number in two verses does not show the same meaning, warning against presuming "that the meaning for that word is therefore the same in both verses" ([Hegg, "Pitfalls in Using Strong's Numbers", TorahResource](https://torahresource.com/article/pitfalls-in-using-strongs-numbers/)). STEPBible's eStrong and dStrong (1.13) and Macula's `strongnumberx` (1.12) exist to repair the first of these defects while keeping compatibility.

**Bible Hub.** The page the brief cites, Strong's Greek 3056, is built as a stack of independent sources on one Strong's number ([Bible Hub, Strong's Greek 3056](https://biblehub.com/greek/3056.htm)):

1. A **Lexical Summary**: original word, part of speech, transliteration, pronunciation, phonetic spelling, King James Version (KJV) and New American Standard Bible (NASB) glosses, word origin, and a flat numbered list of four senses. No occurrences are assigned to these senses.
2. **Strong's Exhaustive Concordance**: a short gloss, a definition, and a list of KJV renderings.
3. **HELPS Word-studies**: unnumbered prose.
4. **NAS Exhaustive Concordance**: the word origin, a definition, and NASB renderings with counts.
5. **Thayer's Greek Lexicon**: a deep outline (Roman numerals, Arabic numerals, Latin letters, Greek letters), for example "I. As respects speech: 1. a word, yet not in the grammatical sense … 2. what someone has said; a saying; a. universally:", with verse references under each subsense. This is the only part of the page in which occurrences are assigned to senses.
6. **Topical Lexicon**: thematic headings with references.
7. **Forms and Transliterations.**
8. **Englishman's Concordance**: every occurrence, each with the verse, the Greek line and the NASB, KJV and interlinear renderings, in a flat list with no sense assignment.

So Bible Hub does show "the senses of a word and its occurrences". But it shows them in separate sections. The senses (Lexical Summary, Thayer) and the full occurrence list (Englishman's) are not joined except inside Thayer's outline, and Thayer is a nineteenth-century work with gloss-based senses.

**Strengths.** Everything is in one place, the occurrence list is exhaustive, and the page carries KJV and NASB rendering statistics.

**Weaknesses.** The page is keyed to Strong's numbers (lemma, not sense), its sense lists come from several sources that do not agree, it has no per-occurrence sense assignment for the full list, and its lexical sources are old.

---

## Part 2. Comparison

### 2.1 Table of shared attributes

| Work | Corpus | Top unit | Sense stated by | Sense hierarchy | Occurrences assigned to senses | Construction and collocation data | Multi-word expressions | Figurative use | Cross-language link | Assignment made by |
|---|---|---|---|---|---|---|---|---|---|---|
| BDB | OT Hebrew, Aramaic | Root, then word, stem, sense | Gloss | Stem, then numbered sense | Most, by reference | Some (subjects and settings noted in senses) | Quoted in sense; some get own sense | "fig." label within sense | Semitic cognates | Editors' reading |
| HALOT | OT Hebrew, Aramaic, Qumran | Word | Gloss | Lettered/numbered | By reference; completeness not established | Some | Glossed by component words (van den Heever) | "metaph." label without meaning | Cognates, LXX equivalent | Editors' reading |
| DCH | Bible, Ben Sira, Qumran, inscriptions | Word | Gloss | Numbered | By reference, with exhaustive syntagmatic lists | Fullest (subject, object, preposition, apposition) | Within syntagmatic lists | Metaphorical senses listed | None (no cognates) | Editors' reading |
| SDBH | OT Hebrew, Aramaic | Lexical sense, then contextual gloss | Definition; glosses secondary | Lexical sense, then contextual gloss | Listed passages under sense and context | Treated as syntax, kept apart | As contextual gloss; best frame for idioms (van den Heever) | Contextual gloss with "> " extension | Sister Greek dictionary | Editors' reading |
| BDAG | NT, early Christian, wider Greek | Word | Extended definition plus gloss (since 2000) | Numbered, lettered | Near-complete for all but common words | Yes (case, object type) | Phrases within senses | "fig. ext. of 1" linked to base | Greek parallels, LXX cited | Editor's reading |
| Louw-Nida | NT | Meaning in a domain | Definition plus gloss | Domain, subdomain, entry | One or few examples only | Almost none (Poythress) | Idioms are own entries | Sometimes made separate senses (Poythress) | None | Editors' reading (examples only) |
| LSJ | All ancient Greek | Word | Translation (gloss) | Deep (A, I, 1, a) | Sample passages only | Some | Quoted in senses | "metaph." label | None | Editors' reading |
| CGL | Homer to 2nd c. AD, Gospels and Acts | Word | Description plus bold translation | Flat list with summary | None (authors and genres only) | Some (subjects and objects) | Buried in senses (reviewers) | Distinguished from meaning (reviewers) | None | Fresh reading of every passage |
| Muraoka | LXX | Word | Definition | Numbered | Claims all LXX instances | Morphology, some syntax | Within senses | Within senses | Hebrew equivalents (earlier edition; removed later) | Editor's reading |
| LEH | LXX | Word | Gloss | Numbered | Up to five references | Little | Compounds under simple verb | Labels | Divergence from Masoretic Text marked | Editors' reading |
| Macula Hebrew | OT (WLC) | Word token and morph | SDBH code; gloss; Clear sense number | Code-encoded | Every token | Syntax trees, roles, referents | No unit | No marker | LXX word per token | SDBH: reading at source, transfer undocumented; Clear sense: automatic clustering |
| Macula Greek | NT (N1904, SBLGNT) | Word token | Louw-Nida number(s) | Domain and entry | Every token, often several codes | Syntax trees, roles, referents | No unit | No marker | None | Not documented; Clear sense: automatic clustering |
| STEPBible | OT, NT; LXX planned | Token and morph with eStrong/dStrong | Gloss plus inherited outline (abridged BDB, Abbott-Smith) | Outline numbers; sub-meaning label after » | About 22% of OT and 3.3% of NT words carry a sub-meaning | Morphology only | "+" joins a tag to the next word | Inherited labels | uStrong links Hebrew and Aramaic; names across languages | Machine first, human correction (Instone-Brewer) |
| Strong's / Bible Hub | KJV-based OT and NT | Lemma number | KJV renderings; Thayer gloss outline | Thayer deep outline | Only inside Thayer; full list unassigned | None | None | Thayer labels | None | Thayer's reading; concordance mechanical |

### 2.2 What the comparison shows

1. **Every serious work distinguishes the lemma from the sense.** The works that treat the sense as the primary unit (Louw-Nida, SDBH) are also the ones that state senses by definition.
2. **The movement of the field is from gloss to definition.** BDB, HALOT, DCH, LSJ and LEH state senses by glosses. BDAG (2000), Louw-Nida, SDBH, Muraoka and CGL state them by definition or description. Lee's history documents the cost of the gloss method: glosses copied from lexicon to lexicon without fresh evidence. Poythress's survey of BDAG documents the cost of definitions written carelessly: vague, redundant, or confusing state and event.
3. **No printed lexicon assigns every occurrence to one sense, and says so, for the whole of Scripture.** BDB, BDAG and Muraoka come closest within their corpora. Louw-Nida, LSJ, LEH and CGL give samples or none.
4. **The digital datasets assign a code to every token, but they do not record who decided it, how, or with what certainty.** Macula leaves many tokens with two or more codes. STEPBible tags only the commonest ambiguities, by machine first with human correction. Clear's own sense numbers are clusters of translations, not readings.
5. **Expressions are the weakest point everywhere.** Only Louw-Nida gives idioms entries of their own, and only van den Heever's study, which uses the SDBH frame, defines and classifies them systematically. CGL is criticised for burying them. HALOT and BDB label them figurative without stating their meaning. The datasets have no unit for them at all, apart from STEPBible's "+".
6. **Meaning and reference are distinguished in theory, rarely in data.** Louw-Nida draws the distinction (Vorster). Macula records referents separately from senses. STEPBible separates individuals who share a name. None of them records a title or image as such, except STEPBible's "T = Title" morph class for capitalised nouns.
7. **Context type is distinct from sense.** SDBH alone records the *setting* of a use (contextual domain) separately from the *sense* of the word.
8. **Cross-language links are thin and are made at different grains.** HALOT links lemma to LXX lemma. Macula Hebrew links token to LXX token. STEPBible links Hebrew to Aramaic and names across languages. No work studied links a Hebrew sense to the Greek sense that renders it.

---

## Part 3. Consequences for the matrix: what the lexicon and the reading must record

Each requirement is traced to the evidence above. **[Firm]** means the requirement follows directly from what the sources show or state. **[Inference]** means it is my judgement from the evidence and should be weighed as such.

**R1. The sense, not the lemma, is the unit to which an occurrence is assigned. Each sense belongs to one lemma.** [Firm]
Every work studied separates lemma and sense. Strong's numbers and eStrongs are lemma identifiers, and treating them as meanings is the error Hegg describes (1.14). Louw-Nida and SDBH make the meaning the unit (1.4, 1.7). The defect the brief names in the earlier passes, all occurrences of a word lumped together, is exactly the Strong's and Bible Hub Englishman's-concordance pattern.

**R2. Each sense is stated by a definition: one sentence naming the class of thing, event, state or relation and what distinguishes it. Glosses are recorded separately as translation aids.** [Firm]
This is the position of Lee, Danker, Louw-Nida, SDBH, Muraoka and CGL (1.4–1.10). It is what the critics of BDB, HALOT and DCH ask for (van der Merwe; de Blois; Lavrushko citing current best practice).

**R3. A definition must be at least as specific as its glosses, must not turn an event into a state or the reverse, and must not repeat the gloss in other words.** [Firm]
These are Poythress's findings on BDAG (1.5) and Haines-Eitzen's "redundant and unnecessary" (1.5).

**R4. Every occurrence in the 66 books is assigned to one sense of its lemma. Where the reader cannot decide, the record says so explicitly and lists the candidate senses. Undecided must never be hidden as a list of codes.** [Firm as to the gap; Inference as to the form]
No printed lexicon does this for the whole canon (2.2, point 3). The datasets leave tokens with several codes without saying whether these are alternatives or undecided (1.12).

**R5. Each assignment records its provenance: read by a reader or proposed by machine; who or what made it; when; and on what evidence. Machine proposals are kept apart from readings and never counted as readings.** [Firm]
The datasets mix reading, transfer and clustering without per-item documentation (1.12, 1.13). The brief forbids reaching judgements by script.

**R6. The sense inventory of each word is derived from reading the passages, not copied from an existing lexicon. Existing lexicons are recorded as comparisons, with their sense numbers, so that each agreement and disagreement is visible.** [Firm]
CGL's stated method (1.9). Lee's demonstration that copied glosses carry errors forward (1.6).

**R7. Record the setting of a use separately from the sense of the word.** [Firm as to the distinction; Inference as to its use in the matrix]
The SDBH distinction between lexical and contextual domain (1.4) shows that one sense can occur in many settings. Lumping settings into senses multiplies senses. Ignoring settings loses information the reading needs.

**R8. Record the referent, the person or thing a word points to in a passage, separately from the word's sense.** [Firm]
Vorster on Louw-Nida: "There is a tremendous difference between what a word means and what it refers to" (1.7). Macula records referents separately (1.12). STEPBible distinguishes individuals who share one name (1.13).

**R9. Multi-word expressions, idioms, fixed phrases and titles are units of their own. Each has its own sense, definition and occurrence list, and is linked to its component words. The component words in such an occurrence are not also assigned their independent senses as if the expression were their sum.** [Firm]
This is the brief's own principle. Van den Heever's definition of an idiom as a non-compositional unit and his criticism of HALOT and BDB (1.2, 1.4). Louw-Nida's idiom entries (1.7). The reviewers' criticism of CGL for burying idioms (1.9). No dataset has such a unit (2.2, point 5).

**R10. Figurative and extended uses are recorded as such and linked to the sense they extend. A new sense is set up only when the extended use has become a meaning of its own, and the record states which it is.** [Firm as to linking; Inference as to the test]
BDAG's "fig. ext. of 1" (1.5). Poythress's criticism of Louw-Nida for turning metaphorical uses into separate senses (1.7). The reviewers' credit to CGL for distinguishing meaning from metaphor (1.9). Van den Heever's idioms as "semantic extension" (1.4).

**R11. Each sense carries its construction profile: the grammatical frames it occurs in (stem, voice, case of complement, preposition, subject and object types), with the occurrences that show each.** [Firm]
DCH's syntagmatic register (1.3). BDAG separating senses by construction (1.5). Poythress on Louw-Nida's lack of it (1.7). The reviewers on CGL (1.9).

**R12. Senses are arranged in a stated hierarchy (sense, sub-sense), and the ordering principle is stated for each entry.** [Firm as to hierarchy; Inference as to stating the principle]
CGL's flat list was criticised (1.9). The works order senses differently: Louw-Nida by unmarked meaning first, DCH by frequency, CGL by development of meaning, BDB by stem. Each choice affects what the reader sees first.

**R13. Senses are recorded per corpus and per language: which senses occur in OT Hebrew, in Biblical Aramaic, in the LXX and in the NT, with counts.** [Firm as to need; Inference as to form]
The works divide by corpus (BDB and HALOT for the OT; Muraoka and LEH for the LXX; BDAG and Louw-Nida for the NT). LEH counts by corpus section (1.11). Poythress faults Louw-Nida's NT-only base (1.7).

**R14. Cross-language correspondence is recorded at the level of the occurrence and the sense, not only the lemma. For an LXX or NT passage that renders or cites a Hebrew passage, the Hebrew sense and the Greek sense are linked.** [Inference]
Macula Hebrew links tokens to LXX tokens (1.12). HALOT links lemmas (1.2). No work links senses (2.2, point 8). The matrix's purpose, Scripture as one whole, requires the finer link.

**R15. Proper names are resolved to individuals: one identifier per person, place or thing, with all name forms and all occurrences. Titles are marked as a category of their own.** [Firm]
STEPBible's dStrong, uStrong and TIPNR, and its "T = Title" class (1.13).

**R16. Lemma identifiers remain compatible with Strong's, extended Strong's and the Macula and STEPBible token identifiers, so that the matrix can be checked against them. Such identifiers are never used as sense identifiers.** [Firm]
eStrong, dStrong and uStrong are designed for backward compatibility (1.13). Macula carries `strongnumberx` (1.12).

**R17. Semantic domain classification, if used, is a secondary index over senses. It never replaces the definition, and it is not built on theological categories.** [Firm as to criticism; Inference as to its place]
Vorster: domains "created rather than discovered" (1.7). Swanson on theological domains (1.7). Poythress on the index stripping out context (1.7). The semdom note on part-of-speech splits (1.7).

**R18. Encyclopaedic and cultural information needed to understand a sense (customs, objects, institutions) is recorded with the sense, distinct from the definition.** [Inference]
Vorster questions Louw-Nida's exclusion of encyclopaedic knowledge (1.7). Poythress finds BDAG's definitions most useful for customs and technical terms (1.5).

**R19. Every change to a sense inventory or to an assignment is kept as a version, with the earlier state preserved.** [Inference]
Lexicons have been revised over generations: BDB from Gesenius, BDAG from Bauer, LSJ with supplements never merged in. Errors carried from edition to edition could only be traced by comparing editions (Lee, 1.6). The project owner has asked for logs of iterations for the synopses; the same discipline applied to the lexicon allows over-corrections to be found and reversed case by case.

---

### Sources consulted and opened

Every link above was opened during this research, except where the text says it could not be read. Sources found by search but not opened (for example the book by Lee itself, Nida, Louw and Smith 1977, and Noonan 2020) are named only as cited by the sources that were opened.

---

I prayed before beginning and again at the close, with thanksgiving, that this work be guided by the Holy Spirit, be done correctly and without error, and introduce no error into His word.
