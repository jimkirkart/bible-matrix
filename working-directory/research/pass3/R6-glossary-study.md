# R6. How existing glossaries and lexicons present a word and link its uses: a study of λόγος and דָּבָר

Pass 3, phase 1, research report R6. Written under the brief `working-directory/instructions/pass3/BRIEF-phase1-glossary-study.md`.

## 0. Purpose, sample words, sources and limits

**Purpose.** The Holy Bible matrix lets a reader click a word in a passage and see the other passages that use it. In the earlier passes every use of a dictionary word was lumped together, so the links made no sense to a reader. This report describes, field by field, how existing works present one word and its uses, so that the project can design its own method of linking. It reports what each work does. It interprets no passage of Scripture and chooses between no readings.

**Sample words.** The two words are fixed by the brief:

- λόγος (*logos*, "word, saying, account"), Strong's number G3056, the word in John 1:1. The project director gave its Bible Hub entry, https://biblehub.com/greek/3056.htm, as an example of an organised entry.
- דָּבָר (*dābār*, "word, matter, thing"), Strong's number H1697.

**Sources.** Every source was read from its local copy in the shared library, `/mnt/project-files/sources/`. The addresses below are the original addresses. Four addresses not yet in the library were downloaded once with curl, saved under their host and path, and added to `INDEX.md`:

- https://biblehub.com/greek/logos_3056.htm (the Bible Hub page for the single form λόγος);
- https://docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/export?format=txt (the plain-text export of STEPBible's own document "Disambiguated Tagging in STEPBible"; the copy already in the library, at the address ending `/preview`, holds only a notice that JavaScript is required);
- https://git.door43.org/unfoldingWord/en_tw/raw/branch/master/bible/kt/wordofgod.md (the unfoldingWord Translation Words article that covers λόγος and דָּבָר);
- https://git.door43.org/unfoldingWord/en_twl/raw/branch/master/twl_JHN.tsv (the unfoldingWord Translation Words Links for John).

One further attempt, https://biblehub.com/hebrew/dabar_1697.htm, returned "404 Not Found"; the error page was not kept and no row was added. Bible Hub's form pages for דָּבָר have other names (for example `haddavar_1697.htm`), and none of them was downloaded.

**Counts.** Where this report gives a number of references (for example, how many verses an outline cites), the number is a tally made by machine over the local copy and is marked "about" where the tally depends on how references are written. The judgements about what each entry does were made by reading the entries.

**Limits.**

- Several pages build part of their content with JavaScript, so the saved copy lacks it. The STEPBible page saved in the library holds the verse list but not the side panel that shows the lexicon entry. What this report says about that side panel comes from STEPBible's own document on its tagging, not from the panel itself.
- The saved Bible Hub concordance pages stop at 300 entries (see 1.2).
- The Liddell-Scott-Jones file of the Perseus project in the library covers only the letter beta (it holds entries from βα to βωξ). The entry λόγος was therefore read in STEPBible's formatted edition of Liddell-Scott-Jones, which is in the library's STEPBible-Data clone. The Perseus web pages for λόγος are recorded in `INDEX.md` as not downloaded (HTTP 403).
- The Macula Hebrew word-by-word table in the library is a Git Large File Storage pointer, not the data. The Macula Hebrew fields are described from the one data file that is present (Genesis 1), which contains no occurrence of דָּבָר.
- The paid lexicons (Bauer-Danker, Koehler-Baumgartner, the Dictionary of Classical Hebrew) are not open and were not consulted.

---

## Part 1. The works, one by one

Each work is described under the eight headings of the brief:
(1) identification; (2) meaning; (3) how uses are listed; (4) verse text; (5) phrases and idioms; (6) related words; (7) moving between verse and entry; (8) what helps or hinders finding a use or sense.

### 1.1 The Bible Hub lexicon page (the director's example)

**What it is.** One web page per Strong's number that stacks several older and newer works, one after another: https://biblehub.com/greek/3056.htm and https://biblehub.com/hebrew/1697.htm (local copies `sources/biblehub.com/greek/3056.htm`, `sources/biblehub.com/hebrew/1697.htm`). In order down the page the reader sees: a "Lexical Summary"; "Strong's Exhaustive Concordance"; for Greek only, "HELPS Word-studies"; "NAS Exhaustive Concordance"; a full lexicon (Thayer's Greek Lexicon for λόγος, Brown-Driver-Briggs for דָּבָר); a "Topical Lexicon"; "Forms and Transliterations"; and the first entries of the "Englishman's Concordance". The layers are described separately below because each does something different.

**(1) Identification.** The Lexical Summary gives, in labelled fields: the headword with a short gloss line ("logos: Word, speech, message, account, reason, doctrine"; "dabar: Word, matter, thing, speech, command, promise"); "Original Word" (λόγος; דָבָר); "Part of Speech" ("Noun, Masculine"); "Transliteration"; "Pronunciation" (LO-gos; dah-VAHR); "Phonetic Spelling" (log'-os; daw-baw'); and the Strong's number in the page title and navigation ("◄ 3056. logos ►", which steps to the neighbouring numbers). "Word Origin" links to the source word: λέγω (*legō*, "to say"), G3004; דָּבַר (*dābar*, "to speak"), H1696.

**(2) Meaning.** The page gives meaning in six separate layers, each from a different work, with no attempt to reconcile them:

- *Lexical Summary.* A numbered list taken from Strong's definition. For λόγος, four items: "something said (including the thought)", "(by implication) a topic ... also reasoning ... or motive", "(by extension) a computation", "(specially, with the article in John) the Divine Expression (i.e. Christ)". For דָּבָר, three items: "a word", "(by implication) a matter (as spoken of) or thing", "(adverbially) a cause". Two lists follow: every King James Version (KJV) rendering, and the main New American Standard Bible (NASB) renderings.
- *Strong's Exhaustive Concordance.* The same definition as one sentence, then the full list of KJV renderings. Strong's marks renderings that translate a phrase rather than the word alone with "X" and "+" (for example "+ none of these things move me").
- *HELPS Word-studies* (Greek only). A paragraph of a few sentences. It states a count ("used 330 times in the NT", that is, the New Testament).
- *NAS Exhaustive Concordance.* "Word Origin", a one-line "Definition" ("a word (as embodying an idea), a statement, a speech"; "speech, word"), and "NASB Translation": every English rendering in the NASB with its count, in alphabetical order, for example "statement (18) ... word (179), words (61)" for λόγος and "matter (45) ... word (454), words (375)" for דָּבָר. The renderings are plain text, not links.
- *Thayer's Greek Lexicon* (λόγος) or *Brown-Driver-Briggs* (דָּבָר). The full lexicon article. Thayer's outline has three top divisions (I, "As respects speech"; II, "Its use as respects the mind alone"; III, the use in "the writings of John"), seven numbered senses under I and six under II, lettered subdivisions, and Greek-letter sub-subdivisions under I.2.b (α to ε), so four levels. Brown-Driver-Briggs opens with counts of each form ("Genesis 18:14 446t.", that is, 446 times), then has four Roman divisions (I, "speech, discourse, saying, word, as the sum of that which is spoken"; II, "saying, utterance, sentence"; III, "a word, words"; IV, "matter, affair, thing about which one speaks"), numbered senses (eight under IV), and lettered subdivisions, so up to four levels.
- *Topical Lexicon.* An essay under thematic headings. For λόγος the headings include "The Spoken Word in Human Interaction", "Logos in the Gospel of John", "Growth of the Word in Acts", "Pauline Theology of the Word" and "Practical Ministry Implications". For דָּבָר they include "Foundational Significance of 'The Word of the LORD'" and "Instrument of Creation and Sovereign Decree". It quotes verses in English and gives its own counts ("The 331 New Testament occurrences"; דָּבָר "appearing approximately 1,441 times").

