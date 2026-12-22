# Specification of meaning

This specification states what the lexicon of The Holy Bible matrix records, and what the analysts record about meaning as they read. It is the result of phase 1 of Pass 3. It was drawn from a study of how the standard works of biblical lexicography, the dictionaries of imagery and theology, and the digital datasets of the original text organise meaning. The sources are listed at the end, with links.

## The findings that shape the specification

Every serious lexicon separates a word from its senses. A word (a lemma) has a range of senses, and each use of the word in a passage has one of them. The older lexicons, Brown-Driver-Briggs and Koehler-Baumgartner, state a sense by a gloss, an English word that translates it. The newer works, the third edition of Bauer-Danker, Louw-Nida, the Semantic Dictionary of Biblical Hebrew, Muraoka’s Septuagint lexicon and the Cambridge Greek Lexicon, state a sense by a definition, a sentence that says what the word means. John A. L. Lee has shown that glosses copied from one lexicon to the next carry their errors forward for centuries.

No printed lexicon assigns every occurrence in Scripture to one sense. The digital datasets that tag every word do not record who decided each tag or how. Clear Bible’s own sense numbers and its Septuagint field were made by machine and, in its makers’ words, have “never been manually checked”. STEPBible tags the senses of only about a fifth of the Old Testament’s words, by machine first and then by correction. A Strong’s number names a word, never a sense, and treating it as a meaning lumps every use of a word together. That was the fault of the lexicon built in the earlier passes.

Expressions are the weakest point of every work studied. Most lexicons file an idiom under one of its words, give a literal gloss and label it “figurative”, and never state what the expression means. Only Louw-Nida and C. M. van den Heever’s study of Hebrew idioms give an expression an entry of its own, with its own definition. No dataset records a phrase as one unit with one meaning.

James Barr showed that the theological dictionaries confused words with concepts. They read the whole of a concept into every use of a word, and they used a word’s root or history to decide its meaning in a passage. Moisés Silva found the concept headings of an earlier New Testament dictionary “not true semantic fields”. In his revision he arranged the articles by word and kept the concepts in a separate list, joined to the words by links. The same error is made with titles: reference works bundle a set of ideas into a title and then read the bundle into every place the title appears.

The Septuagint shows which Greek word stood opposite which Hebrew word. It does not show that the two words meant the same thing. Edwin Hatch assumed in 1889 that a Greek word regularly used for a Hebrew word took on its meaning. Barr and later scholars rejected that as a general rule. Sometimes a Greek word does take on a Hebrew sense, and that is a judgement to be made case by case. The concordances and the aligned Hebrew-Greek text (CATSS) keep the fact of correspondence apart from the meaning of each word, and the matrix does the same.

## Kinds of record

The lexicon keeps these kinds of record apart. No record serves as two kinds at once.

1. A **word** is a lemma in Hebrew, Aramaic or Greek, with its range of senses.
2. A **sense** is one meaning of one word, as Scripture uses it.
3. An **expression** is two or more words that together carry a meaning of their own. Fixed phrases and idioms are expressions.
4. A **title** is a word or expression used to designate a person or being.
5. An **image** is a concrete thing that the text uses to stand for something else, whatever words carry it.
6. A **referent** is a person, place, group or thing that the text names or points to.
7. A **concept** is an idea that the text treats as carrying weight beyond one passage. It may be expressed by many words, by none, or shown in narrative.

## Words and senses

An occurrence is assigned to a sense, never only to a word. Strong’s numbers and other identifiers serve to find a word and to check the matrix against other datasets. They never stand for a sense.

Each sense is stated by a definition: what the word means where Scripture uses it in this sense. The definition is at least as specific as any English gloss for it. Glosses are recorded separately, as aids to translation.

The senses of each word are drawn from reading the passages where it occurs. They are not copied from a lexicon. The lexicons and datasets are recorded beside each sense as comparisons, with their own sense numbers, so that each agreement and disagreement can be seen. No outside code becomes a permanent key of the matrix, since those codes have changed between releases.

Every occurrence of every word in the 66 books is assigned to one sense by an analyst who has read the passage. The analyst gives the reason. Where the analyst cannot decide, the record lists the senses still open and says why. An undecided case is never hidden.

A figurative use of a word is recorded as such and linked to the sense it extends. It becomes a new sense only where the extended use has become a meaning of its own, and the record says which it is.

Each sense records the grammatical settings in which it occurs, with the occurrences that show them: for a verb, its stem and the kind of subject and object it takes; for any word, the prepositions and constructions it occurs with.

The setting of a use is recorded apart from the sense. One sense can occur in many settings, such as worship, war or trade. The referent, the person or thing a word points to in a passage, is also recorded apart from the sense.

Senses are recorded for each language and corpus, and for each author and book, with counts. A sense found in one author is not assumed in another.

