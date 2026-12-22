# R3. Titles, names and concepts: how existing works group meaning above the word, and how they keep a word apart from a concept

Pass 3, phase 1 research report. Prepared under the common brief (`BRIEF-common.md`).

## Scope and method

This report studies how reference works and digital resources record units of meaning that are larger than, or different from, a single word: concepts, titles and designations, and named persons, places and groups. For each work it asks what a concept entry (or name entry) is, how it is bounded, how it gathers passages that use different words for the same thing, and how it guards against reading a concept into a word.

Every claim about a source is linked to a page that was opened during this research. Where a page could not be opened, or did not show what was sought, the report says so. The report does not interpret any passage of Scripture. Where an entry's structure is shown, the example is the one the source itself uses.

A practical limit must be stated at the outset. The full text of most printed dictionaries studied here (the Theological Dictionary of the New Testament, the Theological Dictionary of the Old Testament, the two New International Dictionaries, Louw-Nida, the Dictionary of Jesus and the Gospels) is not freely available online. Their structure is therefore described from publishers' descriptions, published reviews, and the editors' own published statements. The digital datasets (STEPBible, Theographic, Macula) were read directly from their own data and documentation. Late in the work the shared web-fetch allowance for the session ran out, so a few further pages (an InterVarsity Press sample with a "How to Use This Dictionary" section, the Macula documentation folder, the STEPBible "Proper Nouns" folder listing) could not be opened. Those gaps are named where they matter.

Abbreviations used throughout, spelled out here once:

- TDNT: Theological Dictionary of the New Testament (German original: Theologisches Wörterbuch zum Neuen Testament, TWNT), edited by Gerhard Kittel and Gerhard Friedrich.
- TDOT: Theological Dictionary of the Old Testament (German original: Theologisches Wörterbuch zum Alten Testament), edited by G. Johannes Botterweck, Helmer Ringgren and Heinz-Josef Fabry.
- NIDOTTE: New International Dictionary of Old Testament Theology and Exegesis, edited by Willem A. VanGemeren.
- NIDNTT: New International Dictionary of New Testament Theology, edited by Colin Brown (first form).
- NIDNTTE: New International Dictionary of New Testament Theology and Exegesis, the revision edited by Moisés Silva.
- DJG: Dictionary of Jesus and the Gospels (InterVarsity Press, IVP).
- LXX: the Septuagint, the Greek translation of the Old Testament.
- ANE: ancient Near East.
- TIPNR: Translators Individualised Proper Names with all References (STEPBible).
- TSV: tab-separated values (a plain-text table format).

---

## Part 1. The works and resources studied

### 1.1 The theoretical frame: James Barr, The Semantics of Biblical Language (1961)

**What it is.** James Barr's first book, published by Oxford University Press in 1961. The British Academy memoir of Barr by Ernest Nicholson and John Barton (Proceedings of the British Academy 153, 2008) calls it a "landmark" in twentieth-century biblical studies ([British Academy memoir, PDF](https://www.thebritishacademy.ac.uk/documents/1676/153p025.pdf)).

**What it argued.** According to the memoir, the book targeted the Biblical Theology Movement, which held that a distinctive "Hebrew world view" was encoded in the Hebrew language. Barr argued that Hebrew worked as a communication system like any other language, that the meaning of a word is set mainly by its context and by its contrast with other words, and that etymology shows a word's history but does not reveal its meaning in a given context. The memoir records that Barr regarded reading biblical thought off individual words in the lexicon as "a deeply flawed procedure", and that after the book, word studies "greatly waned". Barr himself said he had "assumed normal exegetical procedure" and wanted "a correction of aberrations", not a new method ([British Academy memoir](https://www.thebritishacademy.ac.uk/documents/1676/153p025.pdf)).

**The three errors named in the task.** The secondary literature consulted describes Barr's critique in these terms:

