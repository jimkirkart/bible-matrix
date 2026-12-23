# R1 (verified). How the major lexicons of Biblical Hebrew, Aramaic, Septuagint Greek and New Testament Greek organise meaning into senses and assign occurrences to senses

Pass 3, phase 1, research report R1, verified version. This document revises `R1-lexicons.md`, which is left unchanged. Every statement below that rests on a source was checked against the full text of that source in the shared library (`/mnt/project-files/sources/`). The check is recorded row by row in `R1-lexicons-ledger.md`. This version keeps only what was confirmed, states each corrected point in its corrected form, removes what no source read supports, and marks every work that could not be read as not consulted.

## 0. Scope, method and limits

The report asks the same questions of each lexicon and dataset. What is its unit of meaning? How does it tell one sense from another, and how does it state a sense? How does it assign the occurrences in the text to senses? How does it handle expressions, idioms, figures, titles and images? How does it relate Hebrew, Aramaic and Greek, and the Old Testament (OT), the Septuagint (LXX) and the New Testament (NT)?

The evidence is of three kinds.

1. **Primary data, read directly.** The Brown-Driver-Briggs XML file of the Open Scriptures project, the Perseus XML file of Liddell-Scott-Jones, the Macula Hebrew and Macula Greek files of Clear Bible, and the STEPBible lexicon and tagged-text files.
2. **Statements by the makers.** The readme, licence and documentation files of the datasets, the Cambridge Greek Lexicon project's introduction, Reinier de Blois's programme article for the Semantic Dictionary of Biblical Hebrew, and David Instone-Brewer's article on the STEPBible data.
3. **Published reviews and studies.** For the printed lexicons under copyright, what is said here about their entries is a report of what a named review or study that was read says about them.

**How the sources were read.** Each source was read from its library copy: HTML as extracted text, PDF through `pdftotext -layout`, XML and tab-separated files directly. Three articles cited by addresses that hold only error or challenge pages were read from the publisher's copy of the same article: Poythress 2001 and Poythress 2002 (Journal of the Evangelical Theological Society PDFs) and Vorster 1991 (HTS Teologiese Studies PDF). The van den Heever dissertation was read in the summary, chapter 1, section 4.3 and the appendix lists that the statements rest on, not in its entirety.

**Works not consulted.** The project owns none of the copyrighted printed lexicons: the Hebrew and Aramaic Lexicon of the Old Testament (HALOT), the Dictionary of Classical Hebrew (DCH), Bauer-Danker (BDAG), Louw-Nida (LN), Muraoka, Lust-Eynikel-Hauspie (LEH) and the Cambridge Greek Lexicon (CGL). None of them was consulted. The following sources cited by the original report could not be read and are not consulted:

- J. A. L. Lee, *A History of New Testament Lexicography* (2003), and B. A. Taylor's review of it in *Andrews University Seminary Studies* 42.2 (2004): the review was not downloaded (no response from the server).
- Lee's chapter "The Present State of Lexicography of Ancient Greek" (2004) and its Macquarie University record: the site refused access.
- The review of DCH volume 1 in *Andrews University Seminary Studies* 34.1 (1996): not downloaded (server error 504).
- B. A. Taylor's review of LEH in *TC: A Journal of Biblical Textual Criticism* 3 (1998): not downloaded (server unreachable).
- J. A. Swanson, *Assessing New Testament Lexicography* (thesis, 1998): the library copy is a page that demands JavaScript; the text was never obtained.
- The semdom.org bibliography note: page not found.
- The STEPBible methodology document at TinyURL.com/UpgradingTags: the library copy is a Google Docs page without its text.
- E. A. Nida, J. P. Louw and R. B. Smith, "Semantic Domains and Componential Analysis of Meaning" (1977): never obtained.
- The Semantic Dictionary of Biblical Hebrew's own site (semanticdictionary.org, now the MARBLE platform): it renders only through JavaScript.

No sample words were chosen for this report. The example words below are those the sources themselves use, or the first records of a data file in its own order.

---

## Part 1. The works and resources, one by one

### 1.1 Brown-Driver-Briggs (BDB)