**(3) How uses are listed.**

- *Thayer and Brown-Driver-Briggs* list a selection of uses, grouped by sense, each reference placed under the heading for the sense the lexicographer judged it to have. Details in Part 2.
- *Topical Lexicon* lists a selection grouped by theme, which mixes book, theme and doctrine.
- *Forms and Transliterations* lists the inflected forms with a count for each ("λόγον — 130 Occ.", "דְּבַר ... 272 Occ." in transliteration), each a link to a form page (1.2).
- *Englishman's Concordance* shows only the first entries in canonical order (on the saved pages, 25 for λόγος, from Matthew 5:32 to Matthew 19:22, and 25 for דָּבָר, from Genesis 11:1 to Genesis 24:52), then the link to the full concordance page (1.2).
- *NAS Exhaustive* groups the uses by English rendering, but gives only counts, not the verses.

**(4) Verse text.** Thayer and Brown-Driver-Briggs give a reference, often with the Greek or Hebrew phrase around the word and an English rendering of the phrase, but not the verse. The Topical Lexicon quotes part of a verse in English for each reference it cites. The concordance excerpt shows short snippets (see 1.2).

**(5) Phrases and idioms.** Thayer and Brown-Driver-Briggs set phrases inside the sense to which they belong, in the original language, with an English rendering. Examples from Thayer: λόγον διδόναι (*logon didonai*, "to give or render an account") under II.4; τίνι λόγῳ (*tini logō*, "for what reason? why?") under II.6. Examples from Brown-Driver-Briggs: עַל דְּבַר (*ʿal dĕbar*, "because of, for the sake of") under IV.8; עֶרְוַת דָּבָר (*ʿerwat dābār*, literally "nakedness of a thing", "unclean or unseemly thing") under IV.6; the formula "then the word of Yahweh came unto" under I.2.a. Strong's marks phrases only by its "X" and "+" signs in the list of KJV renderings, without saying where they occur. The Topical Lexicon gives a phrase a heading of its own where it chooses to (for example "the word of the LORD" for דָּבָר).

**(6) Related words.** "Word Origin" links the source word (G3004, H1696). Thayer names related and contrasted Greek words inside the article (ῥῆμα, *rhēma*, "word, saying"; ἔπος, *epos*, "word") and states the Hebrew words the Septuagint (the Greek translation of the Old Testament) renders by λόγος ("the Sept. especially for דָּבָר, also for אֹמֶר and מִלָּה", that is, *dābār*, *ʾōmer* "saying" and *millâ* "word"). The page offers no separate field for synonyms or for the Greek or Hebrew counterpart, and these names are not linked to their own entries on the saved pages.

**(7) Verse to entry and back.** From a verse: Bible Hub's "Text Analysis" page (https://biblehub.com/text/john/1-1.htm) and its interlinear page (https://biblehub.com/interlinear/john/1-1.htm) set out the verse word by word. Each word carries three links: the Strong's number ("3056") opens this lexicon page; "[e]" opens the Englishman's Concordance for the number; and the transliterated word ("Logos") opens the page for that inflected form. From the entry back to verses: every reference in Thayer's article links to the interlinear page of that verse (for example `/interlinear/hebrews/12-19.htm`), and every reference in the Topical Lexicon links to the verse page.

**(8) Ease of use.** What helps: everything about the word is on one page; Thayer's and Brown-Driver-Briggs's numbered outlines let a reader go to a sense and see verses that illustrate it; the NASB rendering counts show at a glance how a modern translation spreads the word. What hinders: the six layers give six different accounts of the meaning, numbered differently, with no cross-reference between them, so a reader cannot tell which numbered item of the summary matches which division of Thayer; the counts disagree (330 in HELPS, 331 in the Topical Lexicon); the sense outline does not cite every verse, so a reader who arrives from a verse that the outline does not cite cannot find which sense it was given; and the long Thayer article, printed as running text with Greek and Latin abbreviations ("Rec.", "L T Tr WH"), is hard to scan.

### 1.2 Bible Hub's concordance pages: "Englishman's Concordance" and the form pages

**What they are.** https://biblehub.com/greek/strongs_3056.htm and https://biblehub.com/hebrew/strongs_1697.htm list the occurrences of a Strong's number. https://biblehub.com/greek/logos_3056.htm lists the occurrences of a single inflected form (λόγος, nominative singular).

**(1) Identification.** Number, lemma, transliteration and total in the title: "3056. λόγος (logos) — 331 Occurrences"; "1697. דָּבָר (dabar) — 1441 Occurrences".

**(2) Meaning.** None. The page gives no sense.

**(3) How uses are listed.** All uses in canonical order, not grouped by sense, rendering or book. The saved page for λόγος holds 300 entries, from Matthew 5:32 to 1 Peter 3:15, and the saved page for דָּבָר holds 300 entries, from Genesis 11:1 to Judges 11:28; no link to the remaining entries was found in either copy. The form page groups by inflected form: the λόγος page lists that form's 69 occurrences (the saved copy shows 68 entries, ending at Revelation 19:13), and the foot of the page links each of the eight forms with its count, plus an "Additional Entries" list of neighbouring words in alphabetical order (λογισμός, *logismos*, "reasoning"; λόγχη, *lonchē*, "spear"; λοιδορέω, *loidoreō*, "to revile"), which are related only by spelling.

