# Specification of meaning

The lexicon of The Holy Bible matrix records what each word and expression of Scripture means where it is used, and links each use to the other uses that share its meaning. Phase 1 of Pass 3 drew this specification from six research reports. Five of them (R1 to R5) describe how lexicons, dictionaries and datasets organise meaning, and each was checked statement by statement against its sources, read in full from the project's source library; the sixth (R6) studies how existing glossaries and lexicons present one word and its uses. The checked reports, their ledgers and R6 are in `working-directory/research/pass3/`. The works that could not be read are named at the end, and nothing is said of them beyond what a named source that was read reports.

## The findings that shape the specification

**A word is separated from its senses.** Every lexicon studied distinguishes a word (a lemma) from its range of senses. The older lexicons, Brown-Driver-Briggs, Koehler-Baumgartner, the Dictionary of Classical Hebrew and Liddell-Scott-Jones, state a sense chiefly by a gloss, an English word that translates it. The newer works, the third edition of Bauer-Danker, Louw-Nida, the Semantic Dictionary of Biblical Hebrew, Muraoka's Septuagint lexicon and the Cambridge Greek Lexicon, state a sense by a definition or description. Reinier de Blois, citing James Barr, gives the reason: glosses "are not themselves meanings". Vern Poythress's study of Bauer-Danker shows that a definition written carelessly is no better: it can be vague, redundant, or confuse a state with an event.

**The way uses are grouped decides whether a link makes sense.** The Bible Hub page that the project director gave as an example of an organised entry stacks six accounts of a word's meaning from different works, numbered differently and not cross-referenced. Its best part is the lexicon article, a numbered outline of senses with references under each sense. The printed outlines cite only a selection of uses: Thayer about 254 of about 316 verses for the Greek word studied, Brown-Driver-Briggs about 436 of about 1,290 for the Hebrew word, Abbott-Smith 119 references. Their lists end with "etc.", "+" or "al.", so a reader who comes from an uncited verse cannot learn which sense it has. The concordances list every use in canonical order with every sense mixed together. Other works group uses by inflected form, by English rendering, by theme, or by clusters of similar translations, and each of these groupings puts together uses that differ in sense. Only the works that assign every occurrence to a sense (the Semantic Dictionaries of the United Bible Societies, STEPBible for the words it divides, and Clear Bible's Macula data) can tell a reader which sense a given use has. Only STEPBible's reading view uses this for a link: a click on a word lists the other uses with the same meaning, and the reader may widen the list to all uses of the word. These works assign each sense to a word's position in the verse, so that one verse can use the same word more than once in different senses. They record doubt, by listing an occurrence under two or three senses or by marking counts as approximate. None of them publishes the reason for each assignment.

**The datasets do not show who decided a sense, or how.** Macula Hebrew's own sense numbers were made "by a data-driven clustering algorithm" and, like its Septuagint alignment, have "never been manually checked". Macula attaches the Semantic Dictionaries' codes to every word, and its documentation does not say how they were attached. STEPBible divides the meanings of some words, so that about 22 per cent of Old Testament words and 3.3 per cent of New Testament words carry a sub-meaning; its own document says its counts are approximate because of "human tagging - mostly judgement calls and sometimes errors". A Strong's number names a word, never a sense. The lexicon built in the earlier passes treated it as a meaning and so lumped every use of a word together.

**Expressions are the weakest point of the works studied.** C. M. van den Heever found that the lexicons mention most Hebrew idioms, "but this is not done within a consistent theoretical framework", and that some gloss an idiom without stating what it means. In his own study each idiom is defined, as a sub-entry under the verb at its centre. Louw-Nida and the Semantic Dictionary of the Greek New Testament enter an idiom with a meaning of its own as one of the meanings of a word, with the phrase recorded beside it. Macula Greek repeats an idiom's Louw-Nida number on some of the idiom's words, not all, and holds figure-of-speech tags taken from the unfoldingWord translation notes. STEPBible joins a tag to the next word with "+". No dataset studied records a multi-word expression as one unit, with its exact span and its own meaning.

**Words are not concepts.** As the British Academy memoir of Barr and the essays of Christoph Heilig and Michael Aubrey report, Barr showed that the theological dictionaries confused words with concepts: they read the whole of a concept into every use of a word, and they used a word's root or history to decide its meaning in a passage. Heilig also judges Barr mistaken in several of his basic assumptions. Moisés Silva found the concept headings of the first New International Dictionary of New Testament Theology "not true semantic fields". His revision arranges its articles by word and keeps the concepts in a separate list, joined to the words by links. Studies of titles distinguish a title "from common nouns and names".