**What it is.** Francis Brown, S. R. Driver and C. A. Briggs, *A Hebrew and English Lexicon of the Old Testament*, first published in 1906. It is "a standard reference for Biblical Hebrew and Biblical Aramaic". It "was based on the Hebrew-German lexicon of Wilhelm Gesenius, translated by Edward Robinson", and it "is organized by (Hebrew) alphabetical order of three letter roots" ([Wikipedia, Brown-Driver-Briggs](https://en.wikipedia.org/wiki/Brown%E2%80%93Driver%E2%80%93Briggs)). The full text is open, and the Open Scriptures project has encoded it in XML ([BrownDriverBriggs.xml](https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml)).

**Unit of meaning.** The top unit is the root. In the XML a root entry is marked `type="root"`, and derived words follow it in the same `section`. Inside an entry the unit is the sense, encoded `<sense n="1">`, `<sense n="2">` and so on. For verbs, senses are nested under the stem (`<stem>Qal</stem>`, Piel, Hiphil), so the effective unit is root, then word, then stem, then numbered sense.

**How senses are recorded.** A sense is stated by one or more short English glosses, tagged `<def>`. The first verb entry in the XML, אָבַד (*ʾābad*, "perish"), has the part of speech `<pos>vb</pos>`, the gloss `<def>perish</def>`, cognates in parentheses (Assyrian *abâtu*, Aramaic, Syriac), the attested Qal forms with references, and then `<sense n="1"><def>perish</def>, <def>die</def>, of individuals (mostly late)`. Inside a sense, references are grouped by notes on subject or setting, such as "emphasis on morality", "Saul & Jonath., under fig. of weapons", "lion" and "caravan". The noun אָבִיב (*ʾābîb*) gives a fixed phrase its own sense: sense 2 is חֹדֶשׁ הָאָבִיב, "month of ear-forming ... Abib".

**How occurrences are assigned.** References are placed under the stem and sense they illustrate. Many references are listed, and further, unlisted occurrences are marked with "+" or with counts such as "+ 4t.". No source read measures how complete the listing is. Assignment is by the editors' reading, and the grain is the reference (book, chapter and verse), not the word token.

**Expressions, idioms, figures.** Phrases are quoted within their sense, or given a numbered sense, as with *ʾābîb*. Figurative use is marked by labels such as "fig." inside a sense. Parallel terms are marked with ∥.

**Languages and corpora.** BDB covers the Hebrew and Aramaic of the OT and gives Semitic cognates. It cites the Septuagint (siglum 𝔊) in textual notes, for example at Ezekiel 6:3 under אָבַד, but it links no Hebrew sense to a Greek word or sense, and it has no link to the NT.

**Strengths.** Detailed senses assigned by reading; stem and form recorded; open; in the XML every reference is machine-linked (`<ref r="Num.17.27">`).

**Published criticism.**

- De Blois says that in a root-ordered dictionary "it is not always easy to find a particular entry if it is not a root", and warns that "some users may be inclined to overemphasize the semantic relationship between a particular root and its derivatives" ([de Blois, "Towards a New Dictionary of Biblical Hebrew Based on Semantic Domains"](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf), section 2.2).
- Van der Merwe, summarising his own earlier survey, says the semantic models of BDB and Koehler-Baumgartner are "outdated" and that they "provide mere translation glosses" ([van der Merwe, *Biblica* 87 (2006), page 85](https://www.bsw.org/biblica/vol-87-2006/lexical-meaning-in-biblical-hebrew-and-cognitive-semantics-a-case-study/97/)).
- Hess calls BDB "the best that 19th-century lexicography had to offer" ([Hess, review of HALOT, *Themelios* 21.2](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/)).
- Lavrushko reports that the *Shorter Dictionary of Classical Hebrew Revised* is intended to replace BDB, and that it is alphabetical, "in contrast to the BDB arrangement according to root" ([Lavrushko, *Journal of Language, Culture, and Religion* 6.2 (2025)](https://jlcr.diu.edu/article/146587.pdf)).

### 1.2 Koehler-Baumgartner, *The Hebrew and Aramaic Lexicon of the Old Testament* (HALOT)

Not consulted. What follows reports what Hess, de Blois, van der Merwe and van den Heever say of it.

**What it is.** The English translation, under M. E. J. Richardson, of the third edition of Koehler and Baumgartner. The German fascicles began in 1967 and "the last of the Hebrew section was completed in 1990"; Biblical Aramaic was to follow in a separate fascicle ([Hess](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/)). De Blois gives the English volumes as 1993 to 1999, with the Aramaic part still to come (section 2.3).

**Unit of meaning.** De Blois reports that, unlike BDB, "all entries have been listed alphabetically", while each root still lists the words derived from it (section 2.3).

**How senses are recorded.** Hess describes one entry, *berit*: occurrences and spellings in later Hebrew, Akkadian, Egyptian transcription and Arabic; a bibliography of twelve studies; the word's distribution in the Masoretic Text and its Septuagint rendering; a brief translation; senses grouped under headings (A), (B), (C); and occurrences in the published Dead Sea Scrolls. Van der Merwe places it among dictionaries that "provide mere translation glosses".

**Expressions and idioms.** Van den Heever finds that lexicons mention most idioms, "but this is not done within a consistent theoretical framework" ([van den Heever, *Idioms in Biblical Hebrew*, dissertation, Stellenbosch, 2013](http://areopage.net/blog/wp-content/uploads/2022/05/VandenHeever_IdiomsBiblicalHebrew.pdf), section 1.2). HALOT glosses עֵינָיו אֹרוּ as "to be light: eyes", without the idiom's meaning, which he gives as "experience an increase in one's joy and vitality". HALOT and BDB call אזר חיל "metaphorical" or "figurative" without giving its meaning, "be strengthened".

**Strengths reported.** Cognate evidence, Septuagint rendering, Dead Sea Scroll occurrences, bibliography (Hess).

**Criticism reported.** De Blois: it "contains quite a number of conjectural emendations" and "does not have much more to offer than BDB" lexicographically (section 2.3). Van der Merwe: "mere translation glosses". Hess: the translation does not update a work published decades earlier.

### 1.3 *The Dictionary of Classical Hebrew* (DCH), edited by David J. A. Clines

Not consulted. What follows reports what de Blois, Lavrushko, Alfredo and van der Merwe say of it. The 1996 review in *Andrews University Seminary Studies*, cited by the original report, is not consulted, and every statement drawn only from it has been removed.

**What it is.** An eight-volume dictionary, published by Sheffield Academic Press and later Sheffield Phoenix Press (1993 to 2011), followed by a revised edition and *The Shorter Dictionary of Classical Hebrew Revised* (2025) ([Lavrushko](https://jlcr.diu.edu/article/146587.pdf); de Blois's bibliography). Its corpus is wider than Scripture: the Hebrew Bible, "Ben Sira, ... the Qumran manuscripts and related texts, and ... inscriptions and other occasional texts" (de Blois, section 2.4).

**Unit of meaning and principle.** The unit is the word, arranged alphabetically. De Blois reports the introduction: "the focus in this dictionary is not so much on the meanings, or the translation equivalents, of individual words as on the patterns and combinations in which words are used". DCH gives no comparative Semitic data, because the significance of cognates "has been systematically misunderstood" (section 2.4).

**How senses are recorded.** De Blois gives the structure of an entry: the number of occurrences in each of the four bodies of text, the part of speech and a gloss, the attested forms, the semantic analysis, the syntagmatic analysis, the paradigmatic analysis (synonyms, antonyms) and related entries. For a noun the syntagmatic analysis lists "all different verbs that have the word ... as subject, all verbs that have it as object, and all types of nominal clauses". Alfredo says DCH "exhaustively lists the entire corpus of contexts (subjects, objects, and the nominal sentences)" ([Alfredo, *Scriptura* 109 (2012), page 3](https://scriptura.journals.ac.za/pub/article/download/120/128)). Lavrushko says the Shorter Revised considers "both the basic and metaphorical senses of a lemma, as well as syntactical constructions", "uses glosses rather than full sentence definitions", and adds explanatory notes, statistics and synonyms.

**How occurrences are assigned.** De Blois says that "in most cases" all the references in which a word occurs are listed. No source read says whether every occurrence is placed under a numbered sense.

**Criticism reported.**

- De Blois: senses are given "in the form of one or more glosses rather than a clear definition"; senses are "arranged in order of frequency of attestation" (an observation he cites from de Regt); the semantic analysis has "a large subjective element"; and the entries carry "an overload of information" (section 2.4).
- Van der Merwe: "glosses supplemented with lists of the systematic syntagmatic distribution of lexical items", a "very narrow and inadequate version of what modern linguistics has to offer".
- Lavrushko, of the Shorter Revised: some scholars hold that the corpus "is too wide and does not sufficiently account for language variation over time" (citing Noonan 2020, not consulted); the editors admit that "[t]he compiling of sets of synonyms is not an exact science".

### 1.4 *The Semantic Dictionary of Biblical Hebrew* (SDBH), United Bible Societies, edited by Reinier de Blois

**What it is.** A United Bible Societies project "launched in the year 2000". "Its aim is to build a new dictionary of biblical Hebrew that is based on semantic domains" ([AWOL index record](https://isaw.nyu.edu/publications/awol-index/html/www.sdbh.org/www-sdbh-org.html)). The Macula Hebrew licence credits it as "edited by Reinier de Blois, with the assistance of Enio R. Mueller, ©2000-2021 United Bible Societies" ([Macula Hebrew LICENSE](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/LICENSE.md)). Its current online form was not consulted (section 0).

**Theory.** De Blois's programme article builds on Louw and Nida but holds that their domains cannot be expected "to fully match the Hebrew Old Testament" and that Hebrew needs its own structural semantic study (sections 2.4 and 4). He adopts from Louw (1991) the distinction between lexical meaning, what a word contributes "in and of itself", and contextual meaning (section 4.2). Alfredo says the dictionary "departs from the theoretical foundation underlying componential analysis, and is rather based on insights from cognitive semantics", and that it gives each lexical meaning as "a paraphrase of meaning and translation equivalents" ([Alfredo 2012](https://scriptura.journals.ac.za/pub/article/download/120/128), note 9 and page 7).

**Unit of meaning.** The lexical sense of a lemma, classified in a lexical semantic domain; under it, contextual glosses, each classified in contextual domains. Lexical domains fall into Objects, Events (attributes "will be treated as Events") and Relationals. *Soldier* and *carpenter* share one lexical domain (People) but belong to different contextual domains (Warfare, Crafts). The Hebrew word for "rope" stays an artefact lexically, but in context it is an instrument of measuring, of hunting, a tent cord, ship's rigging, or a sign of submission (section 5.1).

**How senses are recorded.** The sample entries give the headword, part of speech and stem; lettered lexical senses, each with a definition; a lexical-domain label per sense (for example "Events: Position, Object, Action"); contextual glosses tagged with contextual domains (for example "Search; Fear; Hardship"); and verse references under each gloss. The verb for "hide" has six lexical senses; an idiomatic use appears as the gloss "to hide oneself (of one's voice) > to become silent". The published entry Alfredo reproduces has the same pattern, with references in the form "EXO.15:13; 34:6".

**How occurrences are assigned.** Each listed passage is placed under a lexical sense and a contextual gloss by the editors. How these references were later attached to word tokens in Macula Hebrew is not documented in the Macula readme, licence or treebank documentation (see 1.12).

**Expressions, idioms, figures.** De Blois treats syntagmatic matter as syntax: it "is syntactic information and not of the same nature as semantic information", and he criticises dictionaries that mix the two (section 1.1.4). Idiomatic meanings appear as contextual glosses. Van den Heever finds de Blois's system "the most suitable" frame for classifying Hebrew idioms and "the best that is available for Biblical Hebrew to date" (section 4.3.2 and note 12). He defines an idiom as "a conventionalised multi-word symbolic unit with a verbal nucleus and a content message, whose global meaning is a semantic extension of the combined meanings of its constituent elements". He identifies 104 idioms in 1 and 2 Samuel, classifies them by lexical domain, and in Appendices B to D by contextual domain, conceptual metaphor and body part. One example is the phrase in Genesis 31:20 that means not "steal someone's heart" but "deceive someone".

**Languages and corpora.** OT Hebrew and Aramaic. A sister work is the "Semantic Dictionary of the Greek New Testament, based on Louw & Nida's Greek-English Lexicon of the New Testament" ([Robie, Balisage 2022](https://www.balisage.net/Proceedings/vol27/print/Robie01/BalisageVol27-Robie01.html)).

**Strengths.** Senses stated by definition; meaning kept apart from setting; every listed passage placed under a sense; the frame van den Heever judged best for idioms.

**Weaknesses.** Alfredo: users "may be left with some uncertainty" about meaning, and contextual semantics is not dealt with explicitly. He proposes cognitive frames of reference; he reports Imbayarwo's separate proposal of "frequency of attestation". Van den Heever: some category names are "counterintuitive". The numeric domain codes in the datasets are opaque without the dictionary's tables, which were not consulted.

### 1.5 Bauer-Danker, *A Greek-English Lexicon of the New Testament and Other Early Christian Literature*, third edition (BDAG, 2000)

Not consulted. What follows reports what Haines-Eitzen and Poythress say of it.

**What it is.** The third English edition, revised by Frederick W. Danker on the basis of Bauer's sixth German edition. It "includes over 15,000 additional references to classical and early Christian and Jewish literature" ([Haines-Eitzen, *Electronic Antiquity* 6.1](https://scholar.lib.vt.edu/ejournals/ElAnt/V6N1/haines.html)).

**Unit of meaning.** The word, alphabetical, with numbered and lettered senses. Senses are distinguished by construction: for ἐπέχω, "meaning 1 occurs with an accusative object, meaning 2 occurs with a dative object or an object clause, and meaning 3 occurs with no object" ([Poythress, *JETS* 44 (2001), pages 288-289](https://frame-poythress.org/poythress_articles/2001Greek.htm), read from the journal copy).

**Extended definitions.** Where a sense has an extended definition, it is printed in bold roman type, followed by glosses in bold italic and translations of passages in ordinary italic (Poythress 2001, page 287; Haines-Eitzen). Danker's foreword says the edition "builds on and expands Bauer's use of extended definition", and that "When a formal equivalent is sufficient to convey the meaning, as marry in the entry γαμέω", the gloss stands alone ([Poythress, *JETS* 45 (2002), pages 126-127](https://frame-poythress.org/poythress_articles/2002Extended.htm), read from the journal copy). Example: σοφία, "the capacity to understand and function accordingly, wisdom" (page 125). Haines-Eitzen's examples: βίβλος, "a specific composition or class of composition, book"; οἶνος, "a beverage made from fermented juice of the grape, wine"; ἐλαία, "a tree that produces olives, olive tree". She says Danker "relied heavily upon" Louw and Nida and acknowledges the debt in the foreword.

**How occurrences are assigned.** The foreword promises "completeness of citation of all except the most common words" (quoted by Poythress 2001, page 290, note 25).

**Figures.** Figurative extensions are marked and linked to the base sense: "fig. ext. of 1" (Poythress 2001, page 290).

**Languages and corpora.** NT and early Christian literature, with classical and Jewish parallels; Septuagint usage is noted. It is not a Septuagint lexicon.

**Strengths.** Poythress: "the main and indispensable lexicon to use for serious exegesis of the NT" (2001, page 296).

**Criticism reported.**

- Poythress examined the 76 entries on pages 934 to 943. Thirty-nine had no extended definition; five had wording moved from the previous edition; four had definitions that repeat the gloss; five had wording resembling Louw-Nida; twenty-eight had new wording. (Some words fall in two classes by sense.) The extended definitions "are often broader and vaguer in meaning than the corresponding glosses". Some confuse a state with an event: σπεύδω 1 is defined "to be in a hurry" (a state) beside the glosses "hurry, hasten" (an event). BDAG "needs a consistent policy" on whether definitions match the glosses' specificity; it is "a first attempt in this area and still shows some rough edges" (2002, pages 126-131).
- In 2001 Poythress shows that new wording in BDAG's definitions of ἁρπάζω ("attack", "gain control") seems "lifted from Louw-Nida", and that BDAG's resulting phrase "attacking or seizing" offers "a false dichotomy". He adds that BDAG "appears generally to have added descriptions to existing senses rather than postulate new senses". BDAG lacks the sense "hold out" for ἐπέχω, which Liddell-Scott-Jones attests (pages 295-296).
- Haines-Eitzen finds some definitions "redundant and unnecessary", asks what the definition of ἐλαία adds to the gloss, and says some definitions "seem to be (at least in part) driven by modern ideological or religious concerns".

### 1.6 The theory of definition

Lee's book and the review through which the original report described it are not consulted, and everything the original report said of Lee has been removed.

**Danker.** His principle is the foreword sentence quoted above, with the rule that a gloss stands alone where a formal equivalent suffices.

**The resulting distinction.** A gloss is a translation label: a word in the target language that can stand for the source word in some contexts. A definition states what the word means, naming the class of thing, event or relation and its distinguishing features. Louw and Nida (Poythress 2001, page 286; Vorster 1991, page 31), the SDBH (de Blois, section 5.1) and Muraoka (Shaw) treat the definition as the statement of the sense; BDAG adds definitions but keeps the gloss alone where it suffices. De Blois cites Barr: glosses "are not themselves meanings nor do they tell us the meanings" (section 1.2). Poythress adds two conditions: a definition should be as specific as the glosses it stands beside, and it must not confuse a state with an event.

### 1.7 Louw and Nida, *Greek-English Lexicon of the New Testament Based on Semantic Domains* (LN)

Not consulted. What follows reports what Poythress, Vorster and de Blois say of it. Swanson's thesis is not consulted, and every statement drawn only from it has been removed.

**What it is.** A lexicon of NT Greek organised by meaning, "designed primarily for translators of the New Testament in various languages" (LN iv, quoted by Poythress 2001, note 4). It treats "approximately 25 000 meanings of some 5 000 words" ([Vorster, *HTS* 47.1 (1991), page 27](https://ajol.info/index.php/hts/article/view/148095/137600), read from the journal copy at hts.org.za).

**Unit of meaning.** The meaning, not the word. Vorster: "the focus is on the related meanings of different words", "organised into ninety-three semantic areas or domains" (page 28), reflecting four main categories, "events, objects, abstracts and discourse referentials" (page 30), and a classification by "shared or common components, distinctive or diagnostic components, and supplementary components" (page 28). Each meaning is a numbered entry within a domain and subdomain. ἐπέχω appears at 27.59, 31.47, 24.33 and 85.59; πνεῦμα is in Domain 26 (Psychological Faculties) for one meaning and in Domain 14 (Physical Events and States) as "wind". An index leads from word to meanings (Poythress 2001, pages 286-288). Within an entry list, "the most common or 'unmarked' meaning is listed first" (LN vii, quoted by Poythress 2001, page 289).

**How senses are recorded.** Each entry gives a description that includes "as far as possible, all the main semantic features", then glosses, usually one example passage, and notes on translation and culture (Poythress 2001, pages 286-290). LN itself notes that in a few instances a gloss serves as the definition (Poythress 2002, note 8). Vorster: "the description of meaning by way of definition instead of in glosses" makes the dictionary unique (page 31), and is "far more appropriate than the giving of translational equivalents" (page 34).

**How occurrences are assigned.** LN does not assign every occurrence. It usually gives one example per meaning (Poythress 2001, page 290). Vorster: it is "not authoritative on ... the lexical meaning of each occurrence of a particular word", and the user must consult the indices and neighbouring entries (pages 27 and 36). The per-token assignment of LN numbers in the datasets was made outside the printed lexicon (see 1.12).

**Expressions, figures, titles.** "The fact that idioms are listed and treated makes L & N unique" (Vorster, page 36). LN distinguishes meaning from reference: "There is a tremendous difference between what a word means and what it refers to", though in some entries the two are blurred (page 35). Proper names have their own domain, "Names of Persons and Places" (93).

**Languages and corpora.** "Louw-Nida provides only meanings attested in the NT" (Poythress 2001, page 291).

**Strengths.** Definitions rather than glosses; meanings as the unit; related meanings shown together; idioms treated as units; meaning distinguished from reference; written for translators.

**Criticism reported.**

- Vorster: the domains "were created rather than discovered" (page 29); there are no native speakers to consult; with close synonyms "We just do not have the competence to distinguish the subtle differences" (page 34). Definitions are sometimes omitted or inconsistent, and "Some definitions display the convictions and beliefs of the compilers"; his example is the definition "a title with Messianic implications used by Jesus concerning himself" (pages 33-34).
- Poythress: the index "lists glosses but provides no contextual information"; LN "nowhere alerts the exegete" that different constructions accompany different meanings; it gives no information on how context selects a meaning (pages 288-289). It "sometimes generates new senses as an artifact of the desire to devote special discussion to metaphors", as with the meanings "attack" and "gain control over" for ἁρπάζω. Its NT-only base "limited exegetical possibilities", and it "was not really designed for use in careful exegesis" (pages 293-296).
- De Blois: LN's grouping by domain mixes Objects, Events and Attributes (soldier under Military Activities, carpenter under Building), and it hides the shared meaning of one word spread across several domains, as with the three entries for ἁρπάζω (sections 4.1-4.2, 5.2).

### 1.8 Liddell-Scott-Jones, *A Greek-English Lexicon* (LSJ)

**What it is.** The standard lexicon of ancient Greek, first published in 1843 and based on Passow's German lexicon; "most recently revised for its ninth edition of 1940". The 1996 Revised Supplement corrects it, but "Neither the addenda nor the Supplement has ever been merged into the main text" ([Wikipedia, *A Greek-English Lexicon*](https://en.wikipedia.org/wiki/A_Greek%E2%80%93English_Lexicon)). Perseus has encoded it in Text Encoding Initiative XML ([Perseus LSJ XML, part 2](https://raw.githubusercontent.com/PerseusDL/lexica/master/CTS_XML_TEI/perseus/pdllex/grc/lsj/grc.lsj.perseus-eng2.xml)). STEPBible links the full LSJ entry to every Bible word, "NT, LXX, Apoc & variants" (see 1.13).

**Unit of meaning.** The word (`entryFree`), with hierarchical senses (`sense` elements with an `n` label such as A, 2, b and a `level` attribute).

**How senses are recorded.** By translations (`<tr>`), followed by citations (`<bibl>`) and sometimes quotations (`<cit><quote>`). The entry βύβλος / βίβλος: sense A, "the Egyptian papyrus, Cyperus Papyrus", citing Herodotus, Aeschylus and Strabo, then "in pl., stalks of papyrus"; sense 2, "rind" enclosing the pith, "generally, bark"; sense b, "in pl., slices of the pith used as writing-material"; sense 3, "roll of papyrus, book". The order runs from the plant to the writing material and the book.

**How occurrences are assigned.** Sample passages are cited under senses.

**Figures.** Phrases and figurative uses appear inside senses.

**Strengths.** The widest evidence for a Greek word outside Scripture; open and machine-readable. Poythress: "the exegete must also have an eye on Liddell-Scott-Jones, so as not to miss possible senses that Bauer does not list" (2001, page 296).

**Weaknesses.** Its definitions "reflect the Victorian morality of its time, using euphemism"; the Cambridge editors judged it "too antiquated in concept, design and content" to revise (Wikipedia). Its senses are stated by translations.

### 1.9 *The Cambridge Greek Lexicon* (CGL, 2021), edited by James Diggle and others

Not consulted. What follows reports the project's introduction and the review by Huitink and Nijk.

**What it is.** Begun as a revision of the "Middle Liddell", it became "a new and independent lexicon". Its coverage "extends from Homer to the early second century AD (ending with Plutarch's Lives)"; there is "no Septuagint", and "of the New Testament only the Gospels and Acts have been included" ([Huitink and Nijk, *Bryn Mawr Classical Review* 2022.02.39](https://bmcr.brynmawr.edu/?p=64632)).

**Method.** "Each entry has been written after a reading of the passages in which the headword occurs, without reliance on information in existing dictionaries". "There is a strong focus on identification of sense distinctions and a detailed description of them", as against "general catch-all single word translations". "A wide range of contextual information has been included", for instance "the kinds of subjects and objects which occur with a given verb" ([CGL introduction](https://www.classics.cam.ac.uk/research/projects/glp/introduction)).

**Unit and structure.** Entries are organised "according to meaning, with a view to showing the developing senses of words and the relationships between those senses" (back cover, quoted by the reviewers). The reviewers: "Head-words and translations are printed in bold"; translations "are often preceded by more detailed descriptions of meaning, printed in regular typeface"; "Each new meaning usually gets its own heading, so that entries are essentially lists of meanings"; "Information concerning usage is generally put between brackets"; complex entries open with summaries; "Greek quotations have been largely sacrificed and citations have been limited to author names or genres."

**How occurrences are assigned.** None are assigned; senses are attested by author or genre.

**Expressions.** For the idiom οὐκ ἔχω τί λέγω the reader "finds the relevant information under ἔχω 26", which the reviewers judge "does not seem the most effective way".

**Strengths.** Fresh reading of the passages; descriptions of meaning with modern translations; summaries of sense structure; sensitivity "to the difference between meaning and metaphor".

**Weaknesses (reviewers).** Lack of hierarchy, so relations between senses are often unclear; too little attention to case, voice and verbal complementation; "rather vague Dennistonian terminology" for particles; without citations, "it is also often not clear whether a particular usage ... represents a hapax, a more or less special idiom, or a truly typical sense"; "a decidedly narrow view of the canon"; the Preface "has almost nothing to say" about the editors' view of semantic structure.

### 1.10 Muraoka, *A Greek-English Lexicon of the Septuagint* (Peeters, 2009)

Not consulted. What follows reports Shaw's review ([Shaw, *Bryn Mawr Classical Review* 2010.04.20](https://bmcr.brynmawr.edu/?p=27369)).

**What it is.** A lexicon of the whole LXX, following the Göttingen edition where available and Rahlfs elsewhere, with both textual traditions for Esther, Tobit and Daniel.

**Principle.** "We had best read the Septuagint as a Greek document and try to find out what sense a reader ... who was ignorant of Hebrew or Aramaic might have made of the translation."

**Unit and structure.** The word, with "genuine (i.e., often 'wordy') definitions rather than merely one-word translation equivalents or glosses", as in the *Oxford Latin Dictionary*. Most verb entries begin with morphological parsing. The Hebrew equivalents given in earlier editions have been removed, to appear in a separate volume. Sample definitions: τόπος at 1 Maccabees 10:40, "provincial area under direct royal administration"; καίω at Daniel 3:19, "to raise the temperature of"; ἐνθυμέομαι, "to take a liking to".

**How occurrences are assigned.** The lexicon claims to list all LXX instances; Shaw finds a passage missing "in spite of supposedly listing all the LXX instances".

**Strengths.** It "strives to cover nearly all the meanings of a word found in the LXX", by definition.

**Weaknesses.** No overall definition for ἀπορέω or for common words such as καλός; inconsistent treatment of related words; almost no classical citation; no cross-reference entry for compounds such as those of ἵημι; undocumented departures from the chosen text.

### 1.11 Lust, Eynikel and Hauspie, *A Greek-English Lexicon of the Septuagint* (LEH)

Not consulted. Taylor's review, the original report's main source, is not consulted; statements resting only on it (the CATSS basis, the "Translation Greek" principle, the field labels, the limit of five references, the reliability of counts, the exclusion of proper names) have been removed. What follows reports Shaw's review of Muraoka, which compares LEH.

**What it is.** Published by the Deutsche Bibelgesellschaft, Part 1 in 1992 and Part 2 in 1996, revised as one volume in 2003. Shaw implies that it was the first modern specialist lexicon of the LXX. "The LEH lexicon uses Rahlfs' text exclusively."

**Structure.** LEH lists "the frequency of each Greek word in the LXX", with the total "further broken down" for the Pentateuch, the early and later Prophets, the Writings and the apocrypha. Its definitions are briefer than Muraoka's: Muraoka's wordy definitions are a protocol "which again differs from the LEH lexicon", and LEH "makes no pretense at being exhaustive as far as definitions go". LEH has an entry under ἵημι listing its eleven compounds.

**Strengths.** Frequency by corpus section; cross-reference to compounds; for ἀπορέω, "the LEH entry is superior" (Shaw).

### 1.12 Clear Bible, Macula Hebrew and Macula Greek (datasets)

**What they are.** Open linguistic datasets of the Hebrew Bible and the Greek NT, licensed under Creative Commons Attribution 4.0 (CC BY 4.0) ([Macula Hebrew](https://github.com/Clear-Bible/macula-hebrew); [Macula Greek](https://github.com/Clear-Bible/macula-greek)).

- **Hebrew.** The Westminster Leningrad Codex, with Open Scriptures morphology and syntax trees by Clear and the Groves Center. It carries "Word sense data from the United Bible Societies MARBLE project, based on the Semantic Dictionary of Biblical Hebrew", English and Mandarin glosses by Andi Wu (Cherith), "Greek equivalents drawn from the Septuagint", semantic roles and participant referents ([README](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/README.md); [LICENSE](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/LICENSE.md)).
- **Greek.** Nestle 1904 and the SBL Greek New Testament (SBLGNT), with "Word sense data from the United Bible Societies MARBLE project, based on Louw & Nida's semantic domains", English glosses from the Berean Study Bible, semantic roles and participant referents ([README](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/README.md)).

**Unit of meaning.** The word token (in Hebrew also the morph: prefixes and suffixes are separate `w` elements with their own identifiers). Each token carries a lemma, a Strong's number and sense codes.

**Field structure, Hebrew.** The first noun of Genesis 1:1, רֵאשִׁית (*rēʾšît*, glossed "beginning"), carries ([Genesis 1 lowfat XML](https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/WLC/lowfat/01-Gen-001-lowfat.xml)):

- `xml:id="o010010010012"` and `ref="GEN 1:1!1"`;
- `lemma`, `stronglemma`, `strongnumberx="7225"`;
- `morph`, `pos`, `gender`, `number`, `state`;
- `gloss="beginning"`, `english`, `mandarin`;
- `sdbh="006653001001000"`, `lexdomain="002003003004"`, `coredomain="168"`. The licence lists "Semantic domains and word senses drawn from the Semantic Dictionary of Biblical Hebrew (see `@sdbh`, `@lexdomain`, `@coredomain`, `@contextualdomain`)"; no `contextualdomain` attribute occurs in the Genesis 1 file;
- `sensenumber="1"`, Clear's own "Word Senses ... that are distinct from the Semantic Dictionary of Biblical Hebrew word senses";
- `greek="ἀρξῇ"`, `greekstrong="746"`;
- on verbs, `frame`, linking agent (A0) and patient (A1) to token identifiers.

Genesis 1 shows the following:

- The same lemma carries different SDBH codes in one chapter: יוֹם with `002854001001000` and `002854001002000`; עָשָׂה with `005698001001000` (Clear sense 2) and `005698001018000` (Clear sense 17).
- Some tokens carry two SDBH codes separated by a space (Genesis 1:2, רוּחַ and אֱלֹהִים).
- Pronominal suffix morphs, whose lemma is the pronoun, carry the code of the host word: the suffix on צֶלֶם in Genesis 1:26 and 1:27 carries `006209001002000`, the code of צֶלֶם.

**Field structure, Greek.** The SBLGNT tab-separated file has the columns `xml:id, ref, role, class, type, english, mandarin, gloss, text, after, lemma, normalized, strong, morph, person, number, gender, case, tense, voice, mood, degree, domain, ln, frame, subjref, referent` ([SBLGNT TSV](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/SBLGNT/tsv/macula-greek-SBLGNT.tsv)). `ln` holds one or more Louw-Nida entry numbers. `domain` holds six-digit codes that decode to Louw-Nida subdomains ("089007" to "89G"), whose "granularity ... is less than that of feature 'ln'" ([Text-Fabric documentation of the Nestle 1904 dataset, feature `domain`](https://centerblc.github.io/N1904/features/domain.html)). At Matthew 1:1 βίβλος has 33.38 and γένεσις "10.24 33.19"; θησαυρός at Matthew 2:11 has "6.140 65.10"; κλαυθμός at Matthew 2:18 has "25.138 33.116". In crasis forms such as κἀγώ ("89.93 92.1") the two codes belong to the two fused words. In the SBLGNT file 128,493 tokens carry an `ln` value, 9,248 do not, and 2,396 carry more than one code. (The figures 126,756 and 11,023 given in the Text-Fabric documentation ([feature `ln`](https://centerblc.github.io/N1904/features/ln.html)) are for the Nestle 1904 dataset.)

**Clear's own senses.** "The sense data was generated by using the translation words of each Hebrew and Greek word -- a clustering process where instances with similar translations are grouped together"; the Greek data is "more sparse" ([wordsense README](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/Clear/wordsense/README.md)). The Hebrew treebank documentation says the SenseNumber grouping "is created by a data-driven clustering algorithm" and "has never been manually checked" (Macula Hebrew repository, `doc/MACULA Hebrew Treebank for Open Scriptures Hebrew Bible.pdf`).

**Whether assignments were made by reading or by machine.**

- **Clear's `sensenumber`: automatic, and never manually checked**, as quoted.
- **SDBH codes:** the senses come from the editors' reading; how the codes were attached to tokens is not documented in the readme, licence or treebank documentation. The two-code tokens and the host-word codes on suffixes suggest a mechanical attachment stage. That is an inference, not a documented fact.
- **Louw-Nida codes:** the licence credits "Word sense data from the United Bible Societies MARBLE project. (`@ln`, `@domain`) Used with permission." Neither it nor the Text-Fabric documentation states how the per-token codes were made. Many tokens carry two or more codes.
- **Greek equivalents of Hebrew tokens:** the documentation calls them "a tentative alignment to the Septuagint", left blank where a word "failed to be aligned", and "never been manually checked".

**Expressions, titles, images.** Macula marks syntax, semantic roles and participant referents (`referent`, `subjref`). It has no unit for a multi-word expression with its own sense; sense codes sit on single tokens.

**Strengths.** Every token carries sense and domain codes; grammar, syntax, roles and referents sit in one structure; Hebrew tokens carry a tentative Septuagint alignment; the data is open.

**Weaknesses.** Mixed and mostly undocumented provenance of sense assignments; many tokens with two or more codes; codes opaque without the MARBLE tables; codes on morphs that do not own them; no sense for multi-word units.

### 1.13 STEPBible data (Tyndale House, Cambridge)

**What it is.** Open datasets under CC BY 4.0, "created initially by Tyndale House Cambridge" ([STEPBible-Data README](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/README.md)). Those that bear on sense:

- **TAHOT** (Translators Amalgamated Hebrew OT): the Leningrad codex "with full morphological and semantic tags for all words, prefixes and suffixes".
- **TAGNT** (Translators Amalgamated Greek NT): "All words and meaning variants are tagged lexically (disambiguated Strong linked to LSJ)".
- **TBESH** (Translators Brief lexicon of Extended Strongs for Hebrew): "Abridged BDB linked to extended Strongs".
- **TBESG** (the same for Greek): "corrected Abbott-Smith when available".
- **TFLSJ**: "Full LSJ entries for all Bible words (NT, LXX, Apoc & variants)".
- **TIPNR**: "Every proper noun in the Bible ... separated into individual people & places & things".

**Three numbering systems** ([TBESG](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Lexicons/TBESG%20-%20Translators%20Brief%20lexicon%20of%20Extended%20Strongs%20for%20Greek%20-%20STEPBible.org%20CC%20BY.txt); [TBESH](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Lexicons/TBESH%20-%20Translators%20Brief%20lexicon%20of%20Extended%20Strongs%20for%20Hebrew%20-%20STEPBible.org%20CC%20BY.txt)):

- **eStrong** (extended Strong's) "conforms with the subdivisions of words in BDB ... This was done by OS (OpenScriptures.org)". It "adds about 800 words" in Hebrew, and numbers beyond 9000 for prefixes, suffixes and punctuation; in Greek it adds NT variants and LXX words (G6000 to G9999 and other ranges).
- **dStrong** (disambiguated Strong's) "has separate numbers when a name is used for different people or places, and when a word has significantly different sub-meanings". Herod, G2264, becomes G2264G, G2264H and G2264I, each with its references.
- **uStrong** (unified Strong's) links dStrong numbers "that can be regarded as a single word, such as Aramaic & Hebrew versions or different spellings ... and alternate names".

**Lexicon fields.** TBESH has the columns `eStrong#, dStrong, uStrong, Hebrew, Transliteration, Morph, Gloss, Meaning`. Its first record, H0001 אָב (*ʾāv*, "father"), has dStrong H0001G with a numbered outline ("1) father of an individual ... 3) head or founder of a household ... 5) originator or patron of a class, profession, or art ..."). H0001H and H0001I are marked "a Part of" personal names. The `Morph` field classifies names: "L=Location, P=Person, LG/PG=Gentilic, T=Title (i.e. any other capitalised nouns such as titles, months, gods, planets etc)". No other source read marks titles as a category. The Hebrew `Meaning` is "based on the Abridged BDB by Online Bible", "for guidance only", and "Alignment with dStrongs is not yet completed". The Greek meaning is "Abbott Smith ... with corrections and adapted by Tyndale Scholars", filled from the Middle Liddell where Abbott-Smith lacks an entry. The `Gloss` is "by Tyndale scholars".

**How occurrences are assigned.** In TAHOT each token carries its dStrong, and the "Expanded Strong tags" column gives "its sub-meaning after ' » ' where appropriate" ([TAHOT Genesis-Deuteronomy](https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Translators%20Amalgamated%20OT%2BNT/TAHOT%20Gen-Deu%20-%20Translators%20Amalgamated%20Hebrew%20OT%20-%20STEPBible.org%20CC%20BY.txt)). Genesis 1:1 shows `{H7225G=רֵאשִׁית=: beginning»first:1_beginning}` and `{H0776G=אֶ֫רֶץ=: country;_planet»land:2_country;_planet}`. Simple Strong's numbers carry instance markers ("_A") "to allow these to be upgraded to disambiguated tags"; the methodology document at TinyURL.com/UpgradingTags is not consulted.

**Reading or machine.** Instone-Brewer ([*HIPHIL Novum* 5.2 (2019)](https://tidsskrift.dk/hiphilnovum/article/download/142739/186441/311522)) says that "the words have to be tagged with their meaning according the context at every occurrence", that "A human can work out which meaning applies where, but creating rules to decide this is extremely difficult", and that this "entailed tagging 22% of the words in the OT with these sub-meanings, though only 3.3% of the NT" (page 121). He states the aim of the data work as "machine-based tagging, using humans as final correctors" (page 104); the article does not say how the sub-meaning tags themselves were assigned. The Open Scriptures mapping to BDB "was done very carefully and only a few adustments have been made" (page 115). The README states that the TIPNR descriptions were "created by Claude 3 AI" and that the planned TBCWG concept groups and distinctions were "created" and "described by Claude 3 AI". Neither is a sense assignment, but a reader of the data should know it.

**Expressions.** In TAHOT, "A '+' indicates the same tag also covers the next Hebrew word". The "Conjoin word" column is "Not yet implemented".

**Languages.** uStrong links Hebrew and Aramaic; eStrong extends Greek numbering to the LXX; the planned TAGOT will tag the LXX "to LSJ"; Hebrew names receive Greek numbers from G10000.

**Strengths.** Per-token sub-meaning tags for the commonest ambiguous words; one number per individual for names; backward compatibility with Strong's; links to BDB and LSJ; plain tab-separated files.

**Weaknesses.** Sub-meanings are tagged for a minority of words; the `Meaning` outlines are inherited from older abridged lexicons and not yet aligned with dStrong; the sense inventory follows BDB's gloss-based outline; how the sub-meaning tags were decided is not documented.

### 1.14 Strong's, and Bible Hub

**Strong's.** James Strong's *Exhaustive Concordance* (1890) is "an index of every word in the King James Version". It numbers 8,674 Hebrew and 5,624 Greek words; Greek 2717 and 3203 to 3302 are unassigned. "Not every distinct word is assigned a number, but rather only the root words": inflected forms of one verb share one number. Strong called his dictionaries "brief and simple", not meant to replace "a more copious and elaborate Lexicon" ([Wikipedia, Strong's Concordance](https://en.wikipedia.org/wiki/Strong%27s_Concordance)).

A Strong's number therefore identifies a lemma through an English translation; it is not a sense. Hegg: "Strong's 'Dictionary' is not actually a dictionary at all, and clearly not a Lexicon, but rather a listing of the words which the translators of the King James Version deemed appropriate"; and to find the same word in two verses "and presume that the meaning for that word is therefore the same in both verses" is a pitfall ([Hegg, TorahResource](https://torahresource.com/article/pitfalls-in-using-strongs-numbers/)). STEPBible's eStrong maps Strong's numbers to the entries of BDB, and its dStrong "differentiates distinct sub-meaning of words", while staying "backward compatible" with Strong's.

**Bible Hub.** The page Strong's Greek 3056 ([Bible Hub](https://biblehub.com/greek/3056.htm)) stacks independent sources on one Strong's number, in this order:

1. **Lexical Summary**: original word, part of speech, transliteration, pronunciation, phonetic spelling, King James Version (KJV) and New American Standard Bible (NASB) renderings, word origin, and four numbered senses with no references.
2. **Strong's Exhaustive Concordance**: a short gloss, a definition and the KJV renderings.
3. **HELPS Word-studies**: prose.
4. **NAS Exhaustive Concordance**: word origin, a definition, and NASB renderings with counts.
5. **Thayer's Greek Lexicon**: a deep outline ("I. As respects speech: 1. a word, yet not in the grammatical sense ... 2. what someone has said; a saying; a. universally:"), with verse references under each subsense. This is the only part of the page that places occurrences under senses.
6. **Topical Lexicon**: thematic prose with references.
7. **Forms and Transliterations**.
8. **Englishman's Concordance**: on this page, 25 occurrences under the heading "331 Occurrences", each with Greek and NASB and KJV renderings, and a link to the full list on a separate page. Neither list assigns senses.

Bible Hub thus shows senses and occurrences in separate sections, joined only inside Thayer's outline, a nineteenth-century work with gloss-based senses. Its strengths are that everything is in one place, with rendering statistics for the KJV and NASB. Its weaknesses are that it is keyed to lemma numbers, its sense lists come from sources that do not agree, and no occurrence in the full list is assigned to a sense.

---

## Part 2. Comparison

### 2.1 Table of shared attributes

For the printed lexicons the entries report what the named reviews and studies say; the books were not consulted.

| Work | Corpus | Top unit | Sense stated by | Sense hierarchy | Occurrences assigned to senses | Construction and collocation | Multi-word expressions | Figurative use | Cross-language link | Assignment made by |
|---|---|---|---|---|---|---|---|---|---|---|
| BDB | OT Hebrew, Aramaic | Root, then word, stem, sense | Gloss | Stem, then numbered sense | Many, by reference; "+" marks unlisted ones | Some (subjects and settings noted) | Quoted in sense; some get own sense | "fig." label within sense | Semitic cognates; Septuagint cited in textual notes | Editors' reading |
| HALOT | OT Hebrew, Aramaic | Word, alphabetical (de Blois) | Gloss (van der Merwe) | Lettered headings (Hess) | By reference; completeness not stated | Not reported | Glossed word by word (van den Heever) | "metaphorical" label without meaning | Cognates, Septuagint rendering (Hess) | Editors' reading |
| DCH | Hebrew Bible, Ben Sira, Qumran, inscriptions | Word, alphabetical | Gloss | Numbered; by frequency (de Regt via de Blois) | "In most cases" all references listed (de Blois) | Fullest: subjects, objects, nominal clauses | Within syntagmatic lists | Metaphorical senses listed (Lavrushko) | None (no cognates) | Editors' reading |
| SDBH | OT Hebrew, Aramaic | Lexical sense, then contextual gloss | Definition; glosses secondary | Lexical sense, then contextual gloss | Listed passages under sense and context | Treated as syntax, kept apart | As contextual gloss; frame judged best for idioms (van den Heever) | Contextual gloss with ">" extension | Sister Greek dictionary | Editors' reading |
| BDAG | NT, early Christian, wider Greek | Word | Extended definition (where given) plus gloss | Numbered, lettered | Complete for all but the commonest words (foreword) | Yes (case, object type) | Phrases within senses | "fig. ext. of 1" linked to base | Classical, Jewish, early Christian parallels; Septuagint usage noted | Editor's reading |
| Louw-Nida | NT | Meaning in a domain | Definition plus gloss | Domain, subdomain, entry | Usually one example only | Constructions not signalled (Poythress) | Idioms are own entries (Vorster) | Sometimes made separate senses (Poythress) | None | Editors' reading (examples only) |
| LSJ | All ancient Greek | Word | Translation (gloss) | Deep (A, 2, b ...) | Sample passages | Some | Quoted in senses | Within senses | None | Editors' reading |
| CGL | Homer to early 2nd century AD, Gospels and Acts | Word | Description plus bold translation | Flat list with summaries | None (authors and genres only) | Subjects and objects; case, voice, complementation weak (reviewers) | Within senses (reviewers' example) | Distinguished from meaning (reviewers) | None | Fresh reading of the passages |
| Muraoka | LXX | Word | Definition | Numbered | Claims all LXX instances | Morphology at head of verbs | Within senses | Within senses | Hebrew equivalents removed from this edition | Editor's reading |
| LEH | LXX | Word | Brief definition or gloss (Shaw) | Not reported | Not reported (review not consulted) | Not reported | Compounds listed under ἵημι (Shaw) | Not reported | Not reported | Editors' reading |
| Macula Hebrew | OT (Westminster Leningrad Codex) | Word token and morph | SDBH code; gloss; Clear sense number | Code-encoded | Every token | Syntax trees, roles, referents | No unit | No marker | Tentative, unchecked Septuagint alignment per token | SDBH: reading at source, transfer undocumented; Clear sense: automatic clustering, unchecked |
| Macula Greek | NT (Nestle 1904, SBLGNT) | Word token | Louw-Nida number(s) | Domain and entry | Every token; 2,396 SBLGNT tokens with several codes | Syntax trees, roles, referents | No unit | No marker | None | Not documented; Clear sense: automatic clustering |
| STEPBible | OT, NT; LXX planned | Token and morph with eStrong/dStrong | Gloss plus inherited outline (abridged BDB, Abbott-Smith) | Outline numbers; sub-meaning after » | 22% of OT and 3.3% of NT words carry a sub-meaning | Morphology only | "+" joins a tag to the next word | Inherited labels | uStrong links Hebrew and Aramaic; names across languages | Not documented per item; stated aim is machine tagging with human correction |
| Strong's / Bible Hub | KJV-based OT and NT | Lemma number | KJV renderings; Thayer outline | Thayer deep outline | Only inside Thayer; full list unassigned | None | None | Thayer labels | None | Thayer's reading; concordance mechanical |

### 2.2 What the comparison shows

1. **Every work distinguishes the lemma from the sense.** The works that make the meaning the primary unit (Louw-Nida, SDBH) also state senses by definition.
2. **The field has moved from gloss to definition.** BDB, HALOT, DCH and LSJ state senses by glosses (van der Merwe; de Blois); LEH's are brief (Shaw). BDAG (2000), Louw-Nida, the SDBH, Muraoka and CGL state them by definition or description. De Blois, citing Barr, explains the cost of glosses: they "are not themselves meanings". Poythress's survey of BDAG shows the cost of definitions written carelessly: vague, redundant, or confusing state and event.
3. **No printed lexicon is reported to assign every occurrence to one sense for the whole of Scripture.** DCH ("in most cases" all references), BDAG (all but the commonest words) and Muraoka (all LXX instances, with omissions found) come closest within their corpora. Louw-Nida, LSJ and CGL give examples or none.
4. **The digital datasets give a code to every token, but do not record who decided it, how, or with what certainty.** Macula leaves many tokens with two or more codes; its own sense numbers and its Septuagint alignment are automatic and never manually checked. STEPBible tags the commonest ambiguities and does not document the method per item.
5. **Expressions are the weakest point.** Among the works studied, only Louw-Nida gives idioms entries of their own (Vorster), and only van den Heever's study, using the SDBH frame, defines and classifies them systematically. The CGL reviewers find an idiom hard to locate. HALOT and BDB label idioms figurative without stating their meaning. The datasets have no unit for them, apart from STEPBible's "+".
6. **Meaning and reference are distinguished in theory, rarely in data.** Louw-Nida draws the distinction (Vorster). Macula records referents apart from senses. STEPBible separates individuals who share a name. Only STEPBible's "T = Title" class marks titles.
7. **Setting is distinct from sense.** Only the SDBH records the setting of a use (contextual domain) apart from the sense of the word.
8. **Cross-language links are thin and are made at different grains.** HALOT discusses the Septuagint rendering of a lemma; BDB cites the Septuagint in textual notes; Macula Hebrew aligns tokens to Septuagint tokens tentatively; STEPBible links Hebrew to Aramaic and names across languages. No work studied links a Hebrew sense to the Greek sense that renders it.

---

## Part 3. Consequences for the matrix: what the lexicon and the reading must record

Each requirement is traced to the evidence above. **[Firm]** means it follows directly from what the sources read show or state. **[Inference]** means it is a judgement from that evidence. After each requirement, a note says whether it changed in verification and why.

**R1. The sense, not the lemma, is the unit to which an occurrence is assigned. Each sense belongs to one lemma.** [Firm]
Every work studied separates lemma and sense. Strong's numbers and eStrongs identify lemmas, and treating them as meanings is the error Hegg describes (1.14). Louw-Nida and the SDBH make the meaning the unit (1.4, 1.7). The defect named in the earlier passes, all occurrences of a word lumped together, is the pattern of a concordance list keyed to a Strong's number.
*Unchanged.*

**R2. Each sense is stated by a definition: one sentence naming the class of thing, event, state or relation and what distinguishes it. Glosses are recorded separately as translation aids.** [Firm]
This is the practice of Louw-Nida, the SDBH, Muraoka and CGL, and of BDAG where the gloss alone is not enough (1.4-1.10). It is what the critics of BDB, HALOT and DCH ask for (van der Merwe; de Blois; Lavrushko, reporting Noonan, that full-sentence definitions are "now considered to align most closely with best practices").
*Changed in its evidence: Lee is removed (not consulted). The requirement stands on the other sources.*

**R3. A definition must be at least as specific as its glosses, must not turn an event into a state or the reverse, and must not merely repeat the gloss in other words.** [Firm]
Poythress's findings on BDAG (1.5) and Haines-Eitzen's "redundant and unnecessary" (1.5).
*Unchanged.*

**R4. Every occurrence in the 66 books is assigned to one sense of its lemma. Where the reader cannot decide, the record says so explicitly and lists the candidate senses. Undecided must never be hidden as a list of codes.** [Firm as to the gap; Inference as to the form]
No printed lexicon is reported to do this for the whole canon (2.2, point 3). The datasets leave tokens with several codes without saying whether these are alternatives or undecided (1.12).
*Unchanged.*

**R5. Each assignment records its provenance: read by a reader or proposed by machine; who or what made it; when; on what evidence. Machine proposals are kept apart from readings and never counted as readings.** [Firm]
The datasets mix reading, transfer and clustering without per-item documentation (1.12, 1.13). Macula's own documentation marks its sense numbers and Septuagint alignment as automatic and "never been manually checked". The brief forbids reaching judgements by script.
*Unchanged; strengthened by the Macula treebank documentation.*

**R6. The sense inventory of each word is derived from reading the passages, not copied from an existing lexicon. Existing lexicons are recorded as comparisons, with their sense numbers, so that each agreement and disagreement is visible.** [Firm]
CGL's stated method: each entry "written after a reading of the passages ... without reliance on information in existing dictionaries" (1.9). Poythress shows how wording taken over from Louw-Nida carried its confusion of metaphor and meaning into BDAG (1.5).
*Changed in its evidence: Lee's demonstration of copied glosses is removed (not consulted) and replaced by Poythress 2001.*

**R7. Record the setting of a use separately from the sense of the word.** [Firm as to the distinction; Inference as to its use in the matrix]
The SDBH distinction between lexical and contextual domain (1.4), which de Blois takes from Louw, shows one sense occurring in many settings. Lumping settings into senses multiplies senses; ignoring them loses what the reading needs.
*Unchanged, except that the distinction is now credited to Louw (1991) through de Blois.*

**R8. Record the referent, the person or thing a word points to in a passage, separately from the word's sense.** [Firm]
Vorster: "There is a tremendous difference between what a word means and what it refers to" (1.7). Macula records referents separately (1.12). STEPBible distinguishes individuals who share one name (1.13).
*Unchanged.*

**R9. Multi-word expressions, idioms, fixed phrases and titles are units of their own. Each has its own sense, definition and occurrence list, and is linked to its component words. The component words in such an occurrence are not also assigned their independent senses as if the expression were their sum.** [Firm]
This is the brief's own principle. Van den Heever's definition of an idiom as a meaning that extends the combined meanings of its parts, and his criticism of HALOT and BDB (1.2, 1.4). Louw-Nida's idiom entries (1.7). The CGL reviewers' difficulty in finding an idiom (1.9). No dataset has such a unit (2.2, point 5).
*Unchanged in substance; the CGL evidence is restated as the reviewers' single example, not a general rule.*

**R10. Figurative and extended uses are recorded as such and linked to the sense they extend. A new sense is set up only when the extended use has become a meaning of its own, and the record states which it is.** [Firm as to linking; Inference as to the test]
BDAG's "fig. ext. of 1" (1.5). Poythress on Louw-Nida generating senses from metaphors (1.7). The CGL reviewers on meaning and metaphor (1.9). Van den Heever's idioms as "semantic extension" (1.4).
*Unchanged; the "false dichotomy" remark is now correctly attributed to BDAG's definition, which does not affect the requirement.*

**R11. Each sense carries its construction profile: the grammatical frames it occurs in (stem, voice, case of complement, preposition, subject and object types), with the occurrences that show each. The profile is recorded apart from the definition.** [Firm]
DCH's syntagmatic analysis (1.3). BDAG separating senses by construction (1.5). Poythress on Louw-Nida's failure to signal construction (1.7). The CGL reviewers (1.9). De Blois's warning that syntactic and semantic information must not be mixed (1.4), and his and van der Merwe's criticism of DCH's undigested lists (1.3).
*Changed: the last sentence is added, because de Blois, read in full, holds that syntagmatic data is syntax and misleads when mixed with meaning.*

**R12. Senses are arranged in a stated hierarchy (sense, sub-sense), and the ordering principle is stated for each entry.** [Firm as to hierarchy; Inference as to stating the principle]
The CGL reviewers criticise its flat list (1.9). The works order senses differently: Louw-Nida with the unmarked meaning first, DCH by frequency (de Regt, reported by de Blois), CGL by development of meaning, BDB by stem.
*Unchanged.*

**R13. Senses are recorded per corpus and per language, with counts: which senses occur in OT Hebrew, in Biblical Aramaic, in the LXX and in the NT.** [Firm as to need; Inference as to form]
The works divide by corpus (BDB and HALOT for the OT; Muraoka and LEH for the LXX; BDAG and Louw-Nida for the NT). LEH counts by section of the corpus (Shaw, 1.11). DCH counts by corpus (de Blois, 1.3). Poythress faults Louw-Nida's NT-only base (1.7).
*Changed in its evidence: the LEH point now rests on Shaw, Taylor not being consulted; DCH's counts are added from de Blois.*

**R14. Cross-language correspondence is recorded at the level of the occurrence and the sense, not only the lemma. For an LXX or NT passage that renders or cites a Hebrew passage, the Hebrew sense and the Greek sense are linked.** [Inference]
Macula Hebrew aligns tokens to Septuagint tokens, tentatively and without manual checking (1.12). HALOT discusses the Septuagint rendering of a lemma (1.2). No work links senses (2.2, point 8). The matrix's purpose, Scripture read as one whole, requires the finer link.
*Unchanged as a requirement; the Macula evidence is restated, and it adds that any imported alignment is a machine proposal under R5.*

**R15. Proper names are resolved to individuals: one identifier per person, place or thing, with all name forms and all occurrences. Titles are marked as a category of their own.** [Firm]
STEPBible's dStrong, uStrong and TIPNR, and its "T = Title" class (1.13).
*Unchanged.*

**R16. Lemma identifiers remain compatible with Strong's, extended Strong's and the Macula and STEPBible token identifiers, so that the matrix can be checked against them. Such identifiers are never used as sense identifiers.** [Firm]
eStrong, dStrong and uStrong are designed for backward compatibility (1.13). Macula carries `strongnumberx` (1.12).
*Unchanged.*

**R17. Semantic domain classification, if used, is a secondary index over senses. It never replaces the definition, and it is not built on theological categories.** [Firm as to criticism; Inference as to its place]
Vorster: the domains were "created rather than discovered", and some definitions "display the convictions and beliefs of the compilers" (1.7). Poythress on the index stripping out context (1.7). De Blois on domains that mix classes and hide a word's shared meaning (1.7).
*Changed in its evidence: Swanson's theological domains and the semdom note are removed (not consulted). The clause "not built on theological categories" now rests on Vorster alone.*

**R18. Encyclopaedic and cultural information needed to understand a sense (customs, objects, institutions) is recorded with the sense, distinct from the definition.** [Inference]
Vorster questions the exclusion of encyclopaedic knowledge from Louw-Nida's analysis (1.7). Poythress finds BDAG's extended definitions most useful where "the underlying custom may not be familiar to modern readers" (1.5). De Blois, citing Louw, warns that encyclopaedic description does not by itself explain a word's meaning (section 1.3), which is why it is kept distinct from the definition.
*Unchanged in substance; de Blois's caution is added as the reason for keeping the two apart.*

**R19. Every change to a sense inventory or to an assignment is kept as a version, with the earlier state preserved.** [Inference]
Lexicons have been revised over generations: BDB from Gesenius, BDAG from Bauer, LSJ with supplements never merged in. Poythress could trace where BDAG's new wording came from only by comparing it with the earlier English and German editions and with Louw-Nida (1.5). The project owner has asked for logs of iterations; the same discipline applied to the lexicon allows over-corrections to be found and reversed case by case.
*Changed in its evidence: Lee is removed (not consulted) and replaced by Poythress's comparison of editions.*

**Summary of changes to Part 3.** No requirement was withdrawn. R11 gains a condition (construction data kept apart from the definition). R2, R6, R13, R17 and R19 keep their wording but rest on changed evidence, because Lee, Swanson, Taylor and the semdom note are not consulted. R7, R9, R10, R14 and R18 are reworded in their evidence only.

---

## Sources

**Read in full from the shared library:** Wikipedia (Brown-Driver-Briggs; A Greek-English Lexicon; Strong's Concordance); the Open Scriptures BDB XML; the Perseus LSJ XML (part 2); de Blois, "Towards a New Dictionary of Biblical Hebrew Based on Semantic Domains"; van der Merwe 2006 (page 85, the part available at the cited address); Hess, review of HALOT; Lavrushko 2025; van den Heever 2013 (the parts cited); the AWOL index record for the SDBH; Alfredo 2012; Robie 2022; Haines-Eitzen, review of BDAG; Poythress 2001 and 2002 (journal copies); Vorster 1991 (journal copy); Huitink and Nijk, review of CGL; the CGL project introduction; Shaw, review of Muraoka; the Macula Hebrew and Macula Greek readme, licence, word-sense and treebank documentation files and data files; the Text-Fabric feature pages `domain` and `ln`; the STEPBible README, TBESH, TBESG and TAHOT files; Instone-Brewer 2019; Hegg, "Pitfalls in Using Strong's Numbers"; Bible Hub, Strong's Greek 3056.

**Not consulted:** HALOT, DCH, BDAG, Louw-Nida, Muraoka, LEH and CGL themselves (copyrighted; not owned); Lee 2003 and Taylor's review of it; Lee's 2004 chapter; the 1996 review of DCH; Taylor's review of LEH; Swanson 1998; the semdom.org note; the STEPBible "UpgradingTags" document; Nida, Louw and Smith 1977; Noonan 2020; the SDBH online dictionary.

---

I prayed before beginning and again at the close, with thanksgiving, that this work be guided by the Holy Spirit, be done correctly and without error, and introduce no error into His word.