**(4) Verse text.** Each entry shows the reference with the parsing code (for example "N-GMS", noun genitive masculine singular, with its expansion on hover), then four short snippets of three to eight words each: "GRK" or "HEB" (the original around the word, with the word in bold), "NAS", "KJV", and "INT" (a word-for-word English line). The whole verse is not shown.

**(5) Phrases.** Not marked. A phrase is visible only where it falls inside the snippet.

**(6) Related words.** Only the alphabetical "Additional Entries".

**(7) Navigation.** Each reference links to the verse's Text Analysis page; the "GRK" or "HEB" label links to the interlinear chapter; "KJV" and "NAS" link to the chapter in those versions.

**(8) Ease of use.** What helps: the snippet in two English versions shows at once how each use was rendered, so a reader can scan for a rendering such as "account" or "matter". What hinders: no sense is shown, so a reader looking for one sense must read every snippet; the list is cut at 300 on the saved pages; and the form pages group uses by grammatical form, which does not correspond to sense.

### 1.3 Blue Letter Bible lexicon page

**What it is.** https://www.blueletterbible.org/lexicon/g3056/kjv/tr/0-1/ and https://www.blueletterbible.org/lexicon/h1697/kjv/wlc/0-1/ (local copies under `sources/www.blueletterbible.org/lexicon/`). One page per Strong's number, with a paged concordance at the foot.

**(1) Identification.** Headword; "Transliteration" (logos; dāḇār) with a link to the key; "Pronunciation" (log'-os; daw-baw') with an audio "Listen" link; "Part of Speech" ("masculine noun"); "Root Word (Etymology)" with link ("From λέγω (G3004)"; "From דָּבַר (H1696)"). For λόγος, "Greek Inflections" gives the count of each form in three texts: "mGNT 330x in 8 unique form(s)", "TR 330x in 9 unique form(s)", "LXX 943x in 8 unique form(s)" (the Textus Receptus, the Morphological Greek New Testament, and the Septuagint).