**Correspondence between languages is not sameness of meaning.** The Septuagint shows which Greek word stood opposite which Hebrew word. Edwin Hatch inferred in 1889 that a Greek word used uniformly for a Hebrew word had taken on its meaning. The translators of the New English Translation of the Septuagint hold that its Greek words "normally mean what they mean in Greek", and let the Hebrew decide only where the context does not. Takamitsu Muraoka keeps the two questions in two works: his lexicon states what the Greek word means, and his index states which Hebrew word it renders.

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

An occurrence is assigned to a sense, never only to a word. An occurrence is one word at one position in a verse of the fixed edition: the Westminster Leningrad Codex with the Open Scriptures Hebrew Bible for the Old Testament, and the Society of Biblical Literature Greek New Testament for the New. Strong's numbers and other identifiers serve to find a word and to check the matrix against other datasets. They never stand for a sense.

Each sense is stated by a definition: one plain sentence that says what the word means where Scripture uses it in this sense. The definition is at least as specific as any English gloss for it. Glosses are recorded separately, as aids to translation.

A figurative use of a word is recorded as such and linked to the sense it extends. It becomes a new sense only where the extended use has become a meaning of its own, and the record says which it is.

Each sense records the grammatical settings in which it occurs, with the occurrences that show them: for a verb, its stem and the kind of subject and object it takes; for any word, the prepositions and constructions it occurs with.

The setting of a use is recorded apart from the sense. One sense can occur in many settings, such as worship, war or trade. The referent, the person or thing a word points to in a passage, is also recorded apart from the sense.

Senses are counted for each language and corpus, and for each author and book. A sense found in one author is not assumed in another.

A word's root and history may be recorded, but only as history. They never decide the sense of a word in a passage.

Customs, objects and institutions needed to understand a sense are recorded with the sense, apart from its definition. The sources for them aid the understanding of language and culture only, under the source hierarchy.

## How senses are drawn and occurrences assigned

The senses of a word are drawn from reading the passages where it occurs, never copied from a lexicon. The work on each word proceeds in this order.

1. **Reading every occurrence.** A word analyst reads every passage in the 66 books where the word occurs, in the original language and with enough context to judge what it means there.
2. **Drafting the outline of senses.** From that reading the analyst writes the outline of senses: as few senses as the uses require and as many as they show, each with its definition and glosses. The outline has at most two levels, a sense and the uses that extend it.
3. **Assigning every occurrence.** The analyst assigns every occurrence to one sense and writes the reason in a sentence. Where the analyst cannot decide, the occurrence is assigned to every sense that remains open, marked as undecided, with the reason. An undecided case is never hidden and never forced.
4. **Comparing with other lexicons.** Only after the outline is drafted does the analyst compare it with the open lexicons and datasets: Abbott-Smith and Thayer for Greek, Brown-Driver-Briggs for Hebrew, the Semantic Dictionaries of the United Bible Societies, and STEPBible's divided meanings. Each sense records the corresponding section or code in each work, and every agreement and disagreement can be seen. No outside code becomes a key of the matrix, and no outside assignment is taken over without reading.
5. **Confirmation in the reading of each book.** When the analysts of a book read it, they check the sense assigned to each word in that book. A disagreement is entered in the book's running log with its reason, and the word's record keeps both views until the council decides. The decision, its reason and the earlier view are all kept.

Scripts find the occurrences of a word and check that every occurrence has been assigned. They make no judgement of meaning.

## The entry of a word

Each word has one entry, laid out in this order.

1. **Heading.** The lemma, its transliteration, its part of speech, a short line of glosses, its root with a link to the root's other words, and the number of its occurrences in the fixed edition. Strong's number and other identifiers appear in a note, for finding the word only.
2. **Outline of senses.** A short numbered list. Each sense gives its definition, its glosses and its number of occurrences. The outline is the only statement of the word's meaning in the entry: the matrix does not stack other works' accounts beside it.
3. **Occurrences, grouped by sense.** Under the heading of each sense, every occurrence assigned to it, grouped by book in canonical order with a count for each book. Each occurrence shows its reference, a short span of the original with the word marked, the word-for-word English of that span, and the reason for the assignment on request; the full verse opens from the reference. Occurrences undecided between senses appear under each open sense, marked as undecided and naming the other senses. Every list is complete. A long list is shown in pages, and the page says how many occurrences remain.
4. **Expressions.** Every expression in which the word takes part, each with its meaning, its number of occurrences and a link to its own entry. These occurrences are not listed among the senses of the word alone.
5. **Related words.** Each related word is listed under the name of its relation: same root (a relation of form, not of meaning), near in meaning (a sense of this word whose meaning lies close to a sense of the other word, with the reason), and counterpart in the other language (the words that stand opposite this word where the Septuagint renders the Hebrew or the New Testament quotes the Old, with the count of each).
6. **Comparison with other lexicons.** For each sense, the corresponding section or code in each open work consulted, shown as a note.
7. **Record.** The history of the entry: every version of the outline and of every assignment, with who made it, when, and why.