A word’s root and history may be recorded, but only as history. They never decide the sense of a word in a passage.

Customs, objects and institutions needed to understand a sense are recorded with the sense, apart from its definition. The sources for them aid the understanding of language and culture only, under the source hierarchy.

## Expressions and idioms

An expression with a meaning of its own has an entry of its own. The analyst judges by reading whether a combination of words carries a meaning that is not the sum of its words. The marks that scholars use are aids to that judgement, not a test: the meaning of the whole differs from what its words say, the words are used together as a unit, and the use is conventional. That the wording resists change is evidence, not a condition. Noun phrases, construct chains and prepositional phrases can be expressions, as well as phrases built on a verb.

The entry states the meaning of the whole as a definition. It also records the literal sense of the words, labelled as literal and kept apart from the meaning of the whole. Each occurrence of the expression is assigned to a sense of the expression, as for a word. The words inside an occurrence of an expression are not given their own senses as if the expression were their sum. The entry of each word points to the expressions it takes part in, and the entry of each expression points to its words.

One expression may have several wordings. All of them are recorded under the one expression, with the exact wording of each and the places where it occurs. For each expression the record answers four questions. Which forms occur, and where? How does the wording of the forms differ? Does the sense differ between the forms? What is the sense in each passage? Related expressions are linked to one another, never merged, and the record says how they differ.

Where it helps the reader to understand a figure, the kind of figure is named: for example metaphor, metonymy, synecdoche, hyperbole or personification. The name describes the figure. It is not a label required on every occurrence.

Every occurrence of an expression is recorded on the original text as an exact span of words. The span may be broken by other words. The list of occurrences is complete, never a sample.

## Images

An image is recorded as a unit of its own, apart from idioms. Its entry gathers the passages that use the image, whatever words carry it, and names the original words that carry it in each passage. For each use, the entry states the concrete thing and what it stands for there. One image may stand for different things in different places, and the context decides whether a use is literal or figurative.

## Titles and names

A title is a unit of its own, apart from the words that form it. Its meaning is drawn from the passages where it is used and from what it does in them. A title is kept apart from any concept associated with it, and no set of ideas is bundled into it in advance. For each occurrence the record distinguishes what the title means from whom it designates.

The matrix distinguishes a proper name, a common word used to designate someone, a fixed designation of more than one word, and a descriptive identification such as “son of” or “wife of”.

The matrix keeps a register of referents: persons, places, groups and named things. Each referent has one identifier, anchored to the place in the text where it first appears. One referent may have several names, and one name may designate several referents. Each name keeps its own list of occurrences. The Hebrew, Aramaic and Greek forms of a name are joined under the one referent. Pronouns and other unnamed mentions point to the referent where the text establishes who is meant. Where the text does not establish identity, the identification is marked as uncertain or left open, never forced. Relations among referents, such as kinship, membership of a group, and a place lying within a region, are recorded as links of a stated kind.

## Concepts

A concept is recorded apart from any word or sense. Concepts come from the reading of the books and from the concept council. No list of concepts is given in advance.

Each concept has a short statement of what it includes and what it excludes. It gathers the passages that name it, the passages that describe it in other words, and the passages that show it in narrative without naming it. Each link from a passage to a concept states its basis: which word, in which sense, names the concept there; or how the passage describes it; or how the narrative shows it. The link is made only where the passage itself shows the concept. A concept is never read into a word simply because the word occurs.

Each concept lists the words and senses that express it. Related concepts are linked to one another, and the kind of relation is stated. Groupings of senses by semantic domain, if used, are kept as a separate index and are never mistaken for concepts.

## Across languages and corpora

That a Greek word stands opposite a Hebrew word is one fact. What each word means in its own passage is another. The matrix records both, separately.

Correspondences link occurrences, not dictionary forms. Each side is assigned its sense in its own language before the link is used. A link records the kind of correspondence: a word with no counterpart, one word rendering several, a word rendered twice, an equivalent displaced within the verse, a difference of order, or a Greek text that may reflect a Hebrew text other than the Masoretic Text. Each link records its certainty, and whether the rendering is habitual or occasional can be seen from the record.

No Greek word is assumed to carry the sense of the Hebrew word it renders. Where an analyst judges that it does in a given passage, the judgement is recorded as a judgement, with its evidence.

A quotation or allusion is linked as a stretch of text, not only word by word. Where the New Testament quotes the Old Testament, the link records which wording the quotation agrees with: the Hebrew, the Greek Old Testament, a mixed form, or none known. Where a Hebrew expression is taken up in the New Testament, the link between the two expressions says whether the Greek keeps the form, the meaning, or both.

Aramaic words have their own entries. A shared root or loan between Aramaic and Hebrew is recorded as a relation of form, not of meaning.