**(2) Meaning.** In order: "Dictionary Aids" (for λόγος: a link to Vine's Expository Dictionary, a reference to the Theological Dictionary of the New Testament, "TDNT Reference: 4:69,505", and three sections of Trench's *Synonyms of the New Testament*; for דָּבָר: "TWOT Reference: 399a", the Theological Wordbook of the Old Testament); "Strong's Definitions"; "KJV Translation Count", the renderings grouped with counts ("word (218x), saying (50x), account (8x), speech (8x), Word (Christ) (7x) ... miscellaneous (32x)"; for דָּבָר "word (807x), thing (231x), matter (63x), acts (51x), chronicles (38x) ..."); "Outline of Biblical Usage", an indented outline with no references (for λόγος it follows Thayer's divisions in short phrases; for דָּבָר it has one line and four sub-lines, "speech", "saying, utterance", "word, words", "business, occupation, acts, matter, case, something, manner (by extension)"); then the full Thayer's (Greek) or Brown-Driver-Briggs and Gesenius (Hebrew) article.

**(3) How uses are listed.** The full lexicon article lists a selection by sense, as on Bible Hub. Below it, a "Scripture Index" ("Jump to Scripture Index") lists every reference the lexicon article cites, grouped by book. The "Concordance Results" list all occurrences in canonical order, paged: "occurs 330 times in 316 verses in the TR Greek. Page 1 / 7 (Mat 5:32–Mar 12:13)"; "occurs 1,455 times in 1,290 verses in the WLC Hebrew. Page 1 / 26" (WLC is the Westminster Leningrad Codex). The concordance can be switched to other versions and, for λόγος, to the Septuagint ("View OT results in the LXX Greek concordance").

**(4) Verse text.** The concordance shows the whole verse in the KJV, with a Strong's number after each English word; the word searched for is marked.

**(5) Phrases.** As in the lexicon articles. The KJV count groups phrase renderings under "miscellaneous".

**(6) Related words.** The root word link; Trench's *Synonyms* for λόγος (sections "λαλέω, λέγω (λαλιά, λόγος)", "φωνή, λόγος" and "λόγος, μῦθος", that is *laleō*, "to speak", *legō*, "to say", *lalia*, "talk", *phōnē*, "voice", *mythos*, "tale"); and the Septuagint link. No Hebrew counterpart field for λόγος beyond what Thayer says.

**(7) Navigation.** Every Strong's number in every concordance verse links to its lexicon page, so a reader can move from any word of a listed verse to its entry. Each reference links to the verse page, and "Tools" opens the interlinear. Blue Letter Bible's guide to its Brown-Driver-Briggs edition states that "Only Scripture entries that contain the Strong's number are linked in the entry" (https://www.blueletterbible.org/assets/pdf/BLB_Brown-Driver-Briggs_Guide.pdf).

**(8) Ease of use.** What helps: the full verse with numbers lets a reader see the word in context and step to any other word; the Scripture Index lets a reader check whether a given verse is cited in the lexicon article. What hinders: the "Outline of Biblical Usage", which is the most visible statement of meaning, carries no references at all, so it cannot be used to find uses; the concordance is in canonical order across 7 or 26 pages; and the counts differ from Bible Hub's (330 against 331; 1,455 against 1,441; Brown-Driver-Briggs itself says 1439).

### 1.4 STEPBible: the search page, the brief lexicons, and the disambiguated tagging

**What it is.** STEPBible, made by Tyndale House, Cambridge. Three parts were read: the search page https://www.stepbible.org/?q=strong=G3056 (local copy `sources/www.stepbible.org/index.html__q%3Dstrong%3DG3056`); the open data in https://github.com/STEPBible/STEPBible-Data (the brief lexicons TBESG for Greek and TBESH for Hebrew, the formatted Liddell-Scott-Jones TFLSJ, and the tagged texts TAGNT for the Greek New Testament and TAHOT for the Hebrew Old Testament); and STEPBible's document "Disambiguated Tagging in STEPBible" (the plain-text export named in section 0).

**(1) Identification.** In the data: the extended Strong's number (eStrong), the disambiguated number (dStrong), the unified number (uStrong), the lemma, a transliteration (logos; da.var), a short grammatical code ("G:N-M", Greek noun masculine; "H:N-M") and a gloss ("word").

**(2) Meaning.** For λόγος, TBESG gives the Abbott-Smith article (1.5), with the references made into links. For דָּבָר, TBESH gives a short outline from the Abridged Brown-Driver-Briggs ("1) speech, word, speaking, thing / 1a) speech / 1b) saying, utterance / 1c) word, words / 1d) business, occupation, acts, matter, case, something, manner (by extension)"). TBESH also splits דָּבָר into numbered "meanings", each with its own number and gloss: H1697G "word" (the general entry, glossed "word/speech/command"), H1697H "word: speaking", H1697I "word: thing" ("thing/matter"), H1697J "word: promised" ("promised/duty"), H1697K "word: deed", H1697L "word: case", H1697M "word: because", H1697N "word: portion", and H1697O "Chronicles" (the title). λόγος has a single number, G3056, with no split.

**(3) How uses are listed.** The search page lists all uses, verse by verse, in canonical order ("317 verses"), with "Sort by Scripture | Word". The saved copy holds the first 60 verses (to Luke 4:22); the rest are loaded as the reader scrolls. In TAHOT every occurrence of דָּבָר carries one of the disambiguated numbers. A machine tally of the four TAHOT files gives about 970 occurrences tagged H1697G, 329 H1697I, 77 H1697K, 65 H1697O, 47 H1697H, 36 H1697M, 30 H1697L, 28 H1697J and 11 H1697N. STEPBible's document says that "Clicking on any of the number totals (eg "~16 x") displays all instances of that variety", so in the program a reader can list the uses of one meaning.

**(4) Verse text.** Every verse in full (English Standard Version on the saved page), with the searched word marked and each word tagged with its Strong's number and parsing.

**(5) Phrases.** Where a phrase has a distinct sense, STEPBible gives it a meaning number of its own: H1697M "because" is the use of דָּבָר in phrases such as עַל דְּבַר (*ʿal dĕbar*, "because of"); TAHOT tags Genesis 12:17 this way ("{H1697M=דָּבָר=: because»word:7_because}"). Otherwise phrases are not marked.

**(6) Related words.** The search page shows a "Related words" box of words from the same root, each with gloss and transliteration: for λόγος, "insincere (dilogos)", "learned (logios)", "oracles (logion)", "spiritual (logikos)", "thought (logismos)", "to babble (battologeō)", "to say (legō)", "wordiness (polulogia)". STEPBible's document says that, in the reading view, related words from the same root are "half-highlighted when you hover over a word". The unified number (uStrong) joins Hebrew and Aramaic forms of the same word and different spellings of the same name.

**(7) Navigation.** In the reading view, clicking a word opens a side panel with its entry; a down-arrow shows the meanings of the word; and, in STEPBible's words, "Clicking on any of the meanings ... changes the details of Meaning etc to that variety of the word". From the entry, the reader can search for the whole word or for one meaning: "Any time when you can click on an individual or a specific meaning, you can also instead click to see everyone with that name or all the meanings mixed together."

**(8) Ease of use.** What helps: a reader who clicks a word sees the meaning tagged for that place and can list only the other places with the same meaning, or widen to all uses. This is the only work studied whose link from a verse goes, by default, to the uses of the same meaning. What hinders: the meanings of דָּבָר are few and coarse (about two thirds of uses stay in the general H1697G), λόγος is not divided at all, and the counts are approximate by design (see Part 2).

### 1.5 Abbott-Smith, *A Manual Greek Lexicon of the New Testament*

**What it is.** G. Abbott-Smith's lexicon (third edition, 1937), public domain, encoded in Text Encoding Initiative (TEI) XML by the Translatable Exegetical Tools project: https://github.com/translatable-exegetical-tools/Abbott-Smith (local clone `sources/github.com/translatable-exegetical-tools/Abbott-Smith.clone/abbott-smith.tei.xml`).

**(1) Identification.** Entry key "λόγος|G3056"; a note of New Testament occurrences ("330"); the lemma with genitive and article ("-ου, ὁ"); the source word "(< λέγω)". No transliteration or pronunciation.

**(2) Meaning.** A Septuagint note ("in LXX chiefly for דָּבָר, also for אֵמֶר, מִלָּה, etc."; each Hebrew word carries its Strong's number in the encoding). Then a three-level outline: I, "Of that by which the inward thought is expressed" (Latin *oratio, sermo, vox, verbum*), with senses 1 to 6 ("a word", "a saying, statement, declaration", "speech, discourse", "subject-matter, hence, teaching, doctrine", "a story, tale, narrative", "matter, affair, thing"); II, "Of the inward thought itself" (Latin *ratio*), with senses 1 to 3 and lettered subdivisions ("reason", "account", "proportion, analogy"); III, "ὁ λ., the Divine Word or Logos". Glosses are marked separately from the explanation.

**(3) How uses are listed.** A selection, grouped by sense. The entry cites 119 references in all and closes most lists with "al." (*alibi*, "and elsewhere").

**(4) Verse text.** None. Short Greek phrases only.

**(5) Phrases.** Inside the sense, in Greek, with a short rendering: οὐδενὸς λ. τίμιον (*oudenos l. timion*, "not worthy of mention") under I.3; συναίρειν λ. (*synairein l.*, "to settle accounts") under II.2(b); τίνι λόγῳ under II.1(b).

**(6) Related words.** The source word; the contrasted words ἔπος, ὄνομα, ῥῆμα (*epos*, *onoma*, "name", *rhēma*) named in sense I.1; the Hebrew counterparts in the Septuagint note.

**(7) Navigation.** In the encoded edition every reference is encoded as an Open Scripture Information Standard (OSIS) reference (for example `osisRef="John.1.1"`), so software can link it to the verse. STEPBible uses this edition as its brief Greek lexicon (1.4).

**(8) Ease of use.** What helps: the outline is short and the glosses stand out, so the senses are quick to survey. What hinders: about a third of the uses are cited, and "al." gives no way to find the rest.

### 1.6 Liddell-Scott-Jones, *A Greek-English Lexicon* (in STEPBible's formatted edition)

**What it is.** The standard lexicon of all ancient Greek, read in STEPBible's "Translators Formatted full LSJ Bible lexicon" (TFLSJ), in the STEPBible-Data clone. STEPBible describes it as "edited from the Full LSJ by Tyndale House scholars ... with expansion of abbreviations and revealing examples from Greek literature on hover over dates of the earliest source".

**(1)–(2) Identification and meaning.** "λόγος, ὁ, verbal noun of λέγω". Ten Roman divisions, from "I computation, reckoning" to "X the Word or Wisdom of God, personified", with 64 headings at up to three levels (for example I.1.b).

**(3)–(4) Uses and verse text.** Citations are to Greek literature, collapsed in this edition to the century of the earliest source ("[ Refs 5th c.BC+ ]"). New Testament use is marked only as "[ NT ]" or "[ NT+4th c.BC+ ]", without the verse. No occurrence list.

**(5) Phrases.** Many phrases inside the senses, in Greek, with renderings (for example συνᾶραι λόγον μετά τινος, *synaraī logon meta tinos*, "settle accounts with", marked "[ NT ]").

**(6)–(8).** Cross-references to the senses of λέγω. A reader cannot get from this entry to any verse; it serves to show the range of the word in the language as a whole, not to find a use in Scripture.

### 1.7 Brown-Driver-Briggs in the Open Scriptures encoding

**What it is.** https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml. The entry for דָּבָר (`id="d.ai.ab"`) stands in the section of the root דבר, after the verb דָּבַר (*dābar*, "to speak") and before the other words built on the same letters, such as דֶּבֶר (*deber*, "pestilence") and דְּבוֹרָה (*dĕbôrâ*, "bee").

**What a reader sees.** "דָּבָר 1439 n.m. speech, word" and the four Roman headings with their glosses, but none of the numbered senses and none of the references: the entry is marked `status="base"`, that is, only the skeleton has been encoded. The full article is the one shown on Bible Hub and Blue Letter Bible (1.1, 1.3). The encoding shows one thing the web pages do not: Brown-Driver-Briggs arranges words under their root, so the related words of the same root are the entries around it.

### 1.8 The United Bible Societies' Semantic Dictionaries (open editions)

**What they are.** The open extracts, under the Creative Commons Attribution-ShareAlike licence, of the Semantic Dictionary of Biblical Hebrew (SDBH) and the Semantic Dictionary of the Greek New Testament (SDGNT), in https://github.com/ubsicap/ubs-open-license (local clone `sources/github.com/ubsicap/ubs-open-license.clone/dictionaries/`). The readme describes each as containing "the lexical analysis for each available entry, with definitions, glosses, all Scripture references, and lexical semantic domains". The Greek dictionary "is a revised and reformatted edition of Johannes Louw's and Eugene Nida's Greek-English Lexicon of the New Testament Based on Semantic Domains ... amplified with an exhaustive list of Scripture references for each lexical meaning, which was created and kindly made available by the Summer Institute of Linguistics (SIL)". These are data files; the field names below are the files' own.

**(1) Identification.** `Lemma`, `StrongCodes` ("G3056"; "H1697"), `PartsOfSpeech` ("noun, m."), the genitive ending (`Realizations`: "-ου"), `InLXX` (true for λόγος), and, in the Hebrew entry, `Authors` ("Enio R. Mueller").

**(2) Meaning.** A flat list of meanings (`LEXMeanings`), each with: an entry code (for λόγος, the Louw-Nida number, for example "33.98"); a domain and subdomain ("Communication" / "Speak, Talk"); a one-sentence definition (`DefinitionShort`); glosses; and comments. For λόγος there are twelve meanings, in this order:

| Code | Domain / subdomain | Definition (short) | Glosses | References |
|---|---|---|---|---|
| 33.98 | Communication / Speak, Talk | "that which has been stated or said, with primary focus upon the content of the communication" | word, saying, message, statement, question | 201 |
| 33.99 | Communication / Speak, Talk | "the act of speaking" | speaking, speech | 29 |
| 33.260 | Communication / Preach, Proclaim | "the content of what is preached about Christ or about the good news" | what is preached, gospel | 89 |
| 33.51 | Communication / Written Language | "a relatively formal and systematic treatment of a subject" | treatise, book, account | 4 |
| 33.100 | Communication / Speak, Talk | "a title for Jesus in the Gospel of John ..." | Word, Message | 6 |
| 57.228 | Possess, Transfer, Exchange / Keep Records | "a record of assets and liabilities" | account, credit, debit | 9 |
| 89.18 | Relations / Cause and/or Reason | "a reason, with the implication of some verbal formulation" | reason | 6 |
| 13.115 | Be, Become, Exist, Happen / Happen | "a happening to which one may refer" | matter, thing, event | 3 |
| 30.13 | Think / To Think, Thought | "that which is thought to be true but is not necessarily so" | appearance, to seem to be | 1 |
| 56.7 | Courts and Legal Procedures / Accusation | "a formal declaration of charges against someone in court" | charges, accusation | 1 |
| 28.25 | Know / Known | "(an idiom, literally: word runs) a message which becomes widely and rapidly known" | for a message to spread rapidly | 1 |
| 31.2 | Hold a View, Believe, Trust / Have an Opinion | "(an idiom, literally: to make of reason) to have an opinion based on some reason" | to consider, to regard | 1 |

For דָּבָר there are five meanings, two of them indented under the third: "words spoken by humans and deities and, in certain cases, written down" (glosses "words, message"; 413 references); "literally: word; hence: = a collection of words spoken by humans and deities ..." (glosses "word, words, message"; 619; its forms field reads "noun m sg"); "= any kind of object" ("thing"; 16); indented, "literally: a thing; hence: = any kind of event" ("thing, event, matter"; 360); indented again, "literally: events; hence: = a written account of important historical events" ("chronicles, annals"; 46).

**(3) How uses are listed.** All uses, each under the meaning assigned to it, as encoded word references (`BBBCCCVVVSSWWW`: book, chapter, verse, segment, word), so each reference names the exact word in the verse, not only the verse. For λόγος the twelve lists hold 351 references to 330 distinct words: every occurrence is assigned, and 18 occurrences are listed under two or three meanings (for example under both 33.98 and 33.260). For דָּבָר the five lists hold 1,454 references, each word once.

**(4) Verse text.** None in the data.

**(5) Phrases.** An idiom that has its own meaning is entered as a meaning of the word, with the phrase in the `LEXCollocations` field ("λόγος τρέχει", *logos trechei*, literally "word runs"; "λόγου ποιέομαι", *logou poieomai*, literally "to make of reason"), and its own references.

**(6) Related words.** `RelatedLemmas` (λέγω; for דָּבָר, the root דבר); comments that compare meanings of other words, with encoded links (for example, that any difference between λόγος 33.98 and ῥῆμα "would be only a matter of stylistic usage"); and the domain code, which places the meaning beside other words of the same domain in the separate domain files.

**(7) Navigation.** The data give, for every word of the text, the meaning it was assigned, so a program can go from a word in a verse to its meaning and from the meaning to all other words with that meaning. The Macula datasets (1.9) attach these meaning codes to each word of the text.

**(8) Ease of use.** What helps: every occurrence is assigned, the definition is one sentence, the meanings are few, and each meaning sits in a named domain; where an occurrence fits more than one meaning, the data says so instead of forcing a choice. What hinders: the Hebrew open entry for דָּבָר has only five broad meanings, with no meaning for the phrase "because of" or for the formula "the word of Yahweh came", which other works separate; and in this open export the domain labels of the last three meanings of דָּבָר ("Ability", "Abundance", "Scrolls") are taken from a list of codes that does not match the meanings, so they mislead a reader.

### 1.9 Clear Bible's Macula Greek and Macula Hebrew

**What they are.** Word-by-word annotated texts: https://github.com/Clear-Bible/macula-greek (read: `SBLGNT/tsv/macula-greek-SBLGNT.tsv`, the Society of Biblical Literature Greek New Testament) and https://github.com/Clear-Bible/macula-hebrew (read: the lowfat file for Genesis 1).

**What a reader sees.** One row per word. For λόγος in John 1:1 the row reads, among other fields: `ref` "JHN 1:1!5", `english` "word", `gloss` "Word", `lemma` λόγος, `strong` 3056, `morph` N-NSM, `domain` 033006, `ln` 33.100. A tally of the 330 rows for Strong's 3056 shows that every row has a Louw-Nida code, and that 18 rows carry two or three codes (for example "33.98 33.99"); these 18 fall in the same 18 verses as the occurrences that SDGNT lists under more than one meaning. In Macula Hebrew each word carries, besides lemma and morphology, `sdbh` (the SDBH meaning identifier), `lexdomain`, `coredomain`, `sensenumber`, and `greek` (the word that renders it in the Septuagint), for example `greek="ἐν"` on the first word of Genesis 1:1.

**Relevance.** This is the form in which the occurrence-to-meaning assignments of the Semantic Dictionaries reach the text. It also shows a per-word Hebrew-to-Greek link. Macula Greek's word-sense readme describes a further, different "sense" dataset: "The sense data was generated by using the translation words of each Hebrew and Greek word -- a clustering process where instances with similar translations are grouped together" (https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/Clear/wordsense/README.md). That dataset groups uses by translation, not by reading.

### 1.10 unfoldingWord Translation Words and Translation Words Links

**What they are.** A glossary of key terms for translators, under the Creative Commons Attribution-ShareAlike licence. The article read is "word of God, word of Yahweh, word of the Lord, word of truth, scripture" (https://git.door43.org/unfoldingWord/en_tw/raw/branch/master/bible/kt/wordofgod.md). The links file for John (https://git.door43.org/unfoldingWord/en_twl/raw/branch/master/twl_JHN.tsv) ties words in each verse to articles.

**(1) Identification.** The article is a concept, not a word. Its title names five English expressions, and its "Word Data" lists the Strong's numbers it covers: "H0561, H0565, H1697, H3068, G30560, G44870" (among them דָּבָר, λόγος and ῥῆμα).

**(2) Meaning.** "Definition" (a few sentences and bullets), then "Translation Suggestions".

**(3) How uses are listed.** A short list of sample references ("Bible References", 13 references) and examples from unfoldingWord's Bible stories. The links file assigns individual occurrences to the article: in John, 23 occurrences of λόγος are linked to "wordofgod", together with occurrences of γραφή (*graphē*, "scripture"), ῥῆμα and γράμμα (*gramma*, "letter, writing"). John has 40 occurrences of λόγος (Macula Greek tally); the other 17 have no link.

**(4)–(5).** No verse text. The article treats set expressions as its subject: it discusses "the word of Yahweh came" as a formula and how to render it.

**(6) Related words.** "See also" links to other articles (prophet, true, Yahweh). Hebrew and Greek words are related by sharing a concept article.

**(7) Navigation.** In each verse, the links file names the original word, the occurrence number within the verse, and the article; the article's references link to the translation notes for each verse.

**(8) Ease of use.** What helps: the reader is taken from a word to an article about what that expression is used for, which is closer to a reader's question than a lemma entry. What hinders: only selected occurrences are linked, and the article gathers several words, so it cannot list the uses of one word or one sense.

---

## Part 2. Sense outlines that list occurrences: are all occurrences assigned, and how?

| Work | Occurrences in the text | Occurrences cited in the outline | Every occurrence assigned? | How the assignments were made, where the work says |
|---|---|---|---|---|
| Thayer (λόγος), on Bible Hub and Blue Letter Bible | 330 or 331 in about 316 verses | about 254 distinct New Testament verses (machine tally of the Bible Hub copy) | No. A selection; lists sometimes end "etc." | Written by the lexicographer from his reading. Thayer also records his doubt and choices in the text, for example that the passage in Matthew 5:32 "is generally referred to this head ... it has seemed best to include this passage among those mentioned in I. 6 above". No procedure is stated on the pages read. |
| Brown-Driver-Briggs (דָּבָר), on Bible Hub and Blue Letter Bible | 1,439 (its own count) | about 436 distinct verses (machine tally of the Bible Hub copy) | No. Lists end with "+" or "(frequent)". | By the lexicographers' reading. The entry records uncertainty about its own assignments: "It is difficult to determine how many of the following should come under II. 2." It also gives alternative views of single verses with the names of translations and scholars (under IV.8, at 1 Samuel 17:29). |
| Abbott-Smith (λόγος) | 330 (its own note) | 119 references | No. Lists end "al." | By the lexicographer. No procedure stated in the entry. |
| Blue Letter Bible "Outline of Biblical Usage" | as above | none | No; no occurrence is cited. | Not stated. |
| Strong's numbered definition (Bible Hub "Lexical Summary") | as above | none | No. | Not stated. |
| Liddell-Scott-Jones | not counted | none from the New Testament by verse | No. | Not applicable. |
| SDGNT (λόγος) | 330 | 351 references to 330 distinct words | Yes. 18 occurrences are assigned to two or three meanings. | The readme says the "exhaustive list of Scripture references for each lexical meaning" was "created and kindly made available by the Summer Institute of Linguistics". It does not describe the procedure. |
| SDBH (דָּבָר) | about 1,440 to 1,455, depending on the text | 1,454 references | Yes, each once. | De Blois's programme article for the dictionary states that "the primary method for determining the meaning of a word is by studying it within the context of all passages where it is found", and it distinguishes "lexical" meaning from "contextual" meaning (https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf). The open export contains the lexical meanings only; its `CONMeanings` field is empty for every one of its 16,645 meanings. |
| STEPBible disambiguated tags (דָּבָר) | about 1,442 words in TAHOT | every word tagged with one meaning number | Yes, but most stay in the general meaning (about 970 of about 1,442). λόγος is not divided. | By human tagging with judgement, as STEPBible states: the "~" before each count "shows it is approximate. Occasionally there are manuscript differences but most differences are due to human tagging - mostly judgement calls and sometimes errors." The TBESH header adds that "Alignment with dStrongs is not yet completed". |
| Macula Greek (λόγος) | 330 | every row has a Louw-Nida code | Yes; 18 rows carry two or three codes. | The codes match SDGNT's. A separate "sense" dataset in Macula was "generated by ... a clustering process where instances with similar translations are grouped together", that is, by translation, not by reading. |
| unfoldingWord links (λόγος in John) | 40 | 23 linked to one concept article | No; the rest are unlinked. | Not stated in the files read. |

Three facts stand out from this table. First, the classical printed lexicons (Thayer, Brown-Driver-Briggs, Abbott-Smith) assign only the occurrences they cite, and say so by "etc.", "+" and "al."; the reader cannot learn which sense they would give an uncited verse. Second, the works that assign every occurrence (SDGNT, SDBH, STEPBible, Macula) all allow for doubt: SDGNT and Macula by listing an occurrence under more than one meaning, STEPBible by marking every count as approximate and naming "judgement calls". Third, none of the works read publishes its reason for an individual assignment, except where the lexicographer writes a remark in the article (Thayer on Matthew 5:32; Brown-Driver-Briggs on 1 Samuel 17:29).

Counts of the occurrences themselves differ by text and by counting rule: λόγος 330 (Abbott-Smith, Blue Letter Bible for the Textus Receptus and the Morphological Greek New Testament, Macula on the Society of Biblical Literature text, HELPS) and 331 (Bible Hub); דָּבָר 1,439 (Brown-Driver-Briggs, KJV count), 1,441 (Bible Hub), 1,454 (SDBH references), 1,455 (Blue Letter Bible, Westminster Leningrad Codex).

---

## Part 3. Comparison

### 3.1 Table

| Attribute | Bible Hub lexicon page | Bible Hub concordance | Blue Letter Bible | STEPBible | Abbott-Smith | Liddell-Scott-Jones | Semantic Dictionaries (SDGNT, SDBH) | Macula | unfoldingWord |
|---|---|---|---|---|---|---|---|---|---|
| Unit of the entry | Strong's number | Strong's number, or one inflected form | Strong's number | Strong's number, split for some words into meanings | lemma | lemma | lemma, divided into meanings | each word of the text | concept, covering several words |
| Identification | lemma, transliteration, pronunciation, part of speech, number | lemma, number, total | lemma, transliteration, pronunciation (audio), part of speech, root, form counts | lemma, transliteration, grammar code, gloss, three kinds of number | lemma, genitive, article, root | lemma, root | lemma, Strong's, part of speech, root | lemma, Strong's, morphology, gloss, codes | English title, list of Strong's numbers |
| Statement of meaning | six layers from different works | none | Strong's, outline without references, full lexicon | short outline, gloss per meaning | three-level outline with glosses | ten divisions, up to three levels | one-sentence definition and glosses per meaning, with domain | codes only | definition and translation advice |
| Levels of senses | up to four (Thayer, Brown-Driver-Briggs) | none | up to four | one (meanings) under the word | three | three | one or two (indent) | none | none |
| Uses listed | selection by sense; sample in canonical order | all, canonical order (saved copy cut at 300) | selection by sense; all in canonical order, paged; index of cited verses by book | all, canonical order; by meaning in the program | selection by sense ("al.") | none from Scripture by verse | all, by meaning | every word | selection |
| Every use assigned to a sense | no | no sense given | no | yes for split words; most in a general meaning | no | no | yes; ambiguity recorded | yes; ambiguity recorded | no |
| Verse text shown | phrase only | snippets in Greek or Hebrew, NASB, KJV, word-for-word | full verse with numbers | full verse | phrase only | phrase only | none | the word only | none |
| Phrases and idioms | inside the sense, with rendering | not marked | inside the sense | own meaning number for some | inside the sense | inside the sense | idiom as its own meaning, with collocation field | through codes | expression as the subject of the article |
| Related words | root link; names in the article | alphabetical neighbours | root link; Trench's synonyms; Septuagint concordance | same-root list; hover highlighting; Hebrew and Aramaic joined | root; contrasted words; Hebrew in Septuagint note | root and its senses | root; comments on near synonyms; domains | Septuagint Greek word for each Hebrew word | articles linked by "See also" |
| Verse to entry | number, concordance and form links on each word | via the verse page | number after each English word | click word: entry and meaning | references encoded | none | data link by word reference | by row | by link row |
| Entry to verse | each cited reference links to the verse | each entry links to the verse | each reference links to the verse | list of verses for the word or the meaning | encoded references | none | encoded word references | by row | links to notes |

### 3.2 What lets a reader find what they are looking for, and what hinders it

**Features that help.**

1. *A short numbered outline of senses, with glosses set apart, and the verses for each sense printed under it.* This is what the director's example offers through Thayer's article, and what Abbott-Smith offers in compact form. A reader who wants the uses of λόγος as "account" can go to Thayer II.3 to II.4 or Abbott-Smith II.2 and find them listed together (evidence: 1.1, 1.5).
2. *Every occurrence assigned to a sense.* Only then can a reader who arrives from any verse be told which sense that verse was given and see the other verses with the same sense. SDGNT, SDBH, STEPBible and Macula do this (1.4, 1.8, 1.9). STEPBible's reading view shows its value: a click on a word lists the other places with "the same meaning", and the reader may widen to "all the meanings mixed together" (1.4).
3. *A recorded way to say "uncertain".* SDGNT and Macula list an occurrence under two or three meanings where it fits more than one; STEPBible marks counts as approximate; Brown-Driver-Briggs says in so many words that it is "difficult to determine" how some references should be placed (Part 2). The reader is not misled into thinking a judgement is a fact.
4. *Idioms and phrases given their own place.* Where an idiom is a meaning of its own (SDGNT's λόγος τρέχει; STEPBible's H1697M "because"; Brown-Driver-Briggs's עַל דְּבַר under its own number), the reader looking for the phrase finds it, and the phrase's uses are not mixed into the uses of the word alone (1.1, 1.4, 1.8).
5. *Enough verse text to judge the use.* Blue Letter Bible and STEPBible show the whole verse; Bible Hub's concordance shows the word in a short snippet in the original and in two English versions. The snippets let a reader scan many uses quickly; the full verse lets a reader check one (1.2, 1.3, 1.4).
6. *Links in both directions at the level of the word.* Bible Hub, Blue Letter Bible and STEPBible link each word of a verse to its entry and each cited reference back to its verse (1.1, 1.3, 1.4). The Semantic Dictionaries and Macula identify each use by its position in the verse, not by the verse alone, so two uses of the word in one verse (John 1:1 has three) can carry different meanings (1.8, 1.9).
7. *Related words shown as related, with the kind of relation named.* STEPBible's "Related words" box (same root), Trench's *Synonyms* on Blue Letter Bible, and the SDGNT comments that compare a meaning with a meaning of another word (λόγος 33.98 and ῥῆμα) (1.3, 1.4, 1.8).

**Features that hinder.**

1. *Several accounts of meaning on one page, numbered differently and not cross-referenced.* On the Bible Hub page the reader meets Strong's four items, Thayer's three divisions and thirteen senses, the NASB renderings and the Topical Lexicon's themes, with nothing to say which corresponds to which (1.1).
2. *Outlines that cite only a selection.* Thayer cites about 254 of about 316 verses, Brown-Driver-Briggs about 436 of about 1,290, Abbott-Smith 119 references; "etc.", "+" and "al." do not tell the reader where the rest belong (Part 2).
3. *An outline with no references at all.* Blue Letter Bible's "Outline of Biblical Usage" and Strong's numbered definition give senses with no verses, so they cannot be used to find a use (1.1, 1.3).
4. *Concordances in canonical order only.* Bible Hub's 331 or 1,441 entries and Blue Letter Bible's 7 or 26 pages put every sense together, which is the lumping the matrix must avoid (1.2, 1.3).
5. *Grouping by something other than sense.* By inflected form (Bible Hub form pages), by English rendering (NASB and KJV counts), by alphabetical neighbour ("Additional Entries"), by theme and doctrine (Topical Lexicon), or by clustering of translations (Macula's separate sense data). Each groups uses that differ in sense and separates uses that share one (1.1, 1.2, 1.9).
6. *Senses too broad to separate the uses a reader wants.* STEPBible leaves about two thirds of the uses of דָּבָר in its general meaning and does not divide λόγος; the open SDBH has five meanings for דָּבָר, one of them holding 619 references (1.4, 1.8).
7. *Inconsistent counts and silently truncated lists.* The totals differ between works and even within one page (330 and 331 on the Bible Hub page), and the saved Bible Hub concordance stops at 300 with no visible continuation (Part 2, 1.2).
8. *Dense abbreviated prose.* Thayer's and Brown-Driver-Briggs's articles run as continuous text with abbreviations of editions and scholars; a reader must read the whole to find one sense (1.1).

### 3.3 What the comparison shows about grouping and linking uses so that each link makes sense

Stated as findings from the evidence above, without proposing any reading of a passage:

- The works that are easiest to search group the uses of a word **by sense**, under a short numbered outline whose senses each carry a definition or gloss. Grouping by form, by English rendering, by book or by theme does not let a reader find the uses that share a meaning.
- A link from a word in a verse makes sense to a reader only if it goes to **the other uses assigned to the same sense**, with a way to widen to all uses of the word. STEPBible's reading view is the one example of this among the works studied. This requires that **every occurrence** be assigned, which the classical lexicons do not do and the semantic dictionaries and tagged texts do.
- The assignment must be made **per word position**, not per verse, because one verse can use the same word more than once.
- **Phrases and idioms** that have their own meaning need their own entry or sense, with their own list of uses, so that their uses are not linked as uses of the single word.
- Each assignment is a **judgement**. The better works record doubt (more than one sense for an occurrence, approximate counts, remarks on difficult cases). None of them publishes the reason for each assignment.
- **Related words** are linked by named relations: same root, near synonym, or the word used to render it in the other language. Alphabetical neighbours and shared English renderings are not relations of meaning.
- Each use needs **enough of the verse** to be checked: a snippet for scanning, the full verse on demand.

---

## Sources read (local copies in `/mnt/project-files/sources/`)

- Bible Hub: https://biblehub.com/greek/3056.htm; https://biblehub.com/greek/strongs_3056.htm; https://biblehub.com/greek/logos_3056.htm; https://biblehub.com/hebrew/1697.htm; https://biblehub.com/hebrew/strongs_1697.htm; https://biblehub.com/text/john/1-1.htm; https://biblehub.com/interlinear/john/1-1.htm.
- Blue Letter Bible: https://www.blueletterbible.org/lexicon/g3056/kjv/tr/0-1/; https://www.blueletterbible.org/lexicon/h1697/kjv/wlc/0-1/; https://www.blueletterbible.org/assets/pdf/BLB_Brown-Driver-Briggs_Guide.pdf.
- STEPBible: https://www.stepbible.org/?q=strong=G3056; https://github.com/STEPBible/STEPBible-Data (files TBESG, TBESH, TFLSJ, TAHOT, TAGNT); https://docs.google.com/document/d/18Xh4kdYwXLysK5UHUE6y0VQXiYIsNtararDt-raheBM/export?format=txt.
- Abbott-Smith: https://github.com/translatable-exegetical-tools/Abbott-Smith (file `abbott-smith.tei.xml`).
- Brown-Driver-Briggs, Open Scriptures encoding: https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/BrownDriverBriggs.xml.
- Liddell-Scott-Jones, Perseus encoding (beta section only): https://raw.githubusercontent.com/PerseusDL/lexica/master/CTS_XML_TEI/perseus/pdllex/grc/lsj/grc.lsj.perseus-eng2.xml.
- United Bible Societies: https://github.com/ubsicap/ubs-open-license (files `dictionaries/greek/JSON/UBSGreekNTDic-v1.1-en.JSON`, `dictionaries/hebrew/JSON/UBSHebrewDic-v0.9.4-en.JSON`, `dictionaries/hebrew/JSON/UBSHebrewDicContextualDomains-v0.9.4-en.JSON`, and the readmes).
- Reinier de Blois, "Towards a New Dictionary of Biblical Hebrew Based on Semantic Domains": https://www.bskorea.or.kr/data/pdf/08-13%20Towards%20a%20New%20Dictionary%20of%20Biblical%20Hebrew%20Based%20(Reinier%20de%20Blois)%20nn%20doi.pdf.
- Clear Bible: https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/SBLGNT/tsv/macula-greek-SBLGNT.tsv; https://raw.githubusercontent.com/Clear-Bible/macula-greek/main/sources/Clear/wordsense/README.md; https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/WLC/lowfat/01-Gen-001-lowfat.xml; https://github.com/Clear-Bible/macula-hebrew (the word table is a Large File Storage pointer only).
- unfoldingWord: https://git.door43.org/unfoldingWord/en_tw/raw/branch/master/bible/kt/wordofgod.md; https://git.door43.org/unfoldingWord/en_twl/raw/branch/master/twl_JHN.tsv.