An expression's entry follows the same order, with the meaning of the whole in place of the word's senses and the literal sense of its words recorded apart from it.

## How a word in a passage is linked

A link from a word makes sense only if the reader can tell why the other passage appears. Every link from a word therefore names its kind, and the kinds are these.

1. **This use.** A click on a word in a passage opens its entry at the sense assigned to that occurrence, with the definition, and with that occurrence marked. If the word belongs to an expression, the expression's entry opens first, and the entry of the single word is one step further.
2. **Same sense.** The first list shown is every other occurrence of the same word in the same sense. This is the main link of the matrix from a word.
3. **All senses.** One step widens the view to the whole entry: every sense of the word, each with its own list.
4. **Same expression.** Every other occurrence of the expression, grouped by the senses of the expression.
5. **Related words.** The related words of the entry, each with its named relation.
6. **Concept.** Each concept to which this occurrence is linked, with the basis of the link.

No link is made between two uses of a word because they share a Strong's number, an English rendering, an inflected form, a neighbouring place in the alphabet, or a theme assigned without a stated basis. Sharing a sense does not make a textual link between two passages. A textual link between passages is recorded only with its own spans at both ends and its own justification.

## Expressions and idioms

An expression with a meaning of its own has an entry of its own. The analyst judges by reading whether a combination of words carries a meaning that is not the sum of its words. The marks that scholars use are aids to that judgement, not a test: the meaning of the whole differs from what its words say, the words are used together as a unit, and the use is conventional. That the wording resists change is evidence, not a condition. Noun phrases, construct chains and prepositional phrases can be expressions, as well as phrases built on a verb.

The entry states the meaning of the whole as a definition. It also records the literal sense of the words, labelled as literal and kept apart from the meaning of the whole. Each occurrence of the expression is assigned to a sense of the expression, as for a word. The words inside an occurrence of an expression are not given their own senses as if the expression were their sum. The entry of each word points to the expressions it takes part in, and the entry of each expression points to its words.

One expression may have several wordings. All of them are recorded under the one expression, with the exact wording of each and the places where it occurs. For each expression the record answers four questions. Which forms occur, and where? How does the wording of the forms differ? Does the sense differ between the forms? What is the sense in each passage? Related expressions are linked to one another, never merged, and the record says how they differ.

Where it helps the reader to understand a figure, the kind of figure is named: for example metaphor, metonymy, synecdoche, hyperbole or personification. The name describes the figure. It is not a label required on every occurrence.

Every occurrence of an expression is recorded on the original text as an exact span of words. The span may be broken by other words. The list of occurrences is complete, never a sample.

## Images

An image is recorded as a unit of its own, apart from idioms. Its entry gathers the passages that use the image, whatever words carry it, and names the original words that carry it in each passage. For each use, the entry states the concrete thing and what it stands for there. One image may stand for different things in different places, and the context decides whether a use is literal or figurative.

## Titles and names

A title is a unit of its own, apart from the words that form it. Its meaning is drawn from the passages where it is used and from what it does in them. A title is kept apart from any concept associated with it, and no set of ideas is attached to it in advance. For each occurrence the record distinguishes what the title means from whom it designates.

The matrix distinguishes a proper name, a common word used to designate someone, a fixed designation of more than one word, and a descriptive identification such as "son of" or "wife of".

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

From any passage the matrix shows the sense of each word, and every expression, title, image, referent and concept recorded in it. A click on a word opens its entry at the sense it has in that passage and lists first the other uses in the same sense. From any word or expression the matrix shows every occurrence, grouped by sense. Every link names its kind. Every cross-reference runs both ways, and none points to a record that does not exist.

## Sources

Every source below was read from its copy in the project's source library, `/mnt/project-files/sources/`, whose index gives the local copy of each address.