1. **The confusion of word and concept.** Barr charged that TDNT presented itself as a dictionary of words but was in fact discussing concepts. Christoph Heilig summarises Barr's accusation that Kittel's editors confused levels, so that "they were actually discussing concepts" ([Heilig, University of Zurich blog](https://www.uzh.ch/blog/theologie-nt/?p=667); the same essay at [Logos, "Lexical Semantics and Lexicography", 2 May 2020](https://www.logos.com/grow/lexical-semantics-and-lexicography/)). Michael Aubrey, citing Silva, puts the charge as TDNT treating conceptual history "in the form of a word dictionary", and draws the consequence that a study of "reconciliation" must look beyond the word *apokatallassō* (ἀποκαταλλάσσω, "reconcile"), because "Concepts are much larger than words" ([Aubrey, Koine-Greek blog, 17 May 2017](https://koine-greek.com/2017/05/17/the-historical-context-of-theological-lexicons-and-james-barr/)).
2. **Illegitimate totality transfer.** Reading into one occurrence of a word the whole range of what the word, or the concept it is associated with, can carry elsewhere. Aubrey describes it as assuming that every associative meaning of a word is always present wherever the word appears, and illustrates it with *huiothesia* (υἱοθεσία, "adoption"), where Jewish and Graeco-Roman associations are both plausible but distinct ([Aubrey](https://koine-greek.com/2017/05/17/the-historical-context-of-theological-lexicons-and-james-barr/)). Heilig's example is reading the full content of the phrase *hē agapē tou theou* (ἡ ἀγάπη τοῦ θεοῦ, "the love of God") into every occurrence of the word *agapē* ("love") ([Heilig](https://www.uzh.ch/blog/theologie-nt/?p=667)). Peter Leithart, discussing Barr's treatment of *ekklēsia* (ἐκκλησία, "assembly, church"), states the boundary precisely: "Totality transfer is a fallacy about word usage, not about concepts." A concept may be as large as the evidence allows; "just don't try to stuff it into the small space occupied by the word in a particular passage" ([Leithart, First Things, 19 July 2008](https://firstthings.com/?p=34237)).
3. **The root fallacy (etymologising).** Treating a word's origin or root as its meaning. The memoir records Barr's position that etymology does not reveal contextual meaning and that "words have not only an origin but also a history" ([British Academy memoir](https://www.thebritishacademy.ac.uk/documents/1676/153p025.pdf)). D. A. Carson's later formulation is given in 1.3 below.

Paul Himes adds a point from Barr that bears directly on concept entries: "It is the sentence … which is the linguistic bearer of the usual theological statement", and the newness of early Christian thought came from "new combinations of words", not new vocabulary. Himes notes that Barr "may have somewhat overstated his case" ([Himes, Logos, 10 March 2017](https://www.logos.com/grow/the-meaning-of-words-part-1-words-concepts/)).

**The structure Barr's critique implies.** Barr did not build a reference work. What his critique implies for one is a separation of three levels: the word (a form with a range of senses), the sense of the word in a given occurrence, and the concept (an idea that can be expressed by many words, or by none). Heilig makes this explicit with the semiotic triangle of word, concept and referent, and calls confusing the levels "a fundamental category mistake" ([Heilig](https://www.uzh.ch/blog/theologie-nt/?p=667)).

**Strengths.** Barr's critique is the reason modern lexicography of the Bible separates word studies from concept studies at all. It supplies named, testable errors.

**Weaknesses and later criticism.** Aubrey and Heilig, drawing on cognitive linguistics, argue that Barr's structuralism made words and concepts "dramatically different", when in fact words "have a nontrivial relationship with the external world and human knowledge" ([Heilig](https://www.uzh.ch/blog/theologie-nt/?p=667); [Aubrey](https://koine-greek.com/2017/05/17/the-historical-context-of-theological-lexicons-and-james-barr/)). Heilig suggests TDNT may have been less confused than its critics claimed: "it is entirely possible that the accusation itself was a result of the great theoretical and methodological chasm..." ([Heilig](https://www.uzh.ch/blog/theologie-nt/?p=667)). The correction, then, is not that a word has no relation to a concept, but that the relation must be shown in each occurrence, not assumed.

### 1.2 Moisés Silva, Biblical Words and Their Meaning (1983; revised 1994)

**What it is.** An introduction to lexical semantics for students of the Bible ([Google Books record](https://books.google.com/books/about/Biblical_Words_and_Their_Meaning.html?id=lulsBdkfoLUC); [review by Isaac Cherney, Wisconsin Lutheran Seminary](https://www.wisluthsem.org/biblical-words-and-their-meaning/)).

**Organisation.** According to the review, the book has two parts. Part 1, historical semantics (diachrony), covers etymology, semantic change and the Septuagint. Part 2, descriptive semantics (synchrony), covers sense, reference, sense relations, synonymy and context. Synchrony predominates ([Cherney review](https://www.wisluthsem.org/biblical-words-and-their-meaning/)).

**On word and concept.** The review reports Silva's criticism of TDNT: "it confuses the history of Greek words with the history of Greek ideas." On etymology, "etymology can prove very misleading for exegetical purposes", and it helps only when a writer was aware of the etymology ([Cherney review](https://www.wisluthsem.org/biblical-words-and-their-meaning/)).

**Relevance.** Silva's distinction between sense (what a word means within the language system) and reference (what it points to in a given use) is the basis on which a matrix can separate a word's sense from the person, thing or idea it designates. Silva later applied his own critique when revising NIDNTT (see 1.6). The full text of the book was not available online; the summary above rests on the review.

### 1.3 D. A. Carson, Exegetical Fallacies (1984; second edition 1996)

**What it is.** A handbook of errors in exegesis. Paul Ferris's Bethel Seminary guide notes that Carson devotes about a third of the book to word-study errors and lists sixteen ([Ferris, "Guide to Word Studies", PDF](https://people.bethel.edu/~pferris/otcommon/Hebrew/hebrew-guides/HEBSTGD001.pdf)).

**The sixteen word-study fallacies**, as listed in a summary of the chapter ([summary of Exegetical Fallacies, chapter 1](https://sites.google.com/site/anvilsoup/writings/exegetical-fallacies-by-d-a-carson)), with the examples the summary gives:

1. Root fallacy: assuming a word's meaning follows from its root. Example: *apostolos* (ἀπόστολος, "apostle") is not merely "one who is sent" because its root is *apostellō* ("send").
2. Semantic anachronism: reading a later meaning back into an earlier text. Example: English "dynamite" from *dunamis* (δύναμις, "power").
3. Semantic obsolescence: reading an earlier, discontinued meaning into a later text. Example: *martus* (μάρτυς) meant "witness" before "martyr".
4. Appeal to unknown or unlikely meanings.
5. Careless appeal to background material.
6. Verbal parallelomania: treating verbal parallels as proof of conceptual dependence.
7. Linkage of language and mentality.
8. False assumptions about technical meaning: assuming a word always carries one fixed technical sense.
9. Problems with synonyms and componential analysis.
10. Selective and prejudicial use of evidence.
11. Unwarranted semantic disjunctions and restrictions.
12. Unwarranted restriction of the semantic field.
13. Unwarranted expansion of the semantic field.
14. Problems surrounding the Semitic background of the Greek New Testament.
15. Neglect of distinguishing peculiarities of a corpus: assuming all New Testament writers use a word the same way.
16. Unwarranted linking of sense and reference.

Brian Vickers's review gives Carson's definition of illegitimate totality transfer as "the error of loading multiple possible meanings of a word into a single use of that word", and his root-fallacy examples *hupēretēs* (ὑπηρέτης, "servant") and *ekklēsia* as "the called-out ones" ([Vickers, 9Marks, 27 June 2023](https://www.9marks.org/review/book-review-exegetical-fallacies-by-d-a-carson/)).

**Relevance to concepts and titles.** Several of these fallacies bear directly on concept and title entries. Fallacy 8 warns against treating a word as a fixed technical term. Fallacy 13 warns against expanding a word's field to cover a whole concept. Fallacy 15 requires that usage be recorded by author and corpus, not pooled. Fallacy 16 warns against treating sense and reference as one thing, which is the distinction between what a title means and whom it designates.

### 1.4 Theological Dictionary of the New Testament (Kittel, Friedrich; English translation by Geoffrey Bromiley)

**What it is.** A ten-volume dictionary of extended articles on New Testament Greek words judged theologically significant, begun in German by Gerhard Kittel and continued by Gerhard Friedrich. Geoffrey Bromiley translated it for Eerdmans from 1964, and made the one-volume abridgment ("Little Kittel") in 1985 ([Learn of Christ resource review](https://learnofchrist.com/resources/tdnt); [Columbia International University library guide](https://lib.ciu.edu/node/2191)).

**Unit of meaning.** The headword is a Greek word, and each article traces it through stages: "Classical Greek, the Septuagint, Hellenistic Judaism, and the New Testament", and then reflects on the theology the word carries ([Learn of Christ](https://learnofchrist.com/resources/tdnt)). The unit is formally a word, but the content is, by its critics' account, a concept (see 1.1).

**How a concept is bounded.** Implicitly, by the headword. The article's boundary is the word and its history; the theological reflection at the end is where conceptual content enters.

**How it gathers different words for the same thing.** The page consulted does not describe TDNT's handling of synonyms or its grouping of cognates, so this report makes no claim about it.

**Guards against reading a concept into a word.** None structurally. This is the substance of Barr's charge that TDNT discussed concepts under the form of a word dictionary, and of the totality-transfer charge that it invited readers to load a word's history into each occurrence ([Learn of Christ](https://learnofchrist.com/resources/tdnt); [Heilig](https://www.uzh.ch/blog/theologie-nt/?p=667); [Aubrey](https://koine-greek.com/2017/05/17/the-historical-context-of-theological-lexicons-and-james-barr/)).

**Strengths.** Breadth of background across Greek, Septuagint, Jewish and New Testament usage in one place. Aubrey places TDNT in the nineteenth-century tradition of historical philology, which sought to capture the social, cultural and theological information attached to words, and judges that it overreached by making theological claims about words themselves ([Aubrey](https://koine-greek.com/2017/05/17/the-historical-context-of-theological-lexicons-and-james-barr/)).

**Weaknesses.** Word and concept fused; occurrence-level meaning not separated from the word's whole history; mid-twentieth-century scholarship ([Learn of Christ](https://learnofchrist.com/resources/tdnt)). Silva, reviewing NIDNTT in 1981, judged that Barr's "most fundamental criticism of TDNT" had "not been satisfactorily answered" (as reported by [Naselli, Themelios 40.1](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/)).

### 1.5 Theological Dictionary of the Old Testament (Botterweck, Ringgren, Fabry)

**What it is.** The English translation of the German Theologisches Wörterbuch zum Alten Testament, published by Eerdmans in many volumes. William Tooman's review of volume 11 (Hebrew Studies 44, 2003) is the principal source here ([Tooman review, Project MUSE PDF](https://muse.jhu.edu/journals/hebrew_studies/v044/44.tooman.pdf)).

**Unit of meaning and entry structure.** The headword is a Hebrew word. Tooman reports that most articles follow a basic outline: "Etymology, Occurrence, Meaning"; "Ancient Near East"; "Old Testament Usage"; and "Extrabiblical Usage" (usually including the LXX). Articles typically cover Semitic cognates, frequency and distribution, usage in the Hebrew Bible and the Dead Sea Scrolls, and difficult passages, with excursuses on ANE customs and occasional distribution tables. The editors let contributors organise articles as they wished ([Tooman](https://muse.jhu.edu/journals/hebrew_studies/v044/44.tooman.pdf)).

**How a concept is bounded.** By the headword, as in TDNT. Tooman observes that the editors "nowhere explain the criteria" for which terms are included, that contributors decided for themselves what theological weight a term carries, and that there is "no straightforward alignment" between words and theological concepts ([Tooman](https://muse.jhu.edu/journals/hebrew_studies/v044/44.tooman.pdf)).

**Guards against reading a concept into a word.** The separation of etymology, ANE background and Old Testament usage into distinct sections at least keeps origin apart from use. There is no structural separation of a word's senses from the concept discussed.

**Strengths.** Tooman judges TDOT "unsurpassed" as a source of contextual and etymological information.

**Weaknesses.** Barr in 1974 called TDOT "an encyclopedic dictionary, which happens to make theological comments with varying degrees of plausibility" (Interpretation 30, quoted by [Tooman](https://muse.jhu.edu/journals/hebrew_studies/v044/44.tooman.pdf)). Inclusion criteria are not stated.

### 1.6 New International Dictionary of New Testament Theology (Brown) and its revision, NIDNTTE (Silva, 2014)

**What it is.** NIDNTT was, according to the publisher's description, a basic enlargement of the German Theologisches Begriffslexikon zum Neuen Testament ("theological concept-lexicon of the New Testament") ([Logos product page](https://www.logos.com/product/129798)). Heilig notes that the German work was "mistaken even by the editors of the English translation to be a concept-lexicon" ([Heilig, Logos](https://www.logos.com/grow/lexical-semantics-and-lexicography/)). Silva's revision, NIDNTTE, has nearly 800 entries covering over 3,000 Greek words in five volumes ([Naselli review](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/)).

**The change of unit: from concept heading to word.** This is the single most instructive case in this report, because the editor reversed a concept-based arrangement on semantic grounds. Silva writes that the original grouping by concept was meant to improve on TDNT, but that the concepts were "merely German/English headings, not true semantic fields", producing "largely a physical, not a semantic, grouping of the words discussed", and that it was "an inconvenience in locating the discussion of that word". The revision therefore "reverts to an alphabetical organization" ([Silva's note, Logos](https://www.logos.com/grow/moises-silva-writes-a-personal-note-about-the-new-international-dictionary-of-new-testament-theology-and-exegesis/)).

**How concepts are kept.** Concepts are moved out of the article headings into a separate apparatus:

- A "comprehensive List of Concepts" precedes the body. Under each concept it lists Greek terms with brief English glosses, linked to the articles where they are treated. Silva calls it "a modest catalog of semantic fields", with "no pretensions that it is a scientific arrangement", contrasts it with Louw-Nida, and says it can serve "as a partial English-Greek dictionary of NT terms".
- Each article lists its New Testament cognates and their concept or concepts, linked back to the List of Concepts ([Silva's note](https://www.logos.com/grow/moises-silva-writes-a-personal-note-about-the-new-international-dictionary-of-new-testament-theology-and-exegesis/)).

**Entry structure.** Each article has four parts: General Greek Literature; Jewish Literature (Hebrew Old Testament, LXX, Pseudepigrapha, Philo, Josephus, Qumran, rabbinic writings); New Testament; bibliography ([Naselli review](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/)).

**Guards against reading a concept into a word.** Silva states the principle: "the point, then, is not necessarily that the word in question has acquired its own theological significance", but that there is value in seeing how a word functions in theological contexts; while "avoiding an artificial separation between linguistic and conceptual data", the revision distinguishes the two "as carefully as is feasible" ([Silva's note](https://www.logos.com/grow/moises-silva-writes-a-personal-note-about-the-new-international-dictionary-of-new-testament-theology-and-exegesis/)). Naselli draws attention to the introduction's caution that "Prior meanings, if different from contemporary usage, are irrelevant" unless speaker or hearer would know them ([Naselli](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/)). The structural guard is that the word article and the concept list are two different objects joined by links, not one object.

**Strengths.** A clean separation of the word unit from the concept unit, with many-to-many links between them; consistent four-part articles; use of Louw-Nida and BDAG (Bauer-Danker-Arndt-Gingrich lexicon) ([Naselli](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/)).

**Weaknesses.** The concept list is admittedly unscientific. Naselli does not claim the revision resolves Barr's fundamental criticism. Occurrence-level assignment of senses is not the purpose of the work.

### 1.7 New International Dictionary of Old Testament Theology and Exegesis (VanGemeren, 1997)

**What it is.** Five volumes in two main parts ([Accordance product description](https://www.accordancebible.com/?p=382); [Logos product page](https://www.logos.com/product/129798)):

- A Guide to Old Testament Theology and Exegesis: "ten essays" on hermeneutics and the use of the material.
- A lexicon of Hebrew words in Hebrew alphabetical order, each with a Goodrick-Kohlenberger number for use with Strong's numbering. Entries explain "the relationship of each word in different contexts and languages", including alternative words and "the particulars of their semantic domain", and end with a bibliography ([Accordance](https://www.accordancebible.com/?p=382)).
- A Topical Dictionary (beginning in volume 4): articles on the theology of each Old Testament book, and on "biblical concepts, people, places, events, and literary pieces", cross-referenced to the Hebrew lexicon ([Accordance](https://www.accordancebible.com/?p=382)).
- Indexes in volume 5: a Hebrew index, a subject index, and an index of semantic fields ([Logos](https://www.logos.com/product/129798)).

**Unit of meaning.** Two units in two separate sections: the Hebrew word (lexical article) and the topic (topical article: concept, person, place, event, literary piece, book). They are joined by cross-reference and by the semantic-field index.

**How a concept gathers different words.** Through the topical articles, which are cross-referenced to the Hebrew words, and through the semantic-field index, which groups words. The lexical articles themselves name "alternative words", that is, near-synonyms ([Accordance](https://www.accordancebible.com/?p=382)).

**Guards.** The physical separation of word article from concept article. The pages consulted do not show how individual occurrences are assigned.

**Strengths.** Of the works studied, NIDOTTE is the clearest printed example of two distinct units, word and topic, held in separate sections and joined by indexes. It also gives persons, places and events their own topical entries, separate from the words that name them.

**Weaknesses.** No published criticism specific to NIDOTTE's arrangement was opened in this research. The general criticisms of theological word dictionaries (1.1) apply to its lexical articles.

### 1.8 Titles and designations as units

#### 1.8.1 Christological titles: the "titles" approach and its critics

The twentieth-century study of New Testament Christology was organised largely by titles (for example Ferdinand Hahn's The Titles of Jesus in Christology, English translation 1969; [publisher's page, James Clarke](https://www.jamesclarke.co/product/titles-of-jesus-in-christology-the-their-history-in-early-christianity/)). Each title was treated as a unit with its own history of meaning.

The published criticism is directly relevant to the matrix. Kendall A. Davis, "The Value of Christological Titles, in Conversation with Leander Keck" (New Testament Studies 70.3, 2024), reports that Keck criticised the "tyranny of titles" and "rightly criticised early- to mid-twentieth approaches to titles for Jesus". Davis locates the problem in "the conflation of titles and concepts", and proposes reading titles "as literary strategies of characterisation". Two of her six principles: titles are meaningful "not because they refer to particular ideas but because of their relationship with biblical texts", and "what a title does is more important than what a title means" ([Davis, NTS abstract, PDF](https://cambridge.org/core/services/aop-cambridge-core/content/view/0702A21419AC13A39B3634AEC6051628/S0028688523000486a.pdf/the-value-of-christological-titles-in-conversation-with-leander-keck.pdf)). Only the abstract was available.

**What this means for unit design.** The criticism repeats Barr's at a higher level. A title is a unit distinct from the words that form it, but it is also distinct from the concept it is associated with. A title-entry that is a fixed bundle of ideas invites the same totality transfer that a word-entry does. Davis's alternative grounds the title's meaning in the texts where it is used and in what it does there.

#### 1.8.2 Divine names and titles

Daniel J. Ebert's essay "The Names of God" (The Gospel Coalition) groups the designations of God loosely, without a formal taxonomy, under a definition that names "appellations, titles, and metaphors". Within the essay: the personal name (YHWH, called "his personal name" and the "covenant name"); generic terms ("El, Eloah, and... Elohim" as "the basic Hebrew words for deity"); compound forms ("many compound forms of Yahweh", "El with its compound forms"); and titles ("King, Creator, Father, Holy One, Redeemer, and Rock"). Compound designations are treated both as units with their own history (the essay's example: "Lord of Hosts", with its Greek rendering "Lord Almighty", *Kyrios Pantokratōr*, Κύριος Παντοκράτωρ) and as analysable where a component clarifies meaning (the essay explains that "The term 'hosts' refers to God's armies") ([Ebert, "The Names of God"](https://www.thegospelcoalition.org/essay/the-names-of-god/)).

**What this means for unit design.** The source itself shows the three-way distinction the matrix needs: a proper name (which designates and does not define), a common noun used of God (which has a general sense), and a fixed multi-word designation (which has its own history and its own cross-language rendering). It also shows that the fixed designation's Greek rendering is recorded at the level of the whole designation, not word by word.

A specialised monograph on divine names, Tryggve Mettinger's In Search of God: The Meaning and Message of the Everlasting Names (Fortress, 1988), was located in catalogues ([Texas A&M catalogue record](https://libcat.library.tamu.edu/Record/in00001260580)) but no description of its method could be opened, so no claim is made about it.

### 1.9 Dictionary of Jesus and the Gospels (IVP, second edition 2013)

**What it is.** A one-volume dictionary of about 175 articles by about 128 contributors, edited by Joel B. Green, Jeannine K. Brown and Nicholas Perrin; over ninety per cent of the articles were rewritten from the 1992 first edition ([IVP Academic product page](https://academic.ivpress.com/dictionary-of-jesus-and-the-gospels); [Logos product page](https://www.logos.com/product/45896); [Yarbrough review, Themelios](https://thegospelcoalition.org/themelios/review/dictionary-of-jesus-and-the-gospels)).

**Unit of meaning.** The article, alphabetically arranged, on a term, person, place or concept. Library Journal describes it as covering "terms, people, places, and concepts"; its example, the article "Apostle", covers the term's meanings, its New Testament use, and descriptions of the disciples ([Library Journal](https://libraryjournal.com/review/dictionary-of-jesus-and-the-gospels)). Articles also cover each Gospel, major themes, key episodes, background topics and methods ([IVP Academic](https://academic.ivpress.com/dictionary-of-jesus-and-the-gospels)).

**How a concept is bounded and gathered.** By the article's own scope as set by its author. Articles have a summary paragraph and subsections, and end with a bibliography ([Library Journal](https://libraryjournal.com/review/dictionary-of-jesus-and-the-gospels); [Logos](https://www.logos.com/product/45896)). Cross-references appear inline (a preview showed parenthetical "see Kingdom of God" and "see Son of Man": [Biblia preview](https://biblia.com/books/djg/offset/4390967)). Back matter has a Scripture Index, Subject Index and Articles Index ([IVP Academic](https://academic.ivpress.com/dictionary-of-jesus-and-the-gospels)).

**Guards against reading a concept into a word.** The headword is an English topic, not a Greek word, so the article does not pretend to be a word study. Within articles, the treatment of the term is a separate part from the treatment of the thing (as in the "Apostle" example). The "How to Use This Dictionary" section could not be opened, so its stated conventions are not reported.

**Strengths.** Concept and title articles are openly concept articles; they can gather episodes and passages where no single word occurs. Expert authorship.

**Weaknesses.** Bounding depends on each author; there is no occurrence-level apparatus; the review notes gaps in coverage ([Yarbrough](https://thegospelcoalition.org/themelios/review/dictionary-of-jesus-and-the-gospels)).

### 1.10 Nave's Topical Bible (Orville J. Nave, 1896–1897)

**What it is.** A topical concordance of over 20,000 topics with over 100,000 Scripture citations, the same citation often appearing under several headings; based on the King James Version and the Revised Version; the preface states Nave's aim to "note and classify everything found in the Scriptures" ([Wikipedia](https://en.wikipedia.org/wiki/Nave%27s_Topical_Bible); [Christian Classics Ethereal Library catalogue](https://ccel.org/ccel/nave/bible)). Headings range "from the broad (concepts like salvation or repentance) to the minute (references to rope or doves in scripture)", and include names and places ([CCEL](https://ccel.org/ccel/nave/bible)).

**Sample entry structure.** Two entries, chosen because the CCEL summary itself names them as the extremes of the work, read on Bible Study Tools:

- "Rope" ([entry](https://www.biblestudytools.com/concordances/naves-topical-bible/rope.html)): headword; literal subheadings ("Threefold"; "Worn on the head as an emblem of servitude"; "Used in casting lots"), each with references; then a subheading "FIGURATIVE" with sub-subheadings ("Of love"; "Of affliction"; "Of temptations"). References only; no verse text.
- "Repentance" ([entry](https://www.biblestudytools.com/concordances/naves-topical-bible/repentance.html)): headword; a one-line definition; top-level sections whose labels include "Attributed to God", "The burden of the preaching", "Exhortation to", "Condition of Gods favor", "Unavailing", "UNCLASSIFIED SCRIPTURES RELATING TO", "INSTANCES OF" and "EXEMPLIFIED"; nested subheadings (for example under "INSTANCES OF", named persons and groups); "See" cross-references to related topics ("See CONVICTION", "See PENITENCE", "See REMORSE", "See SIN, CONFESSION OF", "See SIN, FORGIVENESS OF", "See PSALMS, PENITENTIAL"). References only.

**Unit of meaning.** The English topic. A topic is a concept, a thing, a person or a place indifferently.

**How a concept is bounded.** By Nave's judgement, through subheadings that classify the passages (by agent, by situation, by literal and figurative use). There is no stated criterion.

**How it gathers different words.** By topic, not by word: passages are assigned to a topic whether or not a given English or original word occurs. The "INSTANCES OF" and "EXEMPLIFIED" sections gather narratives in which the topic is shown rather than named ([Repentance entry](https://www.biblestudytools.com/concordances/naves-topical-bible/repentance.html)). The page does not show which original-language words underlie the passages.

**Guards against reading a concept into a word.** Nave does not read concepts into words, because it does not record words at all. Its guard is the opposite risk's absence. Its own risk is that assignment to a topic is unexplained: the reader cannot see whether a passage was placed by its wording, by its subject, or by inference.

**Strengths.** Gathers passages that share a subject without sharing vocabulary. Distinguishes literal from figurative use and naming from exemplifying, at subheading level. Links related topics by "See".

**Weaknesses.** No original language; no stated criterion of assignment; a nineteenth-century English topic list as the frame.

### 1.11 Louw-Nida, Greek-English Lexicon of the New Testament Based on Semantic Domains (1988; second edition 1989)

**What it is.** A lexicon by Johannes P. Louw and Eugene A. Nida, published by the United Bible Societies, which "does not arrange words alphabetically" but "breaks words down by their various shades of meaning" and groups them by domain ([Biblia description](https://biblia.com/books/louwnida/VolumePage.V_1,_p_i); [semdom.org bibliography entry](https://semdom.org/print/16980)).

**Unit of meaning.** A meaning (sense), not a word. James Allen Swanson's thesis counts about 5,000 lexical forms divided into about 25,000 meanings, each entry pairing a meaning with a domain number; the introduction's aim is "bringing together those meanings which are most closely related in semantic space" ([Swanson, University of South Africa thesis, 1998](https://core.ac.uk/download/43175463.pdf)). A word with several meanings therefore appears in several domains. Domains are classified by objects, events and relations (abstracts) ([semdom.org](https://semdom.org/print/16980)).

**Multi-word expressions.** Greek phrases with a unique meaning, sometimes called idioms, receive their own separate entries ([Swanson](https://core.ac.uk/download/43175463.pdf)). The expression, not its component words, is the unit.

**Definitions.** Louw-Nida "chooses to offer a more precise, extended description of meaning" rather than a gloss alone ([Poythress, JETS 44/2, 2001, PDF](https://etsjets.org/wp-content/uploads/2010/06/files_JETS-PDFs_44_44-2_44-2-PP285-296_JETS.pdf); [web version](https://frame-poythress.org/poythress_articles/2001Greek.htm)).

**As a concept map.** A domain gathers the senses of different words that share semantic space, and is thus a map of related meanings. It is not a theological concept list: Swanson notes that the domains were arranged by semantic features, not theological or philosophical categories, though he finds some theological divisions inconsistent with that principle (his examples: "pray", 33.178–33.179, and "be a believer", 31.102–31.107) ([Swanson](https://core.ac.uk/download/43175463.pdf)).

**Guards against reading a concept into a word.** The sense, not the word, is the unit, so a word cannot carry all its senses into one occurrence. This is the structural answer to totality transfer.

**Occurrence assignment.** Louw-Nida's printed lexicon does not assign every occurrence. Occurrence-level assignment has since been supplied in digital data: Clear Bible's Macula Greek carries Louw-Nida domain and entry numbers on each word (see 1.14).

**Weaknesses.** Poythress argues that Louw-Nida "sometimes generates new senses as an artifact of the desire to devote special discussion to metaphors", splitting one sense into several entries ("an artifact of that organization, not an indicator of two separate meanings"); his example is *harpazō* (ἁρπάζω, "seize"), where "attack" and "gain control over" are applications of one sense. He adds that the work "was designed not primarily for exegetes, but for practical translators", and that looking up one word requires checking several entries ([Poythress](https://etsjets.org/wp-content/uploads/2010/06/files_JETS-PDFs_44_44-2_44-2-PP285-296_JETS.pdf)). The semdom.org contributor objects that part-of-speech classification places related words in different sections ([semdom.org](https://semdom.org/print/16980)). Heilig, once a user of its componential method, now prefers frame semantics ([Heilig, Logos](https://www.logos.com/grow/lexical-semantics-and-lexicography/)).

### 1.12 STEPBible proper-name data (TIPNR) and disambiguated Strong's numbers

**What it is.** Data from STEPBible (Tyndale House, Cambridge), released under CC BY 4.0 on GitHub ([STEPBible-Data repository](https://github.com/STEPBible/STEPBible-Data)). TIPNR is described as "Every proper noun in the Bible, linked to all Hebrew & Greek forms of that name", separated into individual people, places and things; person entries carry parents, partners, siblings and offspring; places carry geolocation from OpenBible; each entry has descriptions at three lengths, which the repository page says were "created by Claude 3 AI" ([repository](https://github.com/STEPBible/STEPBible-Data)). The tagged texts use "disambiguated Strong" numbers that are "backwardly compatible with simple Strongs tags" ([repository](https://github.com/STEPBible/STEPBible-Data)).

**Record format.** UTF-8, tab-separated; records separated by a line beginning "$"; a header line gives the type; sub-record lines hold the tag, the Hebrew or Greek form, the translation and the reference list ([repository](https://github.com/STEPBible/STEPBible-Data)). The introduction to the TIPNR sheet ([TIPNR, Google Sheets](https://docs.google.com/spreadsheets/d/1ye5ujH_YutNfz1yYy7aiM_TBz3vMVACPpqKgNz0iH0Y/edit)) adds:

- Entries are alphabetical by unique name within PERSONS, PLACES and OTHER.
- **Unique name.** The "UnifiedName" is the most common English Standard Version form of the name, followed by "@" and the reference of the first occurrence, with a trailing hyphen and the last book if the name occurs in more verses. A "UniqueName" combines an alternate name with the unified name. The sheet's example: `Abram|Abraham@Gen.11.26-1Pe`.
- **Two kinds of identifier.** A "uStrong" identifies one person or place; a "dStrong" identifies a specific form of the name for that person. The sheet's example: `Ammon@Deu.2.19-Zep=H5983`; another inline example is `Aaron@Exo.4.14-Heb═H0175`.
- **Uncertainty.** Ambiguous identifications are marked "(?)" (example: `Jahdai@1Ch.2.47(?)`), and decisions are documented on a separate page. Decisions favour "maximum links, minimum anonymous individuals, and maximum coherence with the Hebrew text, in that order". The first-occurrence reference is used "unless the identity is uncertain and there is another that is certain".
- "(d)" marks a descendant and "(a)" an ancestor, with an approximate number of missing generations.
- Person fields: description, parents, siblings, partners, offspring, tribe or nation of father, summary description, and a type of significance (values include Named, Mentioned, Spelled, Aramaic, Name combined, Group, Greek, Form).

**Unit and disambiguation.** The unit is the referent (an individual person or place), separate from the name form. One person may have several name forms (each a dStrong); one name form may belong to several persons (distinguished by the uStrong and the "@reference" anchor). The record also carries the Greek forms of Hebrew names, so a person is linked across the two Testaments and languages.

**Guards.** The explicit "(?)" marker and the documented, ranked decision rules make each identification inspectable.

**Strengths.** Entity and name form are separate identifiers; identity is anchored to text; uncertainty is marked; cross-language forms are joined.

**Weaknesses.** The ranked preference for "maximum links" and "minimum anonymous individuals" is a policy that favours identification where evidence may be thin; it is stated, which is its merit, but it is a bias. Descriptions are machine-generated. The "Proper Nouns" folder listing could not be opened ([folder](https://github.com/STEPBible/STEPBible-Data/tree/master/Proper%20Nouns) refused automated access), so no raw record is reproduced here.

### 1.13 Theographic Bible Metadata

**What it is.** A dataset by Robert Rouse of 3,067 people, 1,298 places, 450 events and 23 people groups, linked to 31,102 verses of the King James Version (1769), with Easton's Bible Dictionary (1897) entries; data under CC BY-SA 4.0 ([About Theographic](https://theographic.netlify.app/about); [GitHub repository](https://github.com/robertrouse/theographic-bible-metadata)). The field documentation was read directly ([JSON fields documentation](https://raw.githubusercontent.com/robertrouse/theographic-bible-metadata/master/docs/json-fields-documentation.md)).

**Person record (38 fields).** The fields relevant here, quoted from the documentation:

- `personLookup`: "Unique identifier using name and ID number" (for example `israel_682`).
- `personID`: "Unique numerical identifier, helping to distinguish people with the same name."
- `name`: "Primary name used in the text of the KJV".
- `isProperName`: "Identifies those with proper names vs. descriptive names like 'Wife of...' or 'Son of...'".
- `displayTitle`: "Disambiguated name suitable for page titles and search results" (the documentation's sample has `name` "Israel" and `displayTitle` "Jacob (Israel)").
- `alsoCalled`: "Alternate spellings or other known names for the same person."
- `ambiguous`: "Identifies display titles which have not been edited for disambiguation."
- `Disambiguation (temp)`: "Mechanical Turk entries used to aid in disambiguation".
- `verses`: "every verse where this person is explicitly mentioned"; `verseCount`: "Counts verses where the person is mentioned by name".
- Relations: `father`, `mother`, `siblings`, `halfSiblingsSameMother`, `halfSiblingsSameFather`, `partners`, `children`, `memberOf` (people groups), `birthPlace`, `deathPlace`, `timeline` (events), `eastons` (dictionary entries).

**Place record (45 fields).** Of special interest is how multiple names of one place are kept:

- `canonicalPlace`: "The record ID of the place record this record is another name for (e.g. Salem → Jerusalem). Empty on the canonical record and on places with only one name. Each record keeps its own verses, so each name keeps its own time frame."
- `otherNames`: on the canonical record, the records that point to it.
- `partOf` / `parts`: containment ("a city's tribal territory ... a site's city ... a city's Roman region"); "A place can be part of several (Zorah: Dan and Judah)."
- `near` / `nearby`; `startYear` / `endYear` for places that existed only for a period.
- `placeID`: "useful to separate places which share the same name".

**People groups (7 fields).** `groupName`, `members` (links to people), `verses`, `events`, and `partOf` (a parent group). The documentation's sample is "Apostles (The Eleven)".

**Verse record.** Links each verse to the `people`, `places`, `peopleGroups` and `event` "referenced in its text", with a `status` field for "the validation status of the linkage".

**Unit and level of linking.** The unit is the referent (person, place, group, event). The link to Scripture is at verse level, not word level: a verse is linked to a person, but the word or words in the verse that refer to that person are not marked. The data is keyed to an English translation, not to the Hebrew or Greek.

**Guards.** Separate identifier from displayed name; `ambiguous` and `status` flags; a distinct `isProperName` flag that separates named persons from persons known only by a description.

**Strengths.** Rich relational modelling (kinship, containment, membership, time). The place design keeps each name as its own record with its own occurrences, joined to one canonical place, so that a name's own range of use is not lost when names are merged.

**Weaknesses.** English-based and verse-level; the documentation itself warns that, because the data originates in Airtable, "some structures are irregular and some field names are inconsistent", and many fields are marked "Incomplete", "Temporary" or "Unknown" ([fields documentation](https://raw.githubusercontent.com/robertrouse/theographic-bible-metadata/master/docs/json-fields-documentation.md)). Some disambiguation was crowd-sourced.

### 1.14 Clear Bible, Macula Greek (and Macula Hebrew): sense and referent annotation per word

**What it is.** Linguistic datasets for the Greek New Testament and Hebrew Bible from Clear Bible, Inc. The README lists, among others, "Word sense data" from the United Bible Societies' MARBLE project, "based on Louw & Nida's semantic domains"; "Semantic roles: Who does what to whom? (Agent, Verb, Patient …)"; and "Participant referents: Who is 'he,' 'she,' or 'it' in this sentence?" ([macula-greek repository](https://github.com/Clear-Bible/macula-greek)). Jonathan Robie's Balisage paper (2022) reports that Hebrew word senses come from the Semantic Dictionary of Biblical Hebrew and shows Hebrew `<w>` elements carrying `sdbh` and `domain` attributes ([Robie, Balisage 2022](https://www.balisage.net/Proceedings/vol27/print/Robie01/BalisageVol27-Robie01.html)). Rick Brannan presented the referent work in 2023 ([conference abstract](https://d99vszpfj8a5x.cloudfront.net/proceedings/ambiguous-pronouns-and-names-tracking-participants-in-biblical-passages-using-referent-analysis)).

**Word-level record.** The column header of the Greek TSV file, read directly ([macula-greek SBLGNT TSV](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/SBLGNT/tsv/macula-greek-SBLGNT.tsv)), is:

`xml:id, ref, role, class, type, english, mandarin, gloss, text, after, lemma, normalized, strong, morph, person, number, gender, case, tense, voice, mood, degree, domain, ln, frame, subjref, referent`

Field by field, for the fields bearing on this report:

- `xml:id`: a word identifier such as `n40001001001` (book, chapter, verse, word position).
- `domain` and `ln`: the semantic domain code and the Louw-Nida entry number for this occurrence. The field can hold more than one value; the first rows of the file show a word with `domain` "010002 033003" and `ln` "10.24 33.19", that is, two Louw-Nida entries recorded for one occurrence.
- `frame`: semantic roles of a verb's arguments, given as role labels with the word identifiers of the arguments (for example `A0:n40001002001 A1:n40001002004`).
- `subjref`: for a verb, the word identifier of its subject's referent.
- `referent`: for a pronoun (or similar), the word identifier of the word it refers to.

The Text-Fabric documentation of the derived Nestle 1904 dataset defines `referent` as storing "information about the entity (usually a pronoun) to which the current node refers", notes that it often crosses sentence and verse boundaries and is "more of a discourse feature than a syntactic one", and gives the source's example: in Philippians 1:2 the pronouns ὑμῖν (*humin*, "to you") and ἡμῶν (*hēmōn*, "our") point back to ἁγίοις (*hagiois*, "saints") in 1:1 ([N1904 `referent` feature](https://centerblc.github.io/N1904/features/referent.html)).

**Unit and level of linking.** Word-level, in the original language. The referent link is from a mention to an earlier mention (word to word), not from a mention to an entity record. There is no person register in the Greek TSV: chains of mentions must be followed to reach the first naming word, and nothing in these columns says which individual a name designates when two individuals share it.

**Guards.** Per-occurrence domain and Louw-Nida numbers assign a sense to each occurrence rather than to the word. Where two values are given, the ambiguity is visible rather than hidden.

**Strengths.** The only resource studied that records sense and reference on each word of the original text.

**Weaknesses.** Senses are inherited from Louw-Nida with its known problems (1.11); multiple values in `ln` are not explained in the file itself; referents link mention to mention, not to a disambiguated entity; the documentation folder ([doc folder](https://github.com/Clear-Bible/macula-greek/tree/main/doc)) refused automated access and could not be read.

---

## Part 2. Comparison

### 2.1 Units and boundaries

| Work | Unit of an entry | Is the concept a separate unit from the word? | How a concept entry is bounded | How different words for one thing are gathered | Occurrence-level assignment | Structural guard against reading a concept into a word |
|---|---|---|---|---|---|---|
| TDNT | Greek word (with history) | No; concept discussed inside the word article | By headword; theological reflection added | Not shown in sources consulted | No | None (the target of Barr's critique) |
| TDOT | Hebrew word | No | By headword; inclusion criteria unstated | Not shown | No | Etymology, ANE and Old Testament usage in separate sections |
| NIDNTT (Brown) | Concept heading grouping Greek words | Yes, but headings were "not true semantic fields" (Silva) | By German/English heading | Several words under one heading | No | Weak; grouping was physical, not semantic |
| NIDNTTE (Silva) | Greek word; plus a separate List of Concepts | Yes: two objects joined by links | Concept list is "a modest catalog of semantic fields" | Concept list names the Greek terms for each concept | No | Word article and concept list kept apart; stated principle of distinguishing linguistic from conceptual data |
| NIDOTTE | Hebrew word (lexicon); topic (topical dictionary) | Yes: separate sections | Topic article by author; semantic-field index | Topical articles cross-referenced to Hebrew words; semantic-field index | Not shown | Physical separation of word and topic |
| Titles studies (Hahn and critics) | Title | Title treated as unit; critics say title was conflated with concept | By the title's history | Not applicable | No | Davis: ground a title's meaning in the texts and in what it does there |
| Divine names (Ebert) | Name, title, compound designation | Distinguishes personal name, generic term, compound, title | Loose | Compound recorded with its Greek rendering as a whole | No | Compounds treated as wholes, analysed only where a part clarifies |
| DJG | English topic article (term, person, place, concept, episode) | Yes: headword is the topic, not a Greek word | By author | Article gathers passages and episodes; inline "see" references; indexes | No | Term treatment separated from treatment of the thing within the article |
| Nave's | English topic | Yes: no word recorded at all | By compiler's subheadings | Passages gathered by subject; "INSTANCES OF", "EXEMPLIFIED"; "FIGURATIVE"; "See" links | Passage to topic (no word) | None needed for words; assignment unexplained |
| Louw-Nida | Sense (meaning) in a domain | Domain is a map of related senses, not a theological concept | Semantic features; some theological splits (Swanson) | Senses of different words in one domain | Not in print; supplied by Macula | Sense, not word, is the unit |
| STEPBible TIPNR | Referent (person, place, thing) with name forms | Yes: entity separate from name form | Entity anchored by first-occurrence reference | Multiple name forms (dStrong) under one entity (uStrong); Hebrew and Greek forms joined | Word-level tags in tagged texts | "(?)" marker; ranked, documented decision rules |
| Theographic | Referent (person, place, group, event) | Yes | Record with identifier and disambiguated title | `alsoCalled`; places: one record per name joined by `canonicalPlace` | Verse-level, English | `ambiguous`, `status`, `isProperName` flags |
| Macula | Word occurrence with sense and referent | Sense per occurrence; referent per mention | Louw-Nida / SDBH sense codes | Not by concept; by shared domain codes | Yes, per word | Sense assigned per occurrence; multiple values visible |

### 2.2 Titles, names and figures

| Work | Proper name vs common word | Fixed multi-word expression as a unit | Figurative use marked | Cross-language correspondence |
|---|---|---|---|---|
| TDNT / TDOT | Not distinguished as a category in the sources consulted | Not as a separate unit | Within article prose | Article sections by corpus (Greek, LXX, Hebrew, ANE) |
| NIDNTTE | Not shown | Not shown | Not shown | Jewish Literature section covers Hebrew Old Testament and LXX |
| NIDOTTE | Topical articles on people and places, separate from lexical articles | Topical articles on "literary pieces" | Not shown | "relationship of each word in different contexts and languages" |
| Titles studies | Title as unit | Yes | Not applicable | Not shown |
| Ebert, divine names | Yes: personal name, generic term, title | Yes: compound designations | Metaphor named but not treated | Compound's Greek rendering recorded as a whole |
| Nave's | Names and places as topics | Not as such | Yes: "FIGURATIVE" subheading | None (English only) |
| Louw-Nida | Proper names are a domain | Yes: idioms as separate entries | Criticised for splitting senses because of metaphor (Poythress) | Greek to English only |
| STEPBible TIPNR | Yes: proper names only | "Name combined" type value | Not applicable | Hebrew and Greek forms of one name joined |
| Theographic | `isProperName` separates names from descriptions ("Wife of...") | Not applicable | Not applicable | None (English) |
| Macula | `class`/`type` columns (for example "noun", "common") | Not shown in TSV columns | Figure data from another source is mentioned by Robie for Hebrew | English and Mandarin glosses; Hebrew file carries a Greek correspondence attribute |

---

## Part 3. Consequences for the matrix

Each requirement is marked **[Firm]** where it follows directly from the evidence above, or **[Inference]** where it is this researcher's judgement from that evidence. The trace to the evidence is given after each.

### 3.1 Three levels must be kept apart

**R1. [Firm] The matrix must keep word, sense and concept as three different kinds of record.** A word record holds a form and its range of senses. A sense record holds one meaning of that word. A concept record holds an idea that may be expressed by many words or by none. No record may serve as two of these at once. *Trace:* Barr's charge against TDNT (1.1, 1.4); Silva's judgement that Brown's concept headings were "not true semantic fields" and his reversion to a word arrangement with a separate List of Concepts (1.6); Heilig's "fundamental category mistake" (1.1).

**R2. [Firm] A concept record must not be reached only through one word.** It must be able to gather passages that use different words, and passages that use no particular word but show the thing. *Trace:* Aubrey, "Concepts are much larger than words" (1.1); Himes on studying a concept through passages where neither word occurs (1.1); Nave's "INSTANCES OF" and "EXEMPLIFIED" sections (1.10); DJG articles on episodes and themes (1.9).

**R3. [Firm] Each occurrence of a word must be assigned to one sense of that word, and the concept must never be written into the sense.** The link from an occurrence to a concept is a separate link, made only where the passage itself shows it. *Trace:* illegitimate totality transfer (Barr, Carson, Leithart: "a fallacy about word usage, not about concepts") (1.1, 1.3); Louw-Nida's sense-based unit and Macula's per-occurrence assignment (1.11, 1.14).

**R4. [Firm] Etymology and root must be recorded, if at all, as history, in a field separate from sense, and must never be used to assign a sense.** *Trace:* Barr (1.1); Carson fallacies 1–3 (1.3); TDOT's separation of "Etymology" from "Old Testament Usage" (1.5); NIDNTTE's caution that prior meanings "are irrelevant" unless known to speaker or hearer (1.6).

**R5. [Firm] Usage must be recorded by author, book and corpus, not only pooled across Scripture.** *Trace:* Carson fallacy 15, "neglect of distinguishing peculiarities of a corpus" (1.3); the corpus sections of TDNT, TDOT and NIDNTTE (1.4–1.6).

### 3.2 Concept records

**R6. [Firm] A concept record must have a stated boundary: a short definition of what it includes and what it excludes.** *Trace:* the published complaint that TDOT's inclusion criteria are nowhere explained (1.5); Silva's admission that his concept list is not "a scientific arrangement" (1.6); Nave's unexplained assignments (1.10).

**R7. [Firm] Every link from a passage to a concept must carry its basis: whether the passage names the concept with a word (and which word, in which sense), describes it without naming it, or exemplifies it in narrative.** *Trace:* Nave's distinction of "RELATING TO", "INSTANCES OF" and "EXEMPLIFIED" (1.10), which records the kind of link but not its basis; the risk, shown by Nave, of unexplained assignment.

**R8. [Firm] A concept record must list the words, and the senses of those words, that express it, as links to sense records, many to many.** *Trace:* NIDNTTE's List of Concepts naming the Greek terms under each concept, and each article listing its concepts (1.6); NIDOTTE's semantic-field index and cross-referenced topical articles (1.7).

**R9. [Inference] Semantic domains (in the Louw-Nida sense) and theological concepts should be held as two different groupings.** A domain groups senses by shared semantic features; a concept gathers passages by what they teach or show. One may inform the other but should not be substituted for it. *Trace:* Swanson's observation that Louw-Nida's domains follow semantic features, with theological divisions as exceptions (1.11); Silva's contrast between his concept list and Louw-Nida (1.6).

**R10. [Firm] Related concepts must be linked to each other, with the kind of relation stated.** *Trace:* Nave's "See" cross-references (1.10); DJG's inline "see" references (1.9). *[Inference]* The kinds of relation (part of, related to, contrasted with) should be named, since Nave and DJG do not name them.

### 3.3 Titles and designations

**R11. [Firm] A title or fixed designation must be its own unit, separate from the words that form it.** Its meaning, its occurrences and its cross-language rendering are recorded on the whole expression. *Trace:* Ebert's treatment of "Lord of Hosts" with its Greek rendering *Kyrios Pantokratōr* as a whole (1.8.2); Louw-Nida's separate entries for phrases with a unique meaning (1.11); the brief's own rule that an expression is never the sum of its words.

**R12. [Firm] A title record must be kept separate from any concept associated with it.** Its meaning is to be drawn from the texts where it is used and from what it does there, not from a pre-set bundle of ideas. *Trace:* Davis and Keck on "the conflation of titles and concepts" and "the tyranny of titles"; "what a title does is more important than what a title means" (1.8.1).

**R13. [Firm] For a title or designation, the record must distinguish what it means (its sense) from whom it designates in each occurrence (its referent).** *Trace:* Carson fallacy 16, "unwarranted linking of sense and reference" (1.3); Silva's sense and reference (1.2).

**R14. [Firm] The matrix must distinguish, as categories, a proper name, a common word used as a designation, a fixed multi-word designation, and a descriptive identification (such as "son of ..." or "wife of ...").** *Trace:* Ebert's personal name, generic term, compound and title (1.8.2); Theographic's `isProperName` flag separating proper names from descriptive names (1.13).

**R15. [Inference] Where a component of a fixed designation needs explanation, the explanation should be a note on the designation that links to the component word's sense, not a replacement of the designation's meaning by the sum of its parts.** *Trace:* Ebert explains "hosts" within the treatment of the compound (1.8.2).

### 3.4 Named persons, places and groups

**R16. [Firm] The matrix must keep a register of referents (persons, places, groups, and named things) separate from the name forms that designate them.** One referent may have several names; one name may designate several referents. *Trace:* STEPBible's uStrong (one person or place) and dStrong (one form of the name for that person) (1.12); Theographic's `personID` "helping to distinguish people with the same name" and `alsoCalled` (1.13).

**R17. [Firm] Each referent must have a stable identifier anchored to the text, and a disambiguated display label separate from the name.** *Trace:* TIPNR's UniqueName with "@" first-occurrence reference (`Abram|Abraham@Gen.11.26-1Pe`) (1.12); Theographic's `personLookup` and `displayTitle` ("Jacob (Israel)") (1.13).

**R18. [Firm] When names are joined to one referent, each name must keep its own list of occurrences.** *Trace:* Theographic's `canonicalPlace`: "Each record keeps its own verses, so each name keeps its own time frame" (1.13).

**R19. [Firm] Identification must be made at the level of the word in the original language, not only at the level of the verse.** *Trace:* Theographic links at verse level in English and cannot say which words in a verse refer to the person (1.13); STEPBible tags names in the Hebrew and Greek text (1.12); Macula records per word (1.14).

**R20. [Firm] Pronouns, verb subjects and other unnamed mentions must be able to point to a referent.** *Trace:* Macula's `referent` and `subjref` (1.14). *[Inference]* The matrix should resolve such chains to the referent register, not only to an earlier word, since Macula's mention-to-mention links do not by themselves say which of two same-named individuals is meant.

**R21. [Firm] Every uncertain identification must be marked as uncertain, and the rule by which identifications are made must be written down.** *Trace:* TIPNR's "(?)" marker and documented, ranked decision rules (1.12); Theographic's `ambiguous` and `status` flags (1.13). *[Inference]* The matrix should not adopt TIPNR's stated preference for "maximum links" and "minimum anonymous individuals"; where the text does not establish identity, the record should leave it open.

**R22. [Firm] Relations among referents (kinship, membership of a group, containment of a place within a region, time of existence) must be recorded as typed links.** *Trace:* Theographic's `father`, `mother`, `partners`, `children`, `memberOf`, `partOf`, `near`, `startYear`/`endYear` (1.13); TIPNR's parents, siblings, partners, offspring and tribe (1.12).

**R23. [Firm] The forms of a name in Hebrew, Aramaic and Greek must be joined under the one referent.** *Trace:* TIPNR "linked to all Hebrew & Greek forms of that name" (1.12).

### 3.5 Figures and ambiguity

**R24. [Firm] Figurative use must be marked on the occurrence, distinct from literal use.** *Trace:* Nave's "FIGURATIVE" subheading under "Rope" (1.10). *[Inference]* A figurative use should normally be recorded as the word's ordinary sense used figuratively, not as a new sense, unless the evidence shows a distinct meaning; this guards against Poythress's objection that Louw-Nida "generates new senses as an artifact of the desire to devote special discussion to metaphors" (1.11).

**R25. [Firm] Where an occurrence cannot be assigned to one sense with confidence, the record must show the alternatives explicitly and must not silently pool them.** *Trace:* Macula's multiple values in `domain` and `ln` on one occurrence (1.14). *[Inference]* The matrix should also record why the alternatives remain open, which Macula does not.

### 3.6 Iteration and provenance

**R26. [Inference] Concept, title and referent records should each carry the date and basis of every decision and keep earlier versions.** The works studied that changed their unit of organisation (NIDNTT to NIDNTTE) did so after the first arrangement was found wanting; the reasons are recorded only because the editor published them. *Trace:* Silva's published account of the reorganisation (1.6).

---

## Gaps in this research

- The full text of TDNT, TDOT, NIDOTTE, NIDNTTE, DJG and Louw-Nida was not available; their structure is reported from reviews, publisher descriptions and editors' statements.
- The InterVarsity Press "How to Use This Dictionary" section, the Macula documentation folder, and the STEPBible "Proper Nouns" folder listing could not be opened (the shared web-fetch allowance was exhausted, and some hosts refused automated access).
- Mettinger's monograph on divine names was located but its method could not be read.
- Barr's own text was not available online; his arguments are reported from the British Academy memoir and from scholars who summarise him.

---

Before the work I prayed, in secret and in the name of Jesus, that the Holy Spirit would guide it, that it be done correctly and without error and introduce no error into His word; at its close I gave thanks.