Each side of every link names the edition of the text it rests on.

## Record of decisions

Every assignment of a sense, every expression, title, image, referent and concept record, and every link records who made it, when, and on what basis. Every judgement is made by reading. Scripts may find where a word occurs and check quoted wording against the edition. They make no judgement of meaning. The sense codes of outside datasets are shown only as comparisons.

Every change keeps the earlier state. Each new version of a record is appended, and no earlier version is overwritten or deleted.

## What the reader of the matrix sees

From any passage the matrix shows the sense of each word, and every expression, title, image, referent and concept recorded in it. From any word or expression it shows every occurrence, grouped by sense. Every cross-reference runs both ways, and none points to a record that does not exist.

## Sources

Lexicons and the theory of definition

- Brown-Driver-Briggs, as encoded by Open Scriptures: [BrownDriverBriggs.xml](https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml); [Blue Letter Bible guide to Brown-Driver-Briggs](https://www.blueletterbible.org/assets/pdf/BLB_Brown-Driver-Briggs_Guide.pdf).
- Koehler-Baumgartner: [Hess, review, *Themelios*](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/); [Ferris, “A Guide to the Use of HALOT”](https://people.bethel.edu/~pferris/otcommon/Hebrew/hebrew-guides/HEBSTGD012.pdf).
- The Dictionary of Classical Hebrew: [Hess, review of volume 2, *Themelios*](https://www.thegospelcoalition.org/themelios/review/the-dictionary-of-classical-hebrew-volume-2/); [review of volume 1, *Andrews University Seminary Studies* 34.1 (1996)](https://www.andrews.edu/library/car/cardigital/Periodicals/AUSS/1996-1/1996-1-19.pdf).
- The Semantic Dictionary of Biblical Hebrew and the Semantic Dictionary of the Greek New Testament, open release by the United Bible Societies: [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license); [United Bible Societies page](https://translation.bible/tools-resources/semantic-dictionary-of-biblical-hebrew/); [de Blois 2004](https://publicaciones.uap.edu.ar/index.php/davarlogos/article/view/366/354); [van der Merwe 2006](https://www.bsw.org/biblica/vol-87-2006/lexical-meaning-in-biblical-hebrew-and-cognitive-semantics-a-case-study/97/).
- Bauer-Danker: [Danker, *Concise Greek-English Lexicon*, preface and sample pages](https://chicagoreference.com/Misc/Chicago/9780226136158_preface.pdf); [Poythress, *Journal of the Evangelical Theological Society* 44.2 (2001)](https://etsjets.org/wp-content/uploads/2010/06/files_JETS-PDFs_44_44-2_44-2-PP285-296_JETS.pdf); [Poythress 2002](https://frame-poythress.org/poythress_articles/2002Extended.htm); [Haines-Eitzen, review, *Electronic Antiquity* 6.1](https://scholar.lib.vt.edu/ejournals/ElAnt/V6N1/haines.html).
- Louw-Nida: [Vorster, *HTS Teologiese Studies*](https://ajol.info/index.php/hts/article/view/148095/137600); [Swanson, University of South Africa thesis, 1998](https://core.ac.uk/download/43175463.pdf).
- The Cambridge Greek Lexicon: [project introduction](https://www.classics.cam.ac.uk/research/projects/glp/introduction); [Huitink and Nijk, review, *Bryn Mawr Classical Review* 2022](https://bmcr.brynmawr.edu/?p=64632).
- Liddell-Scott-Jones: [Perseus encoding](https://raw.githubusercontent.com/PerseusDL/lexica/master/CTS_XML_TEI/perseus/pdllex/grc/lsj/grc.lsj.perseus-eng2.xml).
- Septuagint lexicons: [Abram K-J, review of Muraoka’s lexicon, 2021](https://abramkj.com/2021/12/04/muraoka-gels-review/); [Taylor, review of Lust-Eynikel-Hauspie, *TC* 3 (1998)](https://jbtc.org/v03/Lust-etal1998rev.html).
- Strong’s numbers: [Hegg, “Pitfalls in Using Strong’s Numbers”](https://torahresource.com/article/pitfalls-in-using-strongs-numbers/); [Bible Hub, Strong’s Greek 3056](https://biblehub.com/greek/3056.htm).
- John A. L. Lee on the state of Greek lexicography: [Macquarie University record](https://researchers.mq.edu.au/en/publications/the-present-state-of-lexicography-of-ancient-greek/).

Expressions, idioms, figures and images

- Bullinger, *Figures of Speech Used in the Bible* (1898): [Internet Archive](https://archive.org/details/figuresofspeechu00bull/figuresofspeechu00bull).
- *Dictionary of Biblical Imagery* (1998): [publisher’s page](https://ivpress.com/dictionary-of-biblical-imagery); [*Themelios* review](https://www.thegospelcoalition.org/themelios/review/dictionary-of-biblical-imagery/).
- van den Heever, *Idioms in Biblical Hebrew* (Stellenbosch, 2013): [thesis](https://scholar.sun.ac.za/server/api/core/bitstreams/e5a036bf-3fa4-465d-a4c3-d41a5b0db4a1/content).
- Multi-word expressions in linguistics: [Sag and others, “Multiword Expressions: A Pain in the Neck for NLP”](https://link.springer.com/doi/10.1007/3-540-45715-1_1).
- unfoldingWord translation notes, which tag figures on the original text: [*Translation Academy*, Translate section](https://door43.org/u/pjoakes/en_ta/master/03-translate.html); [tab-separated format specification](https://forum.door43.org/t/parascriptural-tab-separated-value-format-specification-v2/870).

Words and concepts, titles and names

- Barr, *The Semantics of Biblical Language* (1961): [British Academy memoir of James Barr](https://www.thebritishacademy.ac.uk/documents/1676/153p025.pdf); [Heilig, “Lexical Semantics and Lexicography”](https://www.logos.com/grow/lexical-semantics-and-lexicography/).
- Silva, *Biblical Words and Their Meaning*, and the *New International Dictionary of New Testament Theology and Exegesis*: [Silva, “A Personal Note”](https://www.logos.com/grow/moises-silva-writes-a-personal-note-about-the-new-international-dictionary-of-new-testament-theology-and-exegesis/); [Silva, Zondervan Academic, 2014](https://zondervanacademic.com/blog/why-biblical-dictionaries-are-a-mixed-blessing-new-nidntte-introduction); [Naselli, review, *Themelios* 40.1](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/).
- Carson, *Exegetical Fallacies*: [Vickers, review, 9Marks, 2023](https://www.9marks.org/review/book-review-exegetical-fallacies-by-d-a-carson/).
- Titles: [Davis, “The Value of Christological Titles”, *New Testament Studies*](https://cambridge.org/core/services/aop-cambridge-core/content/view/0702A21419AC13A39B3634AEC6051628/S0028688523000486a.pdf/the-value-of-christological-titles-in-conversation-with-leander-keck.pdf).
- Nave’s Topical Bible: [Christian Classics Ethereal Library](https://ccel.org/ccel/nave/bible).
- Proper names: [STEPBible-Data](https://github.com/STEPBible/STEPBible-Data); [Theographic Bible Metadata, field documentation](https://raw.githubusercontent.com/robertrouse/theographic-bible-metadata/master/docs/json-fields-documentation.md).

Across languages and corpora

- Hatch-Redpath: [Kraft and Tov, “Introduction to HR” (1997)](https://ccat.sas.upenn.edu/gopher/other/journals/kraftpub/LXX-OG/IntroHR).
- Muraoka’s indexes: [Abram K-J, review of the *Two-way Index*](https://abramkj.com/2013/10/02/review-of-a-greek-hebrewaramaic-two-way-index-to-the-septuagint-by-t-muraoka/).
- CATSS: [project page](https://ccat.sas.upenn.edu/rak/catss.html); [parallel text readme](https://ccat.sas.upenn.edu/gopher/text/religion/biblical/parallel/00.ReadReParallel.txt).
- Tov on Septuagint words: [Tov, “Some Thoughts on a Lexicon of the LXX”, *BIOSCS* 9 (1976)](https://septuaginta.uni-goettingen.de/static/ioscs/pdf/volumes/bioscs9.pdf).
- Hatch, *Essays in Biblical Greek* (1889): [PDF](https://gospelstudies.org.uk/biblicalstudies/pdf/e-books/hatch_edwin/essays-in-biblical-greek_hatch.pdf).
- NETS: [“To the Reader”](https://ccat.sas.upenn.edu/nets/intro/text.html).
- Beale and Carson, *Commentary on the New Testament Use of the Old Testament*: [Introduction](https://en.gospeltranslations.org/wiki/Commentary_on_the_New_Testament_Use_of_the_Old_Testament/_Introduction).
- STEPBible: [Instone-Brewer, *HIPHIL Novum* 5.2 (2019)](https://tidsskrift.dk/hiphilnovum/article/view/142739).
- Clear Bible: [Macula Hebrew](https://github.com/Clear-Bible/macula-hebrew); [Macula Greek](https://github.com/Clear-Bible/macula-greek); [Macula Greek word-sense readme](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/Clear/wordsense/README.md).

Several printed works (Bauer-Danker, Koehler-Baumgartner, the Dictionary of Classical Hebrew, the theological dictionaries, Barr’s book) could not be read in full online. Their structure is described from their prefaces, sample pages, editors’ statements and published reviews.