How glossaries and lexicons present a word (R6)
- Bible Hub: [Strong's Greek 3056](https://biblehub.com/greek/3056.htm); [concordance for 3056](https://biblehub.com/greek/strongs_3056.htm); [Strong's Hebrew 1697](https://biblehub.com/hebrew/1697.htm); [concordance for 1697](https://biblehub.com/hebrew/strongs_1697.htm); [John 1:1, text analysis](https://biblehub.com/text/john/1-1.htm).
- Blue Letter Bible: [lexicon G3056](https://www.blueletterbible.org/lexicon/g3056/kjv/tr/0-1/); [lexicon H1697](https://www.blueletterbible.org/lexicon/h1697/kjv/wlc/0-1/); [guide to Brown-Driver-Briggs](https://www.blueletterbible.org/assets/pdf/BLB_Brown-Driver-Briggs_Guide.pdf).
- STEPBible: [STEPBible-Data](https://github.com/STEPBible/STEPBible-Data); ["Disambiguated Tagging in STEPBible", text export](https://docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/export?format=txt); [Instone-Brewer, *HIPHIL Novum* 5.2 (2019)](https://tidsskrift.dk/hiphilnovum/article/view/142739).
- Abbott-Smith, *A Manual Greek Lexicon of the New Testament*, encoded edition: [translatable-exegetical-tools/Abbott-Smith](https://github.com/translatable-exegetical-tools/Abbott-Smith).
- Brown-Driver-Briggs, Open Scriptures encoding: [BrownDriverBriggs.xml](https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml).
- United Bible Societies, Semantic Dictionaries of Biblical Hebrew and of the Greek New Testament, open release: [ubsicap/ubs-open-license](https://github.com/ubsicap/ubs-open-license).
- Clear Bible: [Macula Greek](https://github.com/Clear-Bible/macula-greek); [Macula Hebrew](https://github.com/Clear-Bible/macula-hebrew); [Macula Greek word-sense readme](https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/Clear/wordsense/README.md).
- unfoldingWord: [Translation Words, "word of God"](https://git.door43.org/unfoldingWord/en_tw/raw/branch/master/bible/kt/wordofgod.md); [Translation Words Links for John](https://git.door43.org/unfoldingWord/en_twl/raw/branch/master/twl_JHN.tsv).

Lexicons and the theory of definition (R1)
- [de Blois, "Towards a New Dictionary of Biblical Hebrew Based on Semantic Domains"](https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20%28Reinier%20de%20Blois%29%20nn%20doi.pdf); [van der Merwe, *Biblica* 87 (2006)](https://www.bsw.org/biblica/vol-87-2006/lexical-meaning-in-biblical-hebrew-and-cognitive-semantics-a-case-study/97/).
- [Hess, review of Koehler-Baumgartner, *Themelios* 21.2](https://www.thegospelcoalition.org/themelios/review/the-hebrew-and-aramaic-lexicon-of-the-old-testament/).
- [Danker, *Concise Greek-English Lexicon*, preface and sample pages](https://chicagoreference.com/Misc/Chicago/9780226136158_preface.pdf); [Poythress, *Journal of the Evangelical Theological Society* 44.2 (2001)](https://etsjets.org/wp-content/uploads/2010/06/files_JETS-PDFs_44_44-2_44-2-PP285-296_JETS.pdf); [Poythress, *Journal of the Evangelical Theological Society* 45.1 (2002)](https://etsjets.org/wp-content/uploads/2010/06/files_JETS-PDFs_45_45-1_45-1-PP125-131_JETS.pdf); [Haines-Eitzen, review of Bauer-Danker, *Electronic Antiquity* 6.1](https://scholar.lib.vt.edu/ejournals/ElAnt/V6N1/haines.html).
- [Vorster, *HTS Teologiese Studies* 47.1 (1991)](https://hts.org.za/index.php/hts/article/download/2349/4163).
- [Cambridge Greek Lexicon, project introduction](https://www.classics.cam.ac.uk/research/projects/glp/introduction); [Huitink and Nijk, review, *Bryn Mawr Classical Review* 2022.02.39](https://bmcr.brynmawr.edu/?p=64632).
- [Shaw, review of Muraoka's lexicon, *Bryn Mawr Classical Review* 2010.04.20](https://bmcr.brynmawr.edu/?p=27369); [Abram K-J, review of Muraoka's lexicon, 2021](https://abramkj.com/2021/12/04/muraoka-gels-review/).
- [Hegg, "Pitfalls in Using Strong's Numbers"](https://torahresource.com/article/pitfalls-in-using-strongs-numbers/).

Expressions, idioms, figures and images (R2)
- [Bullinger, *Figures of Speech Used in the Bible* (1898)](https://archive.org/details/figuresofspeechu00bull/figuresofspeechu00bull).
- [van den Heever, *Idioms in Biblical Hebrew*, dissertation, Stellenbosch, 2013](https://scholar.sun.ac.za/server/api/core/bitstreams/e5a036bf-3fa4-465d-a4c3-d41a5b0db4a1/content).
- unfoldingWord: [*Translation Academy*, Translate section](https://door43.org/u/pjoakes/en_ta/master/03-translate.html); [tab-separated format specification](https://forum.door43.org/t/parascriptural-tab-separated-value-format-specification-v2/870).
- [*Themelios* review of the *Dictionary of Biblical Imagery*](https://www.thegospelcoalition.org/themelios/review/dictionary-of-biblical-imagery/).

Words and concepts, titles and names (R3)
- [Nicholson and Barton, memoir of James Barr, *Proceedings of the British Academy* 153](https://www.thebritishacademy.ac.uk/documents/1676/153p025.pdf); [Heilig, "Lexical Semantics and Lexicography"](https://www.logos.com/grow/lexical-semantics-and-lexicography/); [Aubrey, "The Historical Context of Theological Lexicons and James Barr"](https://koine-greek.com/2017/05/17/the-historical-context-of-theological-lexicons-and-james-barr/).
- [Silva, Zondervan Academic, 2014](https://zondervanacademic.com/blog/why-biblical-dictionaries-are-a-mixed-blessing-new-nidntte-introduction); [Silva, "A Personal Note"](https://www.logos.com/grow/moises-silva-writes-a-personal-note-about-the-new-international-dictionary-of-new-testament-theology-and-exegesis/); [Naselli, review, *Themelios* 40.1](https://www.thegospelcoalition.org/themelios/review/new-international-dictionary-of-new-testament-theology-and-exegesis/).
- [Davis, "The Value of Christological Titles", *New Testament Studies*, abstract](https://cambridge.org/core/services/aop-cambridge-core/content/view/0702A21419AC13A39B3634AEC6051628/S0028688523000486a.pdf/the-value-of-christological-titles-in-conversation-with-leander-keck.pdf).
- [Nave's Topical Bible, Christian Classics Ethereal Library](https://ccel.org/ccel/nave/bible).
- [Theographic Bible Metadata, field documentation](https://raw.githubusercontent.com/robertrouse/theographic-bible-metadata/master/docs/json-fields-documentation.md).

Across languages and corpora (R4)
- [Kraft and Tov, draft introduction to Hatch-Redpath (1997)](https://ccat.sas.upenn.edu/gopher/other/journals/kraftpub/LXX-OG/IntroHR); [Hatch, *Essays in Biblical Greek* (1889)](https://gospelstudies.org.uk/biblicalstudies/pdf/e-books/hatch_edwin/essays-in-biblical-greek_hatch.pdf).
- [Abram K-J, review of Muraoka's *Two-way Index*](https://abramkj.com/2013/10/02/review-of-a-greek-hebrewaramaic-two-way-index-to-the-septuagint-by-t-muraoka/); [Orion Center record of the *Two-way Index*](https://orion-bibliography.huji.ac.il/index.php/node/55825).
- CATSS: [project page](https://ccat.sas.upenn.edu/rak/catss.html); [parallel text readme](https://ccat.sas.upenn.edu/gopher/text/religion/biblical/parallel/00.ReadReParallel.txt).
- [Tov, "Some Thoughts on a Lexicon of the LXX", *BIOSCS* 9 (1976)](https://septuaginta.uni-goettingen.de/static/ioscs/pdf/volumes/bioscs9.pdf).
- [New English Translation of the Septuagint, "To the Reader"](https://ccat.sas.upenn.edu/nets/intro/text.html).
- [Beale and Carson, *Commentary on the New Testament Use of the Old Testament*, introduction](https://en.gospeltranslations.org/wiki/Commentary_on_the_New_Testament_Use_of_the_Old_Testament/_Introduction).

**Not consulted.** The project owns none of these copyrighted works, and none was read: Bauer-Danker, Koehler-Baumgartner, the Dictionary of Classical Hebrew, Louw-Nida, Muraoka's lexicon and indexes, Lust-Eynikel-Hauspie, the Cambridge Greek Lexicon, the theological dictionaries, the *Dictionary of Biblical Imagery*, and the books of Barr, Silva, Carson, John A. L. Lee and Tryggve Mettinger. What this specification says of them is what the named sources above report. These sources could not be downloaded in full, or the saved copy holds a site's security check instead of the source, and they are unread: Lee's 2004 chapter, the reviews in *Andrews University Seminary Studies* (1996, 1999, 2004), Taylor's review of Lust-Eynikel-Hauspie, Swanson's 1998 thesis, Rösel's essay, Tooman on the Theological Dictionary of the Old Testament, and the pages listed as not downloaded in the library's index.
