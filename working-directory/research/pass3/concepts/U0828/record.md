# U0828. The Son of Man (ὁ υἱὸς τοῦ ἀνθρώπου)

Concept study record, Pass 3. Analyst s-U0828 (analyst A09), 2027-01-02. Clone study-01, branch pass3.

**The entry** (concept-list.md section 330). It stands at the top of the list and belongs to no other concept.
- Contains:
  - U0542 [disputed];
  - U0846 [recorded];
  - U0217 [recorded];
  - U0788 [recorded].
- Books named: Matthew, John, Mark.
- Merged records:
  - Matt.P3.concept.06 (g10 E110), naming Matt 8:20; 9:6; 20:18, 28; 24:30; 25:31; 26:64;
  - John.P3.concept.30 (g11.037), with 6 passages;
  - Mark.P3.concept.son-of-man (g11.037), with 13 passages.
- Excludes: the general "sons of men" (Mark 3:28), and "any use of the phrase by another speaker to name Jesus: in Matthew only Jesus uses it of himself, and the crowd's words in John 12:34 are a question".
- Open disagreements (a)-(f), investigated in section 10.

## Editions

- **Hebrew and Aramaic.** WLC with OSHB, from each book's pass3/prep/plain.md. No Ketiv or Qere falls within a span quoted here.
- **Greek New Testament.** SBLGNT, from plain.md. Quotations keep the edition's letters and its marks of variation (⸀, ⸂ ⸃) where they stand within the span.
  - The SBLGNT apparatus was read at every verse located (the repository copy, `working-directory/sources/texts/translations-and-variants/variants/sblgntapp/`). Its readings are cited by their sigla.
- **Greek Old Testament.** The CCAT morphological text of Rahlfs (library, `sources/ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/`), converted from betacode by the analyst. For Daniel, both the Old Greek and Theodotion are read.
  - Swete's edition (repository, `working-directory/sources/texts/swete-pass2/`) was read at Dan 7:13-14. For Swete's readings there see the U0590 record, Editions: the Old Greek agrees with Rahlfs, and Theodotion reads «καὶ προσήχθη αὐτῷ» for Rahlfs «καὶ ἐνώπιον αὐτοῦ προσηνέχθη».
- **Writings of the period.** 1 Enoch and 2 Esdras (the apocrypha-pseudepigrapha branch, `site/data/text/1En.js`, `2Esd.js`, read with git show only). The project holds only English translations of both: Charles for 1 Enoch, the KJV Apocrypha for 2 Esdras. The evidence they give is weighed as translation only.
- **Tier 8.** J. Stuart Russell, The Parousia (library, `sources/archive.org/download/parousiacritical00russ/parousiacritical00russ_djvu.txt`, INDEX line 22), read where it treats Matt 10:23; 16:27-28; 24:30; 26:64.

## Method

1. **Reading.**
   - Every passage that the entry and its three merged records cite was read in its passage.
   - To find the others, a script located every verse of the 66 books with:
     - Greek: υἱός (in any case, with or without the article) followed by (τοῦ) ἀνθρώπου, allowing one mark of variation between; «υἱὸς μὲν⸃ τοῦ ἀνθρώπου» (Luke 22:22) was found by reading; and the plural «υἱοῖς τῶν ἀνθρώπων»;
     - Hebrew, consonantal: בן אדם and בן אנוש in the singular;
     - Aramaic: בר אנש.
   - That gave 82 verses in the New Testament and 111 in the Old Testament, 93 of them in Ezekiel.
   - Every verse located was read in its passage, and the passages that bear on the concept were read with their context.
   - The links of every passage were read in matrix.md and tested against pass3/links.jsonl (in every form it uses: own records, the lists "holds" and "parallel-accounts", and 'link' fields) and queue.jsonl.
   - The scripts judged nothing.
2. **The tests of what counts.**
   - **T1, named.** Jesus speaks of "the Son of Man" (ὁ υἱὸς τοῦ ἀνθρώπου, or υἱὸς ἀνθρώπου without the article, John 5:27), in his own words or in his words as another reports them (Luke 24:7; John 12:34).
   - **T2, taken up.** An Old Testament text whose wording the sayings of the Son of Man take up for the figure itself: Dan 7:13-14 («כְּבַר אֱנָשׁ», «עִם־עֲנָנֵי שְׁמַיָּא», «וְלֵהּ יְהִיב שָׁלְטָן»). What its first hearers could understand is recorded apart from what the later text discloses.
   - *Corrected in review 3 by d02, 2027-01-02.* T2 is withdrawn as a ground for counting. Dan 7:13-14 is counted here only because the sayings of the Son of Man take up its words; its bearing on the concept is stated only by the later texts. Under the rule in force when this record was written, "a passage whose bearing on the concept is stated only by a later text is not linked on that ground alone. The later text is counted, and the earlier passage is recorded as what the later text discloses", and where its own bearing is open the readings are recorded and the matter handed on (decisions-review1-d07, R3). Its own bearing is open in this record (individual or collective, H04; H-Dan-08; D01), and the entry's Description is "Jesus' own designation of himself", which Dan 7:13 is not in its own words. The record itself leaves Rev 1:13 and 14:14, which have Daniel's wording, open and not counted. Dan 7:13-14 is therefore recorded as the earlier text that the sayings take up (as section 6 records Gen 28:12, Num 21:9 and Prov 30:4), not counted; the counts become 71 passages and 78 verses, and 45 concept links. A line withdrawing the concept line on Dan.7.13a is appended to the Daniel queue. What the first hearers could understand, as written in section 2a, stands as the record of the earlier text.
   - **Not counted.**
     - The general "son of man" or "sons of men" for a human being (Num 23:19; Job; Ps 8:5; 144:3; 146:3; Isa 51:12; 56:2; Jer 49-51; Mark 3:28; Eph 3:5). This is usage for the word studies.
     - God's address to Ezekiel and to Daniel (Ezek 2:1 and 92 other verses; Dan 8:17). This is usage: a form of address.
     - An Old Testament text that a saying of the Son of Man takes up, but in which the figure does not stand (Gen 28:12; Num 21:9; Prov 30:4). The link is recorded in section 6.
     - A passage that speaks of the same events without the title (Matt 16:21; Luke 24:26, 46; Rev 1:7).
   - **Left open, not counted.** A use by someone other than Jesus, outside the Gospels (Acts 7:56; Heb 2:6; Rev 1:13; 14:14). The entry excludes "any use of the phrase by another speaker to name Jesus". These passages are listed in 2b with every reading and handed on (H02, H03). They are not counted, so no concept link is queued for them.
3. **Counting.** A passage is a Pass 2 passage (the ▶ markers in pass3/prep/text.md). Each verse read is assigned once.
4. **Spans.** Every Hebrew, Aramaic and New Testament Greek span was matched by script to plain.md. The Greek Old Testament, the apparatus and the writings of the period were checked by hand against the files.
5. **Order of writing.** Books are set in the order of the reference of facts. Each psalm is placed by its heading or its content, with the basis stated. Where the reference lets two books overlap (the four Gospels overlap one another), no direction is given to a relation between them without a basis in the texts.

## Counts

| | Passages | Verses |
|---|---|---|
| Counted (T1, T2) | 72 | 80 |
| T1 named: Matthew | 25 | 28 |
| T1 named: Luke | 22 | 25 |
| T1 named: Mark | 13 | 13 |
| T1 named: John | 11 | 12 |
| T2 taken up: Daniel | 1 | 2 |
| Of the counted passages, held by a merged record | 26 | |
| Of the counted passages, not held by a merged record (a concept link queued for each) | 46 | |
| Left open, not counted (2b) | 4 | 4 |
| Read, not counted (2c) | 25 | 25 |

*Corrected in review 3 by d02, 2027-01-02.* The table above is kept as written. With Dan 7:13-14 no longer counted (Tests, T2, corrected), the counted passages are 71 (78 verses), all T1, in four books; those not held by a merged record are 45, each with a concept link queued; the line on Dan.7.13a is withdrawn.

- **Held by a merged record (26).**
  - Mark: all 13 passages.
  - John: 6 passages (John.1.50a, 3.13a, 5.25a, 6.60a, 9.35a, 12.23a).
  - Matthew: the 7 passages of the verses named (Matt.8.18a, 9.1b, 20.17a, 20.24a, 24.29a, 25.31b, 26.62a).
- **Books.** The counted passages lie in 5 books: Daniel, Luke, Matthew, John and Mark. The entry names three of them (H09).
- **Sayings.** There are 82 sayings (occurrences of the title) in 78 verses of the Gospels: Matt 24:30, Matt 26:24, Mark 14:21 and John 12:34 each hold two.

## 1. The concept as the text shows it

### Whose word it is

- In the four Gospels "the Son of Man" is Jesus' own word for himself. It stands 82 times in 78 verses, and every time it is on his lips or in a report of his words (Luke 24:7; John 12:34).
  - No one in the Gospels addresses him by it.
  - No narrator uses it of him.
  - No one confesses him by it.
- When he asks who he is, he asks in these words: «⸀Τίνα λέγουσιν οἱ ἄνθρωποι εἶναι τὸν υἱὸν τοῦ ἀνθρώπου;» (Matt 16:13).
- The crowd in John asks «τίς ἐστιν οὗτος ὁ υἱὸς τοῦ ἀνθρώπου;» (John 12:34). So the text shows that the title did not explain itself to those who heard it.
- The letters never use it.
- Outside the Gospels it occurs only:
  - once with the article, on Stephen's lips (Acts 7:56);
  - without the article in a quotation of Ps 8 (Heb 2:6);
  - as "one like a son of man" in John's visions (Rev 1:13; 14:14).

### What the sayings say of him

The text itself joins the sayings in these groups, often with the same words:

- **Authority now, on earth.**
  - To forgive sins on earth (Mark 2:10; Matt 9:6; Luke 5:24), against the question who can forgive but God alone (Mark 2:7; Luke 5:21).
  - Lord of the sabbath (Mark 2:28; Matt 12:8; Luke 6:5).
- **Lowliness and rejection.**
  - No place to lay his head (Matt 8:20; Luke 9:58).
  - Came eating and drinking, and called a friend of tax collectors and sinners (Matt 11:19; Luke 7:34).
  - A word against him is forgiven (Matt 12:32; Luke 12:10).
  - Came to seek and save the lost (Luke 19:10), and to serve and give his life a ransom (Mark 10:45; Matt 20:28).
- **Suffering, handing over, death and rising.** "It is necessary" (δεῖ) and "it is written" (γέγραπται) say that this is so:
  - δεῖ: Mark 8:31; Luke 9:22; 17:25; 24:7;
  - γέγραπται: Mark 9:12; 14:21; Matt 26:24; Luke 18:31;
  - handed over: Mark 9:31; 10:33; 14:41; Matt 17:22; 20:18; 26:2, 45; Luke 9:44; 22:22, 48;
  - three days in the earth, as Jonah was (Matt 12:40);
  - risen from the dead (Mark 9:9; Matt 17:9).
- **Seated at the right hand, and coming.**
  - Seen seated at the right hand of the Power and coming with the clouds of heaven (Mark 14:62; Matt 26:64; Luke 22:69). This is in the words of Ps 110:1 and Dan 7:13.
  - Coming in the glory of his Father with the angels (Mark 8:38; Matt 16:27; Luke 9:26).
  - Coming on or in the clouds with power and great glory (Mark 13:26; Matt 24:30; Luke 21:27).
  - Sitting on the throne of his glory and judging all the nations (Matt 19:28; 25:31).
  - Sending his angels to gather (Matt 13:41; 24:31).
  - His παρουσία and his day, like the lightning and the days of Noah, at an hour not known (Matt 24:27, 37, 39, 44; Luke 17:24, 26, 30; 12:40).
  - Confessing or being ashamed of men before the angels (Luke 12:8; 9:26).
- **In John.**
  - Heaven opened on him (1:51).
  - He alone came down from heaven and goes up (3:13; 6:62).
  - He must be lifted up (3:14; 8:28; 12:34), which the narrator says signified his death (12:33).
  - He is glorified in his hour (12:23; 13:31).
  - The Father gave him authority to judge "because he is son of man" (5:27).
  - He gives the food that endures (6:27), and his flesh and blood are life (6:53).
  - He is the one in whom the healed man is asked to believe (9:35).

### What the first hearers could understand

- **In Aramaic and Hebrew the phrase means a human being.**
  - Aramaic «בַר אֱנָשׁ»: the plural is "mankind" in Dan 2:38 and 5:21 (Dan.P3.sense.15).
  - Hebrew «בֶּן־אָדָם»: used in parallel with «אִישׁ» and «אֱנוֹשׁ» for mortal man set against God (Num 23:19; Job 25:6; Ps 8:5; 144:3; 146:3; Isa 51:12).
  - It is also God's address to Ezekiel and to Daniel (Ezek 2:1 and 92 other verses; Dan 8:17).
- **In one text a figure is described by that likeness.** This is «כְּבַר אֱנָשׁ» (Dan 7:13), one who comes with the clouds of heaven to the Ancient of Days and is given dominion, glory and an everlasting kingdom (7:14).
  - Those who heard Jesus could hear the phrase as a plain way of speaking of a man, or as an echo of Daniel's vision.
  - Where he says "coming with the clouds of heaven" and "given authority", the wording of Dan 7:13-14 is in the saying itself: Mark 14:62; Matt 24:30; 26:64; John 5:27.
- **Many of the first hearers did not understand the sayings of his suffering.** The text says so: «οἱ δὲ ἠγνόουν τὸ ῥῆμα» (Mark 9:32); «ἦν παρακεκαλυμμένον ἀπ’ αὐτῶν» (Luke 9:45); «καὶ αὐτοὶ οὐδὲν τούτων συνῆκαν» (Luke 18:34).
  - At the tomb the women are told to remember the words (Luke 24:6-8).
- **Those who heard the answer at the trial understood it as a claim against God's honour.** The high priest calls it blasphemy (Mark 14:63-64; Matt 26:65), and Luke's council asks «Σὺ οὖν εἶ ὁ υἱὸς τοῦ θεοῦ;» (Luke 22:70).

### What later Scripture discloses

- **Stephen** sees «τὸν υἱὸν τοῦ ἀνθρώπου ἐκ δεξιῶν ἑστῶτα τοῦ θεοῦ» (Acts 7:56). In the same book, the one who said «ἀπὸ τοῦ νῦν ⸀δὲ ἔσται ὁ υἱὸς τοῦ ἀνθρώπου καθήμενος ἐκ δεξιῶν τῆς δυνάμεως τοῦ θεοῦ» (Luke 22:69) is seen at the right hand. The author of Luke-Acts thus shows the saying fulfilled. Whether Stephen's words are counted in this concept is left open (2b).
- **John's vision** describes one «ὅμοιον ⸀υἱὸν ἀνθρώπου» among the lampstands (Rev 1:13), with the Ancient of Days' white hair (1:14; Dan 7:9), who died and lives (1:18). By this, Revelation shows the figure of Dan 7:13 as the risen Jesus (left open, 2b).
- **The Gospels** disclose what Daniel did not say: that the one who is given the kingdom first suffers, is handed over and is killed, and rises. The sayings join the two by «πρῶτον δὲ δεῖ αὐτὸν πολλὰ παθεῖν» (Luke 17:25), in a saying of the day of the Son of Man, and by «ἀπ’ ἄρτι» (Matt 26:64), spoken on the night he was handed over.
- **No later text defines the title.** It is kept to Jesus' own mouth.

### The ranking the text itself states

- The Son of Man has authority on earth that the scribes hold to be God's alone (Mark 2:7, 10).
- He is lord of the sabbath (Mark 2:28).
- He is greater than Jonah and Solomon (Luke 11:30-32).
- His angels gather from his kingdom (Matt 13:41).
- He sits on the throne of his glory and judges all nations (Matt 25:31-32).
- In John, judgement is given to him «ὅτι υἱὸς ἀνθρώπου ἐστίν» (5:27), so that all may honour the Son as they honour the Father (5:23).

### A limit

- The text does not say what the title meant to Jesus beyond what the sayings say of the Son of Man.
- It does not say why he chose it.
- Readings of its source and sense are recorded in D07 and not decided.

## 2. The passages, in the order of writing

### 2a. Counted (72 passages, 80 verses)

#### Daniel (605-530 BC)

*Corrected in review 3 by d02, 2027-01-02.* The two verses below are not counted (Tests, T2, corrected; decisions-review1-d07, R3). They are kept here as written, as the record of the earlier text that the sayings take up and of what its first hearers could understand; no concept link.

- **Dan 7:13** (Dan.7.13a). T2 taken up. «וַאֲרוּ עִם־עֲנָנֵי שְׁמַיָּא כְּבַר אֱנָשׁ אָתֵה הֲוָה וְעַד־עַתִּיק יוֹמַיָּא מְטָה וּקְדָמוֹהִי הַקְרְבוּהִי»: after the four beasts, one like a son of man comes with the clouds of heaven to the Ancient of Days and is brought before him. «כְּבַר אֱנָשׁ» is a comparison, as the beasts were like a lion, a bear and a leopard (7:4-6; Dan.P3.sense.15). Old Greek «ἐπὶ τῶν νεφελῶν τοῦ οὐρανοῦ ὡς υἱὸς ἀνθρώπου ἤρχετο καὶ ὡς παλαιὸς ἡμερῶν παρῆν»; Theodotion «μετὰ τῶν νεφελῶν τοῦ οὐρανοῦ ὡς υἱὸς ἀνθρώπου ἐρχόμενος ἦν καὶ ἕως τοῦ παλαιοῦ τῶν ἡμερῶν ἔφθασεν». First hearers: a figure in human likeness, coming with the clouds as the Lord comes (Ps 104:3; Isa 19:1), who receives what the holy ones later receive (7:18, 27); individual or collective is left open (H-Dan-08; D01). Taken up: the Son of Man sayings of the clouds (Matt 24:30; 26:64; Mark 13:26; 14:62; Luke 21:27) and of authority given (John 5:27; Matt 28:18 in U0590).
- **Dan 7:14** (Dan.7.13a). T2 taken up. «וְלֵהּ יְהִיב שָׁלְטָן וִיקָר וּמַלְכוּ וְכֹל עַמְמַיָּא אֻמַיָּא וְלִשָּׁנַיָּא לֵהּ יִפְלְחוּן»: dominion, glory and a kingdom are given to him, which all peoples serve and which does not pass away. Old Greek «καὶ ἐδόθη αὐτῷ ἐξουσία»; Theodotion «καὶ αὐτῷ ἐδόθη ἡ ἀρχὴ καὶ ἡ τιμὴ καὶ ἡ βασιλεία». Taken up in John 5:27 «ἐξουσίαν ἔδωκεν ⸀αὐτῷ κρίσιν ποιεῖν, ὅτι υἱὸς ἀνθρώπου ἐστίν» (John.5.25a>L1).

#### Luke (AD 30-64)

- **Luke 5:24** (Luke.5.17b). T1 named. «ἵνα δὲ εἰδῆτε ὅτι ⸂ὁ υἱὸς τοῦ ἀνθρώπου ἐξουσίαν ἔχει⸃ ἐπὶ τῆς γῆς ἀφιέναι ἁμαρτίας»: to the scribes who ask «τίς δύναται ⸂ἁμαρτίας ἀφεῖναι⸃ εἰ μὴ μόνος ὁ θεός;» (5:21), Jesus shows by the healing that the Son of Man has authority on earth to forgive sins. Authority on earth.
- **Luke 6:5** (Luke.6.1b). T1 named. «Κύριός ἐστιν ⸂τοῦ σαββάτου ὁ υἱὸς τοῦ ἀνθρώπου»: after David's eating of the bread of the presence (6:3-4). Lordship over the sabbath. Apparatus: WH NA28 order; Treg RP «ὁ υἱὸς τοῦ ἀνθρώπου καὶ τοῦ σαββάτου».
- **Luke 6:22** (Luke.6.20a). T1 named. «ἕνεκα τοῦ υἱοῦ τοῦ ἀνθρώπου»: the disciples are blessed when hated and cast out for the Son of Man's sake, as the prophets were (6:23). The Son of Man is the one for whose sake his followers suffer.
- **Luke 7:34** (Luke.7.31a). T1 named. «ἐλήλυθεν ὁ υἱὸς τοῦ ἀνθρώπου ἐσθίων καὶ πίνων»: the Son of Man came eating and drinking and is called «φίλος τελωνῶν καὶ ἁμαρτωλῶν», set against John who came not eating. His coming among men, rejected by this generation (7:31).
- **Luke 9:22** (Luke.9.18b). T1 named. «Δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι ... καὶ ἀποκτανθῆναι καὶ τῇ τρίτῃ ἡμέρᾳ ⸀ἐγερθῆναι»: at once after Peter's confession «Τὸν χριστὸν τοῦ θεοῦ» (9:20), Jesus commands silence and speaks of the Son of Man's necessary suffering, rejection, death and rising. Suffering and rising (U0846, U0560).
- **Luke 9:26** (Luke.9.23a). T1 named. «τοῦτον ὁ υἱὸς τοῦ ἀνθρώπου ἐπαισχυνθήσεται, ὅταν ἔλθῃ ἐν τῇ δόξῃ αὐτοῦ καὶ τοῦ πατρὸς καὶ τῶν ἁγίων ἀγγέλων»: the one ashamed of Jesus and his words now, the Son of Man will be ashamed of when he comes in glory. The speaker's «με» and «ὁ υἱὸς τοῦ ἀνθρώπου» are one person in the saying. The coming in glory to judge.
- **Luke 9:44** (Luke.9.44a). T1 named. «ὁ γὰρ υἱὸς τοῦ ἀνθρώπου μέλλει παραδίδοσθαι εἰς χεῖρας ἀνθρώπων»: while all marvel at his works; the disciples do not understand the saying, which was hidden from them (9:45). Handed over (U0788).
- **Luke 9:58** (Luke.9.57a). T1 named. «ὁ δὲ υἱὸς τοῦ ἀνθρώπου οὐκ ἔχει ποῦ τὴν κεφαλὴν κλίνῃ»: to one who would follow him anywhere. Lowliness: the Son of Man has no place to lay his head.
- **Luke 11:30** (Luke.11.29b). T1 named. «καθὼς γὰρ ἐγένετο ⸀Ἰωνᾶς ⸂τοῖς Νινευίταις σημεῖον⸃, οὕτως ἔσται καὶ ὁ υἱὸς τοῦ ἀνθρώπου τῇ γενεᾷ ταύτῃ»: no sign will be given this generation but the sign of Jonah; the Son of Man will be a sign to it, and something greater than Jonah is here (11:32). The Son of Man as the sign to this generation (link to Jonah 3:4; Luke.11.29b>L0).
- **Luke 12:8** (Luke.12.8a). T1 named. «καὶ ὁ υἱὸς τοῦ ἀνθρώπου ὁμολογήσει ἐν αὐτῷ ἔμπροσθεν τῶν ἀγγέλων τοῦ θεοῦ»: whoever confesses «ἐν ἐμοί» before men, the Son of Man will confess before the angels of God; the denier will be denied (12:9). The Son of Man as witness before God's court (compare D03 on Acts 7:56).
- **Luke 12:10** (Luke.12.8a). T1 named. «καὶ πᾶς ὃς ἐρεῖ λόγον εἰς τὸν υἱὸν τοῦ ἀνθρώπου, ἀφεθήσεται αὐτῷ»: a word against the Son of Man is forgiven, blasphemy against the Holy Spirit is not. The Son of Man in his present hiddenness, whom men may speak against.
- **Luke 12:40** (Luke.12.39a). T1 named. «ὅτι ᾗ ὥρᾳ οὐ δοκεῖτε ὁ υἱὸς τοῦ ἀνθρώπου ἔρχεται»: the parable of the householder and the thief; be ready. The coming at an unknown hour (U0542).
- **Luke 17:22** (Luke.17.22a). T1 named. «Ἐλεύσονται ἡμέραι ὅτε ἐπιθυμήσετε μίαν τῶν ἡμερῶν τοῦ υἱοῦ τοῦ ἀνθρώπου ἰδεῖν καὶ οὐκ ὄψεσθε»: to the disciples after the Pharisees' question on when the kingdom comes (17:20). The days of the Son of Man. In the same saying «πρῶτον δὲ δεῖ αὐτὸν πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι ἀπὸ τῆς γενεᾶς ταύτης» (17:25) says of the Son of Man the words of 9:22.
- **Luke 17:24** (Luke.17.22a). T1 named. «ὥσπερ γὰρ ἡ ⸀ἀστραπὴ ἀστράπτουσα ... οὕτως ἔσται ὁ υἱὸς τοῦ ἀνθρώπου ⸂ἐν τῇ ἡμέρᾳ αὐτοῦ»: his day will be like lightning, seen at once from sky to sky, and not found by «Ἰδοὺ ⸂ἐκεῖ» (17:23). Apparatus: «ἐν τῇ ἡμέρᾳ αὐτοῦ» – WH.
- **Luke 17:26** (Luke.17.26b). T1 named. «οὕτως ἔσται καὶ ἐν ταῖς ἡμέραις τοῦ υἱοῦ τοῦ ἀνθρώπου»: as in the days of Noah and of Lot, people eat and marry until the flood and the fire (17:27-29). The days of the Son of Man come on an unready world (links to Gen 7 and 19; section 6).
- **Luke 17:30** (Luke.17.26b). T1 named. «κατὰ ⸂τὰ αὐτὰ⸃ ἔσται ᾗ ἡμέρᾳ ὁ υἱὸς τοῦ ἀνθρώπου ἀποκαλύπτεται»: the day on which the Son of Man is revealed; the one taken and the one left (17:34-35). Revealing (U0542, d08: one concept with James and 1 Peter).
- **Luke 18:8** (Luke.18.1b). T1 named. «πλὴν ὁ υἱὸς τοῦ ἀνθρώπου ἐλθὼν ἆρα εὑρήσει τὴν πίστιν ἐπὶ τῆς γῆς;»: after the widow and the judge: God will vindicate his chosen quickly; but will the Son of Man, when he comes, find faith on earth? The coming, and the question of faith.
- **Luke 18:31** (Luke.18.31a). T1 named. «καὶ τελεσθήσεται πάντα τὰ γεγραμμένα διὰ τῶν προφητῶν τῷ υἱῷ τοῦ ἀνθρώπου»: going up to Jerusalem, everything written through the prophets will be accomplished for the Son of Man: handed over to the Gentiles, mocked, spat upon, flogged, killed, rising on the third day (18:32-33). The disciples understood none of it (18:34). The text says that the prophets wrote of it but names no passage (section 6).
- **Luke 19:10** (Luke.19.1b). T1 named. «ἦλθεν γὰρ ὁ υἱὸς τοῦ ἀνθρώπου ζητῆσαι καὶ σῶσαι τὸ ἀπολωλός»: in Zacchaeus' house, against the grumbling that he lodged with a sinner (19:7). The purpose of the Son of Man's coming (link to Ezek 34:16; Luke.19.1b>L1).
- **Luke 21:27** (Luke.21.25a). T1 named. «καὶ τότε ὄψονται τὸν υἱὸν τοῦ ἀνθρώπου ἐρχόμενον ἐν νεφέλῃ μετὰ δυνάμεως καὶ δόξης πολλῆς»: after the signs in sun, moon and stars (21:25-26); «ἐν νεφέλῃ», the singular. The coming with the cloud of Dan 7:13 (Luke.21.25a>L0).
- **Luke 21:36** (Luke.21.34a). T1 named. «καὶ σταθῆναι ἔμπροσθεν τοῦ υἱοῦ τοῦ ἀνθρώπου»: pray to escape what is coming and to stand before the Son of Man. He is the one before whom men stand at that day.
- **Luke 22:22** (Luke.22.21a). T1 named. «⸂ὅτι ὁ υἱὸς μὲν⸃ τοῦ ἀνθρώπου ⸂κατὰ τὸ ὡρισμένον πορεύεται⸃, πλὴν οὐαὶ τῷ ἀνθρώπῳ ἐκείνῳ δι’ οὗ παραδίδοται»: at the supper, the hand of the one who hands him over is on the table (22:21). The Son of Man goes as it has been determined; woe to the one who hands him over. Apparatus: RP «καὶ ὁ μὲν υἱὸς».
- **Luke 22:48** (Luke.22.47b). T1 named. «Ἰούδα, φιλήματι τὸν υἱὸν τοῦ ἀνθρώπου παραδίδως;»: at the arrest. Handed over with a kiss (U0788).
- **Luke 22:69** (Luke.22.66b). T1 named. «ἀπὸ τοῦ νῦν ⸀δὲ ἔσται ὁ υἱὸς τοῦ ἀνθρώπου καθήμενος ἐκ δεξιῶν τῆς δυνάμεως τοῦ θεοῦ»: before the council, asked if he is the Christ (22:67); «from now» the Son of Man will be seated at the right hand of the power of God. Luke has no coming with the clouds here. The council answers «Σὺ οὖν εἶ ὁ υἱὸς τοῦ θεοῦ;» (22:70). The session (U0590; d12 q27).
- **Luke 24:7** (Luke.24.1b). T1 named. «λέγων ⸂τὸν υἱὸν τοῦ ἀνθρώπου ὅτι δεῖ⸃ παραδοθῆναι εἰς χεῖρας ἀνθρώπων ἁμαρτωλῶν καὶ σταυρωθῆναι καὶ τῇ τρίτῃ ἡμέρᾳ ἀναστῆναι»: the men at the tomb remind the women of what Jesus said in Galilee (24:6 «μνήσθητε ὡς ἐλάλησεν ὑμῖν»); his own saying is reported, and the women remembered his words (24:8). Counted as his saying.

#### Matthew (AD 60-68)

- **Matt 8:20** (Matt.8.18a). T1 named. «ὁ δὲ υἱὸς τοῦ ἀνθρώπου οὐκ ἔχει ποῦ τὴν κεφαλὴν κλίνῃ»: to a scribe who would follow him. Lowliness. The first use of the title in Matthew.
- **Matt 9:6** (Matt.9.1b). T1 named. «ἵνα δὲ εἰδῆτε ὅτι ἐξουσίαν ἔχει ὁ υἱὸς τοῦ ἀνθρώπου ἐπὶ τῆς γῆς ἀφιέναι ἁμαρτίας»: the crowds glorify God «τὸν δόντα ἐξουσίαν τοιαύτην τοῖς ἀνθρώποις» (9:8). Authority on earth.
- **Matt 10:23** (Matt.10.21a). T1 named. «οὐ μὴ τελέσητε τὰς πόλεις ⸀τοῦ Ἰσραὴλ ἕως ⸀ἂν ἔλθῃ ὁ υἱὸς τοῦ ἀνθρώπου»: to the twelve sent to Israel, under persecution. The coming is set before they finish the cities of Israel; what coming is meant is open (D02; Matt H-03).
- **Matt 11:19** (Matt.11.16a). T1 named. «ἦλθεν ὁ υἱὸς τοῦ ἀνθρώπου ἐσθίων καὶ πίνων»: set against John; «τελωνῶν φίλος καὶ ἁμαρτωλῶν». Wisdom is justified by her deeds. His coming among men, rejected by this generation.
- **Matt 12:8** (Matt.12.1b). T1 named. «κύριος γάρ ἐστιν τοῦ σαββάτου ὁ υἱὸς τοῦ ἀνθρώπου»: after «τοῦ ἱεροῦ μεῖζόν ἐστιν ὧδε» (12:6) and Hos 6:6 (12:7). Lordship over the sabbath.
- **Matt 12:32** (Matt.12.31a). T1 named. «καὶ ὃς ἐὰν εἴπῃ λόγον κατὰ τοῦ υἱοῦ τοῦ ἀνθρώπου, ἀφεθήσεται αὐτῷ»: after the charge that he casts out by Beelzebul (12:24). A word against the Son of Man is forgiven, against the Spirit it is not.
- **Matt 12:40** (Matt.12.38a). T1 named. «οὕτως ἔσται ὁ υἱὸς τοῦ ἀνθρώπου ἐν τῇ καρδίᾳ τῆς γῆς τρεῖς ἡμέρας καὶ τρεῖς νύκτας»: the sign of Jonah, in the words of Jonah 2:1 (Matt.12.38a>L0). The burial and the time in the earth.
- **Matt 13:37** (Matt.13.36b). T1 named. «Ὁ σπείρων τὸ καλὸν σπέρμα ἐστὶν ὁ υἱὸς τοῦ ἀνθρώπου»: the interpretation of the weeds: the field is the world, the good seed the sons of the kingdom (13:38). The Son of Man sows now.
- **Matt 13:41** (Matt.13.36b). T1 named. «ἀποστελεῖ ὁ υἱὸς τοῦ ἀνθρώπου τοὺς ἀγγέλους αὐτοῦ, καὶ συλλέξουσιν ἐκ τῆς βασιλείας αὐτοῦ πάντα τὰ σκάνδαλα»: at the end of the age; the angels are «αὐτοῦ» and the kingdom is «αὐτοῦ». The Son of Man as judge with his angels (U0217).
- **Matt 16:13** (Matt.16.13a). T1 named. «⸀Τίνα λέγουσιν οἱ ἄνθρωποι εἶναι τὸν υἱὸν τοῦ ἀνθρώπου;»: the question that Peter answers «Σὺ εἶ ὁ χριστὸς ὁ υἱὸς τοῦ θεοῦ τοῦ ζῶντος» (16:16), which Jesus says the Father revealed (16:17). Jesus names himself by the title and asks who he is. Apparatus: RP «Τίνα με».
- **Matt 16:27** (Matt.16.27a). T1 named. «μέλλει γὰρ ὁ υἱὸς τοῦ ἀνθρώπου ἔρχεσθαι ἐν τῇ δόξῃ τοῦ πατρὸς αὐτοῦ μετὰ τῶν ἀγγέλων αὐτοῦ, καὶ τότε ἀποδώσει ἑκάστῳ κατὰ τὴν πρᾶξιν αὐτοῦ»: the coming in the Father's glory, with his angels, to repay each (link to Ps 62:13; Matt.16.27a>L0). Judgement.
- **Matt 16:28** (Matt.16.27a). T1 named. «ἕως ἂν ἴδωσιν τὸν υἱὸν τοῦ ἀνθρώπου ἐρχόμενον ἐν τῇ βασιλείᾳ αὐτοῦ»: some standing here will not taste death before they see it. The time of this coming is open (D02; Matt H-03). The transfiguration follows «μεθ’ ἡμέρας ἓξ» (17:1).
- **Matt 17:9** (Matt.17.9a). T1 named. «Μηδενὶ εἴπητε τὸ ὅραμα ἕως οὗ ὁ υἱὸς τοῦ ἀνθρώπου ἐκ νεκρῶν ⸀ἐγερθῇ»: after the transfiguration. The rising.
- **Matt 17:12** (Matt.17.10a). T1 named. «οὕτως καὶ ὁ υἱὸς τοῦ ἀνθρώπου μέλλει πάσχειν ὑπ’ αὐτῶν»: Elijah has come and they did to him what they wished; so the Son of Man will suffer at their hands. The disciples understood that he spoke of John (17:13).
- **Matt 17:22** (Matt.17.22a). T1 named. «Μέλλει ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοσθαι εἰς χεῖρας ἀνθρώπων»: killed and raised on the third day (17:23); the disciples were greatly grieved. Handed over (U0788).
- **Matt 19:28** (Matt.19.27a). T1 named. «ὅταν καθίσῃ ὁ υἱὸς τοῦ ἀνθρώπου ἐπὶ θρόνου δόξης αὐτοῦ, ⸀καθήσεσθε καὶ ⸀ὑμεῖς ἐπὶ δώδεκα θρόνους κρίνοντες τὰς δώδεκα φυλὰς τοῦ Ἰσραήλ»: in the regeneration, «ἐν τῇ παλιγγενεσίᾳ». The Son of Man on the throne of his glory, the twelve judging with him. Thrones in the plural, with judgement given, as Dan 7:9, 22 (observation O4).
- **Matt 20:18** (Matt.20.17a). T1 named. «καὶ ὁ υἱὸς τοῦ ἀνθρώπου παραδοθήσεται τοῖς ἀρχιερεῦσιν καὶ γραμματεῦσιν, καὶ κατακρινοῦσιν αὐτὸν θανάτῳ»: the third announcement: handed to the Gentiles to be mocked, flogged and crucified, and raised on the third day (20:19).
- **Matt 20:28** (Matt.20.24a). T1 named. «ὥσπερ ὁ υἱὸς τοῦ ἀνθρώπου οὐκ ἦλθεν διακονηθῆναι ἀλλὰ διακονῆσαι καὶ δοῦναι τὴν ψυχὴν αὐτοῦ λύτρον ἀντὶ πολλῶν»: after the request of the mother of the sons of Zebedee for seats at his right and left in his kingdom (20:21). Serving and ransom (link to Isa 53:11 held in Matthew, removed in Mark; section 6).
- **Matt 24:27** (Matt.24.23a). T1 named. «οὕτως ⸀ἔσται ἡ παρουσία τοῦ υἱοῦ τοῦ ἀνθρώπου»: like lightning from east to west, against the false christs of the desert and the inner rooms (24:23-26). The disciples had asked of «τῆς σῆς παρουσίας» (24:3). The παρουσία of the Son of Man.
- **Matt 24:30** (Matt.24.29a). T1 named. «καὶ τότε φανήσεται τὸ σημεῖον τοῦ υἱοῦ τοῦ ἀνθρώπου ἐν ⸀τῷ οὐρανῷ, καὶ τότε κόψονται πᾶσαι αἱ φυλαὶ τῆς γῆς καὶ ὄψονται τὸν υἱὸν τοῦ ἀνθρώπου ἐρχόμενον ἐπὶ τῶν νεφελῶν τοῦ οὐρανοῦ μετὰ δυνάμεως καὶ δόξης πολλῆς»: the sign of the Son of Man, the mourning of the tribes (Zech 12:10, 12) and the coming on the clouds of heaven (Dan 7:13; Matt.24.29a>L1, quotation (unmarked)). The angels gather the elect (24:31). The time (24:34, 36) is open (D02).
- **Matt 24:37** (Matt.24.37a). T1 named. «ὥσπερ ⸀γὰρ αἱ ἡμέραι τοῦ Νῶε, οὕτως ⸀ἔσται ἡ παρουσία τοῦ υἱοῦ τοῦ ἀνθρώπου»: the days of Noah, eating and marrying, not knowing until the flood (24:38-39).
- **Matt 24:39** (Matt.24.37a). T1 named. «οὕτως ἔσται ⸀καὶ ἡ παρουσία τοῦ υἱοῦ τοῦ ἀνθρώπου»: the flood took them all away. Apparatus: «καὶ» RP NA28 ] – WH Treg.
- **Matt 24:44** (Matt.24.42a). T1 named. «ὅτι ᾗ ⸂οὐ δοκεῖτε ὥρᾳ⸃ ὁ υἱὸς τοῦ ἀνθρώπου ἔρχεται»: the householder and the thief; «ποίᾳ ⸀ἡμέρᾳ ὁ κύριος ὑμῶν ἔρχεται» (24:42). The coming at an unknown hour; «ὁ κύριος ὑμῶν» and the Son of Man are the one who comes.
- **Matt 25:31** (Matt.25.31b). T1 named. «Ὅταν δὲ ἔλθῃ ὁ υἱὸς τοῦ ἀνθρώπου ἐν τῇ δόξῃ αὐτοῦ καὶ πάντες ⸀οἱ ἄγγελοι μετ’ αὐτοῦ, τότε καθίσει ἐπὶ θρόνου δόξης αὐτοῦ»: all the nations gathered before him, separated as a shepherd separates sheep and goats (25:32). In the same passage the Son of Man is «ὁ βασιλεύς» (25:34, 40) who calls God «τοῦ πατρός μου» (25:34) and judges by what was done to «ἑνὶ τούτων τῶν ἀδελφῶν μου τῶν ἐλαχίστων» (25:40). Judgement (U0217).
- **Matt 26:2** (Matt.26.1a). T1 named. «καὶ ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται εἰς τὸ σταυρωθῆναι»: two days before the passover. Handed over to be crucified.
- **Matt 26:24** (Matt.26.20b). T1 named. «ὁ μὲν υἱὸς τοῦ ἀνθρώπου ὑπάγει καθὼς γέγραπται περὶ αὐτοῦ, οὐαὶ δὲ τῷ ἀνθρώπῳ ἐκείνῳ δι’ οὗ ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται»: at the supper; Judas asks «Μήτι ἐγώ εἰμι, ῥαββί;» (26:25). As it is written; the passage is not named.
- **Matt 26:45** (Matt.26.36b). T1 named. «ἰδοὺ ἤγγικεν ἡ ὥρα καὶ ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται εἰς χεῖρας ἁμαρτωλῶν»: in Gethsemane. The hour.
- **Matt 26:64** (Matt.26.62a). T1 named. «ἀπ’ ἄρτι ὄψεσθε τὸν υἱὸν τοῦ ἀνθρώπου καθήμενον ἐκ δεξιῶν τῆς δυνάμεως καὶ ἐρχόμενον ἐπὶ τῶν νεφελῶν τοῦ οὐρανοῦ»: to the high priest's oath «ἵνα ἡμῖν εἴπῃς εἰ σὺ εἶ ὁ χριστὸς ὁ υἱὸς τοῦ θεοῦ» (26:63), Jesus answers «Σὺ εἶπας» and speaks of the Son of Man in the words of Ps 110:1 and Dan 7:13 (Matt.26.62a>L0, L1). «ἀπ’ ἄρτι» sets the seeing from now (D02; Matt H-03).

#### John (AD 60-117)

- **John 1:51** (John.1.50a). T1 named. «ὄψεσθε τὸν οὐρανὸν ἀνεῳγότα καὶ τοὺς ἀγγέλους τοῦ θεοῦ ἀναβαίνοντας καὶ καταβαίνοντας ἐπὶ τὸν υἱὸν τοῦ ἀνθρώπου»: to Nathanael, who has confessed «σὺ εἶ ὁ υἱὸς τοῦ θεοῦ, σὺ ⸂βασιλεὺς εἶ⸃ τοῦ Ἰσραήλ» (1:49). The first use in John: heaven opened on the Son of Man, in the words of Gen 28:12 (John.1.50a>L0). Apparatus: RP + «ἀπ’ ἄρτι».
- **John 3:13** (John.3.13a). T1 named. «καὶ οὐδεὶς ἀναβέβηκεν εἰς τὸν οὐρανὸν εἰ μὴ ὁ ἐκ τοῦ οὐρανοῦ καταβάς, ὁ υἱὸς τοῦ ⸀ἀνθρώπου»: to Nicodemus, of «τὰ ἐπουράνια» (3:12). The Son of Man alone has gone up, the one who came down. Apparatus: Treg RP + «ὁ ὢν ἐν τῷ οὐρανῷ» (D06).
- **John 3:14** (John.3.13a). T1 named. «οὕτως ὑψωθῆναι δεῖ τὸν υἱὸν τοῦ ἀνθρώπου»: as Moses lifted up the serpent (Num 21:9; John.3.13a>L0), so that everyone who believes «⸂ἐν αὐτῷ⸃» may have eternal life (3:15). The lifting up (U0846).
- **John 5:27** (John.5.25a). T1 named. «καὶ ἐξουσίαν ἔδωκεν ⸀αὐτῷ κρίσιν ποιεῖν, ὅτι υἱὸς ἀνθρώπου ἐστίν»: the Father has given the Son to have life in himself (5:26) and authority to judge because he is «υἱὸς ἀνθρώπου», without the article, as in Dan 7:13 Greek (John.5.25a>L1). The dead will hear his voice (5:28). Judgement given (U0217).
- **John 6:27** (John.6.26a). T1 named. «ἣν ὁ υἱὸς τοῦ ἀνθρώπου ὑμῖν δώσει, τοῦτον γὰρ ὁ πατὴρ ἐσφράγισεν ὁ θεός»: work for the food that endures to eternal life, which the Son of Man will give; the Father has set his seal on him. The Son of Man as the giver of life.
- **John 6:53** (John.6.52a). T1 named. «ἐὰν μὴ φάγητε τὴν σάρκα τοῦ υἱοῦ τοῦ ἀνθρώπου καὶ πίητε αὐτοῦ τὸ αἷμα, οὐκ ἔχετε ζωὴν ἐν ἑαυτοῖς»: to the Jews who ask «Πῶς δύναται οὗτος ἡμῖν δοῦναι τὴν σάρκα ⸀αὐτοῦ φαγεῖν;» (6:52). The flesh and blood of the Son of Man, and life.
- **John 6:62** (John.6.60a). T1 named. «ἐὰν οὖν θεωρῆτε τὸν υἱὸν τοῦ ἀνθρώπου ἀναβαίνοντα ὅπου ἦν τὸ πρότερον;»: to the disciples offended at the saying (6:61). The ascent where he was before (John.6.60a>L0, to 3:13).
- **John 8:28** (John.8.28a). T1 named. «Ὅταν ὑψώσητε τὸν υἱὸν τοῦ ἀνθρώπου, τότε γνώσεσθε ὅτι ἐγώ εἰμι»: to those who ask «Σὺ τίς εἶ;» (8:25). They will lift him up; then they will know «ἐγώ εἰμι» (compare 8:24). The lifting up (John.8.28a>L0, to 3:14).
- **John 9:35** (John.9.35a). T1 named. «Σὺ πιστεύεις εἰς τὸν υἱὸν τοῦ ⸀ἀνθρώπου;»: to the man born blind, cast out by the Pharisees. He asks «Καὶ τίς ἐστιν, κύριε, ἵνα πιστεύσω εἰς αὐτόν;»; Jesus answers «ὁ λαλῶν μετὰ σοῦ ἐκεῖνός ἐστιν»; he believes and worships him (9:36-38). Apparatus: «ἀνθρώπου» WH NA28 ] «θεοῦ» Treg RP (D06). Counted on the SBLGNT text.
- **John 12:23** (John.12.23a). T1 named. «Ἐλήλυθεν ἡ ὥρα ἵνα δοξασθῇ ὁ υἱὸς τοῦ ἀνθρώπου»: at the coming of the Greeks (12:20-22); the grain of wheat that dies bears much fruit (12:24). The hour of glorification (link to Isa 52:13; John.12.23a>L2).
- **John 12:34** (John.12.34a). T1 named. «καὶ πῶς ⸂λέγεις σὺ⸃ ⸀ὅτι δεῖ ὑψωθῆναι τὸν υἱὸν τοῦ ἀνθρώπου; τίς ἐστιν οὗτος ὁ υἱὸς τοῦ ἀνθρώπου;»: the crowd, who have heard from the law that the Christ remains for ever, report his saying of the lifting up: he has said «κἀγὼ ⸀ἐὰν ὑψωθῶ ἐκ τῆς γῆς» (12:32), and the narrator says that it signified the death he would die (12:33). The crowd joins his «ἐγώ» to the Son of Man and asks who he is. Counted as his reported saying; the entry reads the crowd's words as a question, not a naming (section 10).
- **John 13:31** (John.13.31a). T1 named. «Νῦν ἐδοξάσθη ὁ υἱὸς τοῦ ἀνθρώπου, καὶ ὁ θεὸς ἐδοξάσθη ἐν αὐτῷ»: when Judas had gone out into the night (13:30). Now the Son of Man is glorified, and God in him (link to 12:23; John.13.31a>L0). The last use in John.

#### Mark (from AD 60, range open)

- **Mark 2:10** (Mark.2.1b). T1 named. «ἵνα δὲ εἰδῆτε ὅτι ἐξουσίαν ἔχει ὁ υἱὸς τοῦ ἀνθρώπου ⸂ἐπὶ τῆς γῆς ἀφιέναι ἁμαρτίας»: against «τίς δύναται ἀφιέναι ἁμαρτίας εἰ μὴ εἷς ὁ θεός;» (2:7). Authority on earth to forgive sins. Apparatus: word order (Treg; WH NA28; RP).
- **Mark 2:28** (Mark.2.27a). T1 named. «ὥστε κύριός ἐστιν ὁ υἱὸς τοῦ ἀνθρώπου καὶ τοῦ σαββάτου»: following «Τὸ σάββατον διὰ τὸν ἄνθρωπον ἐγένετο» (2:27). Lordship over the sabbath.
- **Mark 8:31** (Mark.8.31a). T1 named. «ὅτι δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι ⸀ὑπὸ τῶν πρεσβυτέρων ... καὶ ἀποκτανθῆναι καὶ μετὰ τρεῖς ἡμέρας ἀναστῆναι»: after Peter's «Σὺ εἶ ὁ χριστός» (8:29) and the command to silence (8:30); he spoke it openly (8:32). The first announcement (U0846, d12 q28).
- **Mark 8:38** (Mark.8.34b). T1 named. «καὶ ὁ υἱὸς τοῦ ἀνθρώπου ἐπαισχυνθήσεται αὐτὸν ὅταν ἔλθῃ ἐν τῇ δόξῃ τοῦ πατρὸς αὐτοῦ μετὰ τῶν ἀγγέλων τῶν ἁγίων»: the glory is «τοῦ πατρὸς αὐτοῦ»: the Son of Man calls God his Father. The coming in glory; 9:1 follows with the kingdom come in power.
- **Mark 9:9** (Mark.9.9a). T1 named. «εἰ μὴ ὅταν ὁ υἱὸς τοῦ ἀνθρώπου ἐκ νεκρῶν ἀναστῇ»: coming down from the mountain of the transfiguration; the disciples ask what rising from the dead is (9:10). The rising sets the time of telling.
- **Mark 9:12** (Mark.9.11a). T1 named. «καὶ πῶς γέγραπται ἐπὶ τὸν υἱὸν τοῦ ἀνθρώπου ἵνα πολλὰ πάθῃ καὶ ⸀ἐξουδενηθῇ;»: with Elijah's coming first (9:11-13). The text says that it is written of the Son of Man that he should suffer and be treated with contempt, but it names no passage (section 6; O5).
- **Mark 9:31** (Mark.9.30a). T1 named. «Ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται εἰς χεῖρας ἀνθρώπων, καὶ ἀποκτενοῦσιν αὐτόν, καὶ ἀποκτανθεὶς ⸂μετὰ τρεῖς ἡμέρας⸃ ἀναστήσεται»: the second announcement; they did not understand and were afraid to ask (9:32).
- **Mark 10:33** (Mark.10.32a). T1 named. «καὶ ὁ υἱὸς τοῦ ἀνθρώπου παραδοθήσεται τοῖς ἀρχιερεῦσιν καὶ ⸀τοῖς γραμματεῦσιν, καὶ κατακρινοῦσιν αὐτὸν θανάτῳ καὶ παραδώσουσιν αὐτὸν τοῖς ἔθνεσιν»: the third announcement, on the way up to Jerusalem, with mocking, spitting, flogging, killing and rising (10:34).
- **Mark 10:45** (Mark.10.41a). T1 named. «καὶ γὰρ ὁ υἱὸς τοῦ ἀνθρώπου οὐκ ἦλθεν διακονηθῆναι ἀλλὰ διακονῆσαι καὶ δοῦναι τὴν ψυχὴν αὐτοῦ λύτρον ἀντὶ πολλῶν»: against the rulers of the nations who lord it over them (10:42-44). The Son of Man came to serve and to give his life as a ransom.
- **Mark 13:26** (Mark.13.24a). T1 named. «καὶ τότε ὄψονται τὸν υἱὸν τοῦ ἀνθρώπου ἐρχόμενον ἐν νεφέλαις μετὰ δυνάμεως πολλῆς καὶ δόξης»: after the tribulation and the darkening of sun, moon and stars (13:24-25); he sends the angels and gathers his elect (13:27). The coming with the clouds of Dan 7:13 (Mark.13.24a>L2). The time (13:30, 32) is handed on (Mark.P3.H-04; D02).
- **Mark 14:21** (Mark.14.17a). T1 named. «⸀ὅτι ὁ μὲν υἱὸς τοῦ ἀνθρώπου ὑπάγει καθὼς γέγραπται περὶ αὐτοῦ, οὐαὶ δὲ τῷ ἀνθρώπῳ ἐκείνῳ δι’ οὗ ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται»: at the supper. He goes as it is written of him; the passage is not named.
- **Mark 14:41** (Mark.14.32b). T1 named. «ἦλθεν ἡ ὥρα, ἰδοὺ παραδίδοται ὁ υἱὸς τοῦ ἀνθρώπου εἰς τὰς χεῖρας τῶν ἁμαρτωλῶν»: in Gethsemane, as the one who hands him over draws near (14:42). The hour of the handing over.
- **Mark 14:62** (Mark.14.55b). T1 named. «Ἐγώ εἰμι, καὶ ὄψεσθε τὸν υἱὸν τοῦ ἀνθρώπου ἐκ δεξιῶν καθήμενον τῆς δυνάμεως καὶ ἐρχόμενον μετὰ τῶν νεφελῶν τοῦ οὐρανοῦ»: to the high priest's «Σὺ εἶ ὁ χριστὸς ὁ υἱὸς τοῦ εὐλογητοῦ;» (14:61). He answers «Ἐγώ εἰμι» and speaks of the Son of Man in the words of Ps 110:1 and Dan 7:13 (Mark.14.55b>L0, L1); the high priest calls it blasphemy (14:64). Mark has no time word (D02).

### 2b. Left open, not counted (4)

#### Hebrews (AD 49-68)

- **Heb 2:6** (Heb.2.5b). Left open, not counted. «Τί ἐστιν ἄνθρωπος ὅτι μιμνῄσκῃ αὐτοῦ, ἢ υἱὸς ἀνθρώπου ὅτι ἐπισκέπτῃ αὐτόν;»: the quotation of Ps 8:5-7 Greek (Heb.2.5b>L0, explicit citation); the writer says «βλέπομεν Ἰησοῦν» crowned after suffering death (2:9). Whether Hebrews hears the phrase as the title or reads the psalm of man fulfilled in Jesus is left open (D04, H03).

#### Acts (AD 62-64)

- **Acts 7:56** (Acts.7.54a). Left open, not counted. «Ἰδοὺ θεωρῶ τοὺς οὐρανοὺς ⸀διηνοιγμένους καὶ τὸν υἱὸν τοῦ ἀνθρώπου ἐκ δεξιῶν ἑστῶτα τοῦ θεοῦ»: Stephen, full of the Holy Spirit, sees «Ἰησοῦν ἑστῶτα ἐκ δεξιῶν τοῦ θεοῦ» (7:55) and says it in the words of the title. The only use outside the Gospels by another speaker, with the article. The council stops its ears (7:57). Left open whether it is counted, because the entry excludes a use by another speaker (D03, H02). Links held: Acts.7.54a>L0 (to Luke 22:69), >P3-L0 (to Dan 7:13).

#### Revelation (AD 81-96)

- **Rev 1:13** (Rev.1.12a). Left open, not counted. «καὶ ἐν μέσῳ ⸀τῶν λυχνιῶν ὅμοιον ⸀υἱὸν ἀνθρώπου»: John's vision: one like a son of man, without the article, with the «ὅμοιον» of comparison. His hair is white as wool (1:14), as the Ancient of Days' in Dan 7:9, and he says «ἐγενόμην νεκρὸς καὶ ἰδοὺ ζῶν εἰμι» (1:18). Links held: Rev.1.12a>L0 (Dan 7:13), >L1 (Dan 7:9). Apparatus: «υἱὸν» ] «υἱῷ» Treg RP. Left open (D05, H02).
- **Rev 14:14** (Rev.14.14a). Left open, not counted. «καὶ ἐπὶ τὴν νεφέλην καθήμενον ὅμοιον ⸀υἱὸν ἀνθρώπου, ἔχων ἐπὶ τῆς κεφαλῆς αὐτοῦ στέφανον χρυσοῦν»: seated on a white cloud, with a sickle, told by «ἄλλος ἄγγελος» to reap (14:15). Links held: Rev.14.14a>P3-L1 (Dan 7:13), >L1 (to Rev 1:13). Who he is, the one of 1:13 or an angel, is open (D05, H02).

### 2c. Read, not counted (25)

#### Genesis (1446-1406 BC)

- **Gen 28:12** (Gen.28.10a). Read, not counted. «וְהִנֵּה מַלְאֲכֵי אֱלֹהִים עֹלִים וְיֹרְדִים בּוֹ»: the angels of God going up and down on the ladder at Bethel. The Son of Man is not in the passage; John 1:51 takes up the wording of the angels going up and down, and sets the Son of Man where the ladder stood (John.1.50a>L0; section 6).

#### Job (1446-1406 BC)

- **Job 16:21** (Job.16.18a). Read, not counted. «וְיוֹכַח לְגֶבֶר עִם־אֱלוֹהַּ וּבֶן־אָדָם לְרֵעֵהוּ»: Job asks that one argue for a man with God as a son of man does for his neighbour. Usage: a human being.
- **Job 25:6** (Job.25.1a). Read, not counted. «אַף כִּי־אֱנוֹשׁ רִמָּה וּבֶן־אָדָם תּוֹלֵעָה»: Bildad: how much less mortal man, a maggot, and a son of man, a worm. Usage: the phrase stands for man in his lowliness before God.
- **Job 35:8** (Job.35.5a). Read, not counted. «לְאִישׁ־כָּמוֹךָ רִשְׁעֶךָ וּלְבֶן־אָדָם צִדְקָתֶךָ»: Elihu: your wickedness touches a man like yourself, your righteousness a son of man. Usage: a human being, set against God (35:5-7).

#### Psalm 146: no heading, and its content names no person or event that gives a time; the reference gives it only the range of the book, 1446 BC to open

- **Ps 146:3** (Ps.146.3a). Read, not counted. «אַל־תִּבְטְחוּ בִנְדִיבִים בְּבֶן־אָדָם שֶׁאֵין לוֹ תְשׁוּעָה»: do not trust in princes, in a son of man who has no salvation; his breath goes out (146:4). Usage: a mortal.

#### Numbers (1445-1406 BC)

- **Num 21:9** (Num.21.4b). Read, not counted. «וַיַּעַשׂ מֹשֶׁה נְחַשׁ נְחֹשֶׁת וַיְשִׂמֵהוּ עַל־הַנֵּס»: the bronze serpent set on the pole, by which the bitten who looked lived. The Son of Man is not in the passage; John 3:14 compares the lifting up of the Son of Man to it (John.3.13a>L0, explicit comparison; section 6).
- **Num 23:19** (Num.23.18b). Read, not counted. «לֹא אִישׁ אֵל וִיכַזֵּב וּבֶן־אָדָם וְיִתְנֶחָם»: Balaam's oracle sets God apart from «אִישׁ» and «בֶן־אָדָם», a mortal who lies or changes his mind; Rahlfs «οὐδὲ ὡς υἱὸς ἀνθρώπου ἀπειληθῆναι». Usage: «בֶן־אָדָם» in parallel with «אִישׁ» means a human being as set against God. Not the concept.

#### Psalm 8, placed by its heading «לַמְנַצֵּחַ עַל־הַגִּתִּית מִזְמוֹר לְדָוִד»: David, in David's reign (about 1010-970 BC, the reference's reckoning for the Davidic psalms)

- **Ps 8:5** (Ps.8.4a). Read, not counted. «מָה־אֱנוֹשׁ כִּי־תִזְכְּרֶנּוּ וּבֶן־אָדָם כִּי תִפְקְדֶנּוּ»: man, whom God remembers and visits, made a little lower than God and set over the works of his hands (8:6-7); Rahlfs «τί ἐστιν ἄνθρωπος ὅτι μιμνῄσκῃ αὐτοῦ ἢ υἱὸς ἀνθρώπου ὅτι ἐπισκέπτῃ αὐτόν». First hearers: mankind in his dignity under God (Gen 1:26-28). Heb 2:6-9 quotes the Greek and reads it of Jesus (group 2d, O). The Gospels' sayings of the Son of Man do not quote it.

#### Psalm 80, placed by its heading «לַמְנַצֵּחַ אֶל־שֹׁשַׁנִּים עֵדוּת לְאָסָף מִזְמוֹר»: Asaph, David's appointed singer (1 Chr 16:5, 7), in David's time (about 1010-970 BC); the heading may instead name the singers called by his name (Ezra 2:41), and the content (the vine laid waste, 80:13-17) gives no year

- **Ps 80:18** (Ps.80.18a). Read, not counted. «תְּהִי־יָדְךָ עַל־אִישׁ יְמִינֶךָ עַל־בֶּן־אָדָם אִמַּצְתָּ לָּךְ»: a prayer for the man of God's right hand, the son of man whom he made strong for himself. In the psalm the vine is Israel brought out of Egypt (80:9), and 80:16 calls the shoot «בֵּן»; Rahlfs renders 80:16 also «καὶ ἐπὶ υἱὸν ἀνθρώπου ὃν ἐκραταίωσας σεαυτῷ». Whether the king or Israel is meant, the text does not say. No later text takes up the verse (observation O3; U0590 O3).

#### Psalm 144, placed by its heading «לְדָוִד»: David (about 1010-970 BC)

- **Ps 144:3** (Ps.144.3a). Read, not counted. «יְהוָה מָה־אָדָם וַתֵּדָעֵהוּ בֶּן־אֱנוֹשׁ וַתְּחַשְּׁבֵהוּ»: man, whose days are like a passing shadow (144:4), yet God takes note of him. Usage: a mortal, in the words of Ps 8:5; Rahlfs «τί ἐστιν ἄνθρωπος ὅτι ἐγνώσθης αὐτῷ ἢ υἱὸς ἀνθρώπου ὅτι λογίζῃ αὐτόν».

#### Proverbs (from 970 BC, range open)

- **Prov 30:4** (Prov.30.2a). Read, not counted. «מִי עָלָה־שָׁמַיִם וַיֵּרַד»: Agur asks who has gone up to heaven and come down, and «מַה־שְּׁמוֹ וּמַה־שֶּׁם־בְּנוֹ»; Rahlfs «τίς ἀνέβη εἰς τὸν οὐρανὸν καὶ κατέβη». John 3:13 answers in like words; the John link records disagree on whether it is a link (John.3.13a>L2 completed as an allusion; John.P3.concept.30: "not a link at 3.13"). Recorded, handed on (H07).

#### Isaiah (740-681 BC)

- **Isa 51:12** (Isa.51.12a). Read, not counted. «מִי־אַתְּ וַתִּירְאִי מֵאֱנוֹשׁ יָמוּת וּמִבֶּן־אָדָם חָצִיר יִנָּתֵן»: YHWH, who comforts, asks why Zion fears man who dies, a son of man made like grass. Usage: a mortal.
- **Isa 56:2** (Isa.56.1a). Read, not counted. «אַשְׁרֵי אֱנוֹשׁ יַעֲשֶׂה־זֹּאת וּבֶן־אָדָם יַחֲזִיק בָּהּ»: blessed the man who keeps the sabbath. Usage: any human being.

#### Daniel (605-530 BC)

- **Dan 8:17** (Dan.8.15a). Read, not counted. «וַיֹּאמֶר אֵלַי הָבֵן בֶּן־אָדָם»: Gabriel addresses Daniel as Ezekiel is addressed (Dan.P3.sense.15); Rahlfs Old Greek and Theodotion «υἱὲ ἀνθρώπου». Usage.
- **Dan 10:16** (Dan.10.15a). Read, not counted. «וְהִנֵּה כִּדְמוּת בְּנֵי אָדָם נֹגֵעַ עַל־שְׂפָתָי»: one in the likeness of the sons of men touches Daniel's lips; «כְּמַרְאֵה אָדָם» follows in 10:18. Usage: a heavenly figure described by his human likeness, with the particle of comparison, as in 7:13.

#### Jeremiah (from 605 BC, range open)

- **Jer 49:18** (Jer.49.17a). Read, not counted. «לֹא־יֵשֵׁב שָׁם אִישׁ וְלֹא־יָגוּר בָּהּ בֶּן־אָדָם»: of Edom laid waste like Sodom; the same words are used of Hazor (49:33) and Babylon (50:40), and in 51:43 «וְלֹא־יַעֲבֹר בָּהֵן בֶּן־אָדָם». Usage: no human being.
- **Jer 49:33** (Jer.49.30a). Read, not counted. «לֹא־יֵשֵׁב שָׁם אִישׁ וְלֹא־יָגוּר בָּהּ בֶּן־אָדָם»: Hazor; the same usage as 49:18.
- **Jer 50:40** (Jer.50.39a). Read, not counted. «לֹא־יֵשֵׁב שָׁם אִישׁ וְלֹא־יָגוּר בָּהּ בֶּן־אָדָם»: Babylon; the same usage as 49:18.
- **Jer 51:43** (Jer.51.41a). Read, not counted. «לֹא־יֵשֵׁב בָּהֵן כָּל־אִישׁ וְלֹא־יַעֲבֹר בָּהֵן בֶּן־אָדָם»: Babylon's cities; the same usage as 49:18.

#### Ezekiel (593-571 BC)

- **Ezek 2:1** (Ezek.2.1a). Read, not counted. «וַיֹּאמֶר אֵלָי בֶּן־אָדָם עֲמֹד עַל־רַגְלֶיךָ»: the first of 93 verses in which God addresses the prophet «בֶּן־אָדָם» (Ezek.tit.1, form of address; all 93 located by script and read). Rahlfs «υἱὲ ἀνθρώπου». The address sets the prophet, a mortal, before the glory he has seen (1:26-28). It is never a title of another, and Ezekiel never uses it of a figure who comes to God. Not the concept; usage.

#### Luke (AD 30-64)

- **Luke 24:26** (Luke.24.25a). Read, not counted. «οὐχὶ ταῦτα ἔδει παθεῖν τὸν χριστὸν καὶ εἰσελθεῖν εἰς τὴν δόξαν αὐτοῦ;»: the risen Jesus says of «τὸν χριστόν» what he said of the Son of Man (9:22; 17:25; 24:7); so also 24:46. Not counted; recorded for the relation with U0560 and U0096.

#### Ephesians (AD 57-62)

- **Eph 3:5** (Eph.3.1b). Read, not counted. «ὃ ἑτέραις γενεαῖς οὐκ ἐγνωρίσθη τοῖς υἱοῖς τῶν ἀνθρώπων»: mankind in earlier generations. Usage only.

#### Matthew (AD 60-68)

- **Matt 16:21** (Matt.16.21a). Read, not counted. «ὅτι δεῖ αὐτὸν ⸂εἰς Ἱεροσόλυμα ἀπελθεῖν⸃ καὶ πολλὰ παθεῖν»: Matthew's first announcement has «αὐτόν», not the title, where Mark 8:31 and Luke 9:22 have «τὸν υἱὸν τοῦ ἀνθρώπου»; Matthew's question of 16:13 used the title. Not counted by T1; recorded for the relation with U0846 (d12 q28).

#### Mark (from AD 60, range open)

- **Mark 3:28** (Mark.3.28a). Read, not counted. «πάντα ἀφεθήσεται ⸂τοῖς υἱοῖς τῶν ἀνθρώπων, τὰ ἁμαρτήματα»: the general «sons of men», excluded by the entry. Set beside Matt 12:32 and Luke 12:10, where a word against the Son of Man is forgiven.

#### Revelation (AD 81-96)

- **Rev 1:7** (Rev.1.7a). Read, not counted. «Ἰδοὺ ἔρχεται μετὰ τῶν νεφελῶν, καὶ ὄψεται αὐτὸν πᾶς ὀφθαλμὸς καὶ οἵτινες αὐτὸν ἐξεκέντησαν»: Dan 7:13 and Zech 12:10 joined, as in Matt 24:30, but without the title. Not counted (U0542); observation O2.

## 3. The passages that most plainly show the concept

1. **Mark 14:62 and Matt 26:64.** Asked if he is the Christ, the Son of God, Jesus answers by the Son of Man seated at the right hand of the Power and coming with the clouds of heaven.
2. **Dan 7:13-14.** «כְּבַר אֱנָשׁ», coming with the clouds of heaven and given dominion, glory and a kingdom. This is the source whose words the sayings take up.
3. **Mark 2:10.** «ἐξουσίαν ἔχει ὁ υἱὸς τοῦ ἀνθρώπου ἐπὶ τῆς γῆς ἀφιέναι ἁμαρτίας».
4. **Mark 8:31; 9:31; 10:33-34.** The three announcements of his suffering, handing over, death and rising.
5. **Mark 10:45.** «οὐκ ἦλθεν διακονηθῆναι ἀλλὰ διακονῆσαι καὶ δοῦναι τὴν ψυχὴν αὐτοῦ λύτρον ἀντὶ πολλῶν».
6. **Matt 25:31-46.** The Son of Man on the throne of his glory, judging all the nations as king.
7. **John 3:13-14 and 5:27.** He alone came down from heaven. He must be lifted up. Authority to judge is given to him because he is son of man.

## 4. Words and expressions that express the concept (provisional, for the word studies)

### Greek New Testament (SBLGNT)

- **«ὁ υἱὸς τοῦ ἀνθρώπου».** The title, always with both articles in Jesus' sayings (78 verses). It occurs in every case:
  - nominative, e.g. Mark 2:10;
  - genitive, e.g. Matt 24:27;
  - dative, Luke 18:31;
  - accusative, e.g. Mark 8:31.
  - «ὁ υἱὸς μὲν⸃ τοῦ ἀνθρώπου» is broken by the particle (Luke 22:22).
- **«υἱὸς ἀνθρώπου»** without articles.
  - John 5:27, as a predicate: «ὅτι υἱὸς ἀνθρώπου ἐστίν».
  - Heb 2:6, in the quotation of Ps 8:5.
  - With «ὅμοιον» in Rev 1:13; 14:14.
  - These are the forms of the Greek of Dan 7:13 and Ps 8:5. Whether they are the title is left open (D04, D05).
- **Expressions joined to the title.**
  - «ἐρχόμενον ἐπὶ τῶν νεφελῶν τοῦ οὐρανοῦ» (Matt 24:30; 26:64), «ἐν νεφέλαις» (Mark 13:26), «ἐν νεφέλῃ» (Luke 21:27), «μετὰ τῶν νεφελῶν τοῦ οὐρανοῦ» (Mark 14:62). These take up Dan 7:13, the Old Greek «ἐπί» and Theodotion «μετά».
  - «καθήμενον ἐκ δεξιῶν τῆς δυνάμεως» (Matt 26:64; Mark 14:62; Luke 22:69 «τῆς δυνάμεως τοῦ θεοῦ»). This is U0590's expression.
  - «ἐν τῇ δόξῃ τοῦ πατρὸς αὐτοῦ μετὰ τῶν ἀγγέλων» (Mark 8:38; Matt 16:27; Luke 9:26).
  - «ἐπὶ θρόνου δόξης αὐτοῦ» (Matt 19:28; 25:31).
  - «ἡ παρουσία τοῦ υἱοῦ τοῦ ἀνθρώπου» (Matt 24:27, 37, 39), «τῶν ἡμερῶν τοῦ υἱοῦ τοῦ ἀνθρώπου» (Luke 17:22) and «ἐν ταῖς ἡμέραις τοῦ υἱοῦ τοῦ ἀνθρώπου» (17:26), «⸂ἐν τῇ ἡμέρᾳ αὐτοῦ⸃» (Luke 17:24), «ἀποκαλύπτεται» (17:30).
  - «δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν» (Mark 8:31; Luke 9:22; with «αὐτόν» Luke 17:25).
  - «παραδίδοται» (Mark 9:31), «παραδοθήσεται» (Mark 10:33), «μέλλει παραδίδοσθαι» (Luke 9:44), with «εἰς χεῖρας ἀνθρώπων» (Mark 9:31) or «εἰς χεῖρας ἁμαρτωλῶν» (Matt 26:45) (U0788).
  - «καθὼς γέγραπται περὶ αὐτοῦ» (Mark 14:21; Matt 26:24).
  - «οὐκ ἦλθεν διακονηθῆναι ἀλλὰ διακονῆσαι» (Mark 10:45; Matt 20:28); «ἦλθεν γὰρ ὁ υἱὸς τοῦ ἀνθρώπου ζητῆσαι καὶ σῶσαι» (Luke 19:10); «ἦλθεν ὁ υἱὸς τοῦ ἀνθρώπου ἐσθίων καὶ πίνων» (Matt 11:19), «ἐλήλυθεν ὁ υἱὸς τοῦ ἀνθρώπου ἐσθίων καὶ πίνων» (Luke 7:34).
  - «ἐξουσίαν ἔχει ... ἐπὶ τῆς γῆς» (Mark 2:10 and parallels); «κύριός ἐστιν ... τοῦ σαββάτου».
  - John: «ὑψωθῆναι δεῖ» (3:14), «ὑψώσητε» (8:28), «δεῖ ὑψωθῆναι» (12:34), «δοξασθῇ» (12:23), «ἐδοξάσθη» (13:31), «ἀναβαίνοντας καὶ καταβαίνοντας» (1:51), «ἀναβέβηκεν ... καταβάς» (3:13), «ἀναβαίνοντα» (6:62).

### Hebrew and Aramaic

- **«כְּבַר אֱנָשׁ»** (Dan 7:13): "like a son of man", with the particle of comparison. It is a description, not a title, in Daniel (Dan.P3.sense.15).
- **«בֶּן־אָדָם»** and «בֶּן־אֱנוֹשׁ». The general use for a mortal (Num 23:19; Ps 8:5; 144:3; Job 25:6), God's address to Ezekiel (93 verses) and to Daniel (8:17), and «עַל־בֶּן־אָדָם אִמַּצְתָּ לָּךְ» (Ps 80:18). These are usage for the word study, not the concept.

### Greek Old Testament (Rahlfs)

- «ὡς υἱὸς ἀνθρώπου» (Dan 7:13, both Old Greek and Theodotion).
- «υἱὸς ἀνθρώπου» for «בֶּן־אָדָם» (Ps 8:5; 143:3; Num 23:19; Job 25:6).
- «υἱὲ ἀνθρώπου» (Ezek 2:1; Dan 8:17).
- «ἐπὶ υἱὸν ἀνθρώπου» (Ps 79:18 and, for Hebrew «בֵּן», 79:16).
- The Greek never uses the article with the phrase in these places.

### Writings of the same cultures and periods (usage only; translation only)

- **1 Enoch 46:1-4; 48:2; 62:5-14; 69:26-29; 71:14** (Charles, English; `site/data/text/1En.js`).
  - "another being whose countenance had the appearance of a man" with "One who had a head of days" (46:1);
  - "that Son of Man" who is named before the Lord of Spirits (48:2);
  - "Sitting on the throne of his glory" (62:5);
  - "the sum of judgement was given unto the Son of Man" (69:27).
  - Usage: a Jewish writing speaks of a figure described from Dan 7 ("head of days", "appearance of a man") and then calls him "that Son of Man", a heavenly judge on the throne of glory. The wording of the original (Ge'ez, with no Greek in the project for these chapters) is not held. The date of the Parables is citation needed (it would come from a dated edition or study of 1 Enoch 37-71). This is an outside witness to usage only; it does not decide the sense of any Gospel saying.
- **2 Esdras 13:3, 25-26, 32, 51-52** (KJV Apocrypha, English; `2Esd.js`).
  - "that man waxed strong with the thousands of heaven" (13:3);
  - "a man coming up from the midst of the sea" (13:25);
  - "my Son ... whom thou sawest as a man ascending" (13:32).
  - Usage: a figure "as a man", whom God calls "my Son", in a vision built on Daniel's images. The date and the original language are citation needed. Translation only.

## 5. Timeline

Dates are those of the reference of facts.

- **Shown in a vision.** Dan 7:13-14, in the first year of Belshazzar (7:1); Daniel is dated 605-530 BC.
  - The vision gives the kingdom to one like a son of man and, in its interpretation, to the holy ones of the Most High (7:18, 22, 27). It gives no time for the coming but "עַד־עִדָּן וְעִדָּנִין וּפְלַג עִדָּן" for the fourth beast's war (7:25).
- **Spoken by Jesus, during his ministry.**
  - Of the present: authority on earth, lordship of the sabbath, no place to lay his head.
  - Of what must come soon: handed over, killed, raised "after three days" / "on the third day".
  - Of the session: «ἀπ’ ἄρτι» (Matt 26:64), «ἀπὸ τοῦ νῦν» (Luke 22:69).
  - Of the coming: at an hour not known (Matt 24:36, 44; Mark 13:32), with the time words «οὐ μὴ τελέσητε τὰς πόλεις ⸀τοῦ Ἰσραὴλ ἕως ⸀ἂν ἔλθῃ» (Matt 10:23), «εἰσίν τινες ⸂τῶν ὧδε ἑστώτων⸃» (Matt 16:28), «οὐ μὴ παρέλθῃ ἡ γενεὰ αὕτη» (Matt 24:34; Mark 13:30).
  - In John: the hour has come for the Son of Man to be glorified (12:23), and «Νῦν ἐδοξάσθη» (13:31).
- **Said by the text to be fulfilled, and when.**
  - Handed over: the same verb is used in the narratives of the arrest and trial, e.g. Matt 26:45 «παραδίδοται» and Mark 14:41, at the hour the one who hands him over arrives.
  - Killed and raised: the angels at the tomb say «ἠγέρθη» and tell the women to remember the saying of Luke 24:7.
  - Seated at the right hand: Stephen sees him there (Acts 7:56), which is left open in 2b; U0590 holds the session.
  - Lifted up: the narrator says it named his death (John 12:33).
- **Still to come, as the text says.**
  - The coming in the glory of the Father with the angels.
  - The gathering of the elect, the judgement of all nations and the throne of glory (Matt 19:28 «ἐν τῇ παλιγγενεσίᾳ»; 25:31).
- **What the text leaves open.**
  - Whether the time words of Matt 10:23; 16:28; 24:34 and the «ἀπ’ ἄρτι» of 26:64 set the coming within the generation or some of the coming within it (D02; Matt H-03; Mark.P3.H-04).
  - Whether the coming of Dan 7:13 to the Ancient of Days is the same as the coming of the Son of Man to the earth (D02).

**Order of writing of the counted books.**
- Daniel, 605-530 BC.
- Luke, AD 30-64.
- Matthew, AD 60-68.
- John, AD 60-117.
- Mark, AD 60 to open.

The four Gospels overlap one another in the reference of facts. This record gives no direction between them except where a link already holds one; no new link between Gospels is queued.

## 6. Where a later text takes the concept up from an earlier one

Each link was checked in the book's prep/matrix.md, in pass3/links.jsonl (in every form) and in queue.jsonl.

**Dan 7:13-14.** All the links below hold.
- Matt 24:30 → Dan 7:13. Matt.24.29a>L1, corrected to "quotation (unmarked)".
- Matt 26:64 → Dan 7:13. Matt.26.62a>L0, holds, allusion.
- Mark 13:26 → Dan 7:13. Mark.13.24a>L2, in the list Mark.P3.links.holds.
- Mark 14:62 → Dan 7:13. Mark.14.55b>L1, in the same list.
- Luke 21:27 → Dan 7:13. Luke.21.25a>L0, completed.
- John 5:27 → Dan 7:13-14. John.5.25a>L1, completed. Its span is Theodotion «ὡς υἱὸς ἀνθρώπου ἐρχόμενος» with «ἐξουσία».

The wording agrees with the Greek:
- «ἐπὶ τῶν νεφελῶν τοῦ οὐρανοῦ» (Matthew) agrees with the Old Greek;
- «μετὰ τῶν νεφελῶν τοῦ οὐρανοῦ» (Mark 14:62) agrees with Theodotion;
- Aramaic «עִם» is "with".

Left open in 2b (links held):
- Acts 7:56 → Dan 7:13 (Acts.7.54a>P3-L0, added).
- Rev 1:13 → Dan 7:13 and 7:9 (Rev.1.12a>L0, L1, in Rev.P3.links.hold).
- Rev 14:14 → Dan 7:13 (Rev.14.14a>P3-L1, added).
- Rev 14:14 → Rev 1:13 (Rev.14.14a>L1, corrected).

**Ps 110:1 at the session.** Matt.26.62a>L1, Mark.14.55b>L0 and Luke.22.66b>L0 hold (U0590, section 6).

**Other Old Testament texts taken up in sayings of the Son of Man.** All held.
- John 1:51 → Gen 28:12. John.1.50a>L0: the angels going up and down, «ἐπὶ τὸν υἱὸν τοῦ ἀνθρώπου» for «ἐπ’ αὐτῆς».
- John 3:14 → Num 21:9. John.3.13a>L0, explicit comparison.
- Matt 12:40 → Jonah 2:1. Matt.12.38a>L0, back-reference in the words of Scripture.
- Luke 11:30 → Jonah 3:4. Luke.11.29b>L0.
- Matt 24:37 → Gen 7:7. Matt.24.37a>L0.
- Luke 17:26-29 → Gen 7 and 19. Luke.17.26b>L0-L2.
- Matt 24:30 → Zech 12:10, 12. Matt.24.29a>L2, L3.
- Matt 16:27 → Ps 62:13. Matt.16.27a>L0, with a queued note on the wording.
- Luke 19:10 → Ezek 34:16. Luke.19.1b>L1.
- John 3:14 and 12:23 → Isa 52:13. John.3.13a>L1; John.12.23a>L2.
- Luke 18:31-33 → Isa 50:6. Luke.18.31a>L2.

**Two matters in these links are handed on.**
- **Mark 10:45 and Isa 53:11.** Matt 20:28 → Isa 53:11 holds (Matt.20.24a>L0, corrected), but the same saying in Mark was removed (Mark.10.41a>L2, removed). The two book records differ on the same words. This study records both and hands the matter on (H06). No link is queued.
- **John 3:13 and Prov 30:4.** The link John.3.13a>L2 is completed as an allusion in links.jsonl, while the John concept record says "Prov 30:4 (not a link at 3.13)". The book's own records differ (H07).

**Rev 1:7 → Matt 24:30.** Rev.1.7a>L1, completed: the two join Dan 7:13 and Zech 12:10 (O2). Rev 1:7 is not counted here.

**Within each book, the sayings are joined by repetition links, all held.**
- Mark: 9:31 and 10:33 → 8:31 (Mark.9.30a>L0; Mark.10.32a>L0, L1); 14:62 → 13:26 (Mark.14.55b>L2).
- Matthew: 25:31 → 19:28 and 16:27 (Matt.25.31b>L0, L1); 26:64 → 24:30 (Matt.26.62a>L3).
- Luke: 9:44 → 9:22; 18:31 → 9:22, 9:44; 24:7 → 9:22, 18:33, 9:44; 22:48 → 18:31; 18:8 → 17:22 (Luke.P3 "holds").
- John: 6:62 → 3:13; 8:28 and 12:34 → 3:14; 13:31 → 12:23.

**A link proposed (queued).** Luke 17:25 «πρῶτον δὲ δεῖ αὐτὸν πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι ἀπὸ τῆς γενεᾶς ταύτης» → Luke 9:22 «Δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι».
- Type: repetition, within one book, pointing from the later passage to the earlier.
- The four words «δεῖ ... πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι» are shared, and «αὐτόν» is the Son of Man of 17:24.
- The existing links of Luke.17.22a are only the parallel account to Matt 24:23 (L0). No link to 9:22 is in matrix.md, links.jsonl or queue.jsonl.
- The reading it rests on is not open.

**Not queued.**
- Matt 25:31-32 with Dan 7:9-14 (the throne, «πάντα τὰ ἔθνη»), Matt 19:28 with Dan 7:9, 22 (thrones, judgement), and Matt 16:28 with Dan 7:14 (the kingdom). Each shares only a common word with Daniel, so each is recorded as an observation (O4).
- The parallel accounts between the Gospels. The books overlap, and the texts give no basis for a direction.

## 7. Relations to other concepts

- **U0846 (the Son of Man must suffer and be lifted up), contained [recorded].**
  - Mark 8:31; 9:31; 10:33-34; Luke 9:22; 17:25; 24:7; John 3:14; 8:28; 12:34 are counted here and lie within U0846.
  - The standing council decided that Mark's announcements and John's lifting up are one concept (d12 q28). The question raised for the director is not decided here: whether Luke's announcements (held in U0560) and the handing over of Mark 9:31; 10:33 (held in U0788) go with U0846 (section 10).
- **U0788 (the Son of Man is handed over), contained [recorded].** Mark 9:31; 10:33; 14:21, 41; Matt 17:22; 20:18; 26:2, 24, 45; Luke 9:44; 22:22, 48.
*Decided in review 3 by d12, 2027-01-02 (rv3-d02-002):* Option 2, line by line (rule 1 of the decision). The title stands in the Names of U0846 («δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν») and U0788 («ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται»), so a saying whose words are only those is the narrower's, even though the title is also U0828's name (decisions-review2-d05, rule 5; -d07, rule 1). U0828's Description naming the suffering and the handing over does not make them what U0828 holds beyond the narrower, since both narrower entries name them too. The lines are settled so:
- **Withdrawn** (the passage shows only the narrower's wording, and the narrower's study links it or its merged record holds it): Luke.9.44a (9:44), Luke.18.31a (18:31-33), Luke.22.21a (22:22), Luke.22.47b (22:48), Luke.24.1b (24:7), Matt.17.22a (17:22), Matt.26.1a (26:2), Matt.26.20b (26:24), Matt.26.36b (26:45), all U0788's, and Matt.17.10a (17:12), John.8.28a (8:28, whose «ἐγώ εἰμι» U0846's Includes name), John.12.34a (12:34), all U0846's. Each is counted here apart, through the containment.
- **Held** with U0846.H01: Luke.9.18b (9:22), which U0846's study holds out of that unit on a question raised for the project director; if Luke's announcements go with U0846 the line is withdrawn, and if not it stands.
- **Stand:** the lines on U0217's ground (Matt.13.36b, Matt.16.27a, Matt.19.27a, Luke.12.8a, Luke.21.34a), because U0217's entry does not give the title as its own, and the Son of Man's coming in glory, sitting on his throne and confessing before the angels are what U0828 names beyond U0217; Luke.17.22a, whose span is the days of the Son of Man (17:22, 24); and every other line. Matt 20:18 is named in U0828's own Description and held by its merged record, and is left as it stands, as are the passages the Mark and John records hold.
Queue: luke, matthew and john, phase "review 3 of the concept studies, decision by d12". The counts of section 2a do not change; the concept links become 32. Decision: `research/pass3/council/register/decisions-review3-d12.md`.

- **U0217 (the judgement of God and of Christ), contained [recorded].**
  - Matt 13:41; 16:27; 19:28; 25:31-46; Luke 12:8; 21:36; John 5:27.
  - As in the U0217 study of this analyst, only the judgement by the Son of Man lies within U0828. God's own judgement, where no Son of Man is named, does not (U0217.H2). The two overlap.
- **U0542 (the coming of the Lord Jesus), contained [disputed].**
  - The coming of the Son of Man (Mark 8:38; 13:26; Matt 24:27-44; 25:31; Luke 12:40; 17:22-30; 18:8; 21:27, 36) is one part of U0828, and the whole of what U0542 holds of the Son of Man.
  - U0542 also holds the appearing of the Lord Jesus Christ in the letters, where the title is not used (1 Thess 4:16; 2 Thess 1:7; 1 Tim 6:14).
  - This study reads the two as overlapping: U0542 is not wholly beneath U0828. The dispute is handed on (H01), with the members' judgements of the entry.
- **U0590 (Christ seated at the right hand), related (d12 q27).** The two concepts meet at Matt 26:64; Mark 14:62; Luke 22:69; Acts 7:56. Luke 22:69 has the session without the coming.
- **U0565 (the Son of God), related.**
  - At the trial the question is "the Christ, the Son of God" and the answer is the Son of Man (Matt 26:63-64; Mark 14:61-62). Luke's council infers «Σὺ οὖν εἶ ὁ υἱὸς τοῦ θεοῦ;» from it (Luke 22:70).
  - In Matthew the Son of Man asks who he is and is confessed Son of God (16:13-16). John joins the two titles at 1:49-51 and 5:25-27.
  - Related, with no containment shown.
- **U0096 (the Christ), related.** The announcements of suffering follow the confession "the Christ" (Mark 8:29-31; Luke 9:20-22). The crowd sets the Son of Man against the Christ who remains for ever (John 12:34). The risen Jesus says of the Christ what he said of the Son of Man (Luke 24:7, 26, 46).
- **U0560 (the sufferings of the Christ and the glory after them), related.** Luke 9:22; 17:25; 24:7, 26.
- **U0606 (Christ's giving of himself; the ransom), related.** Mark 10:45; Matt 20:28 (Mark.P3.concept.ransom).
- **U0574 (the authority of Jesus), related.** Mark 2:10; Matt 9:6; Luke 5:24; John 5:27.
- **U0553 (the lost sought and found), related.** Luke 19:10.
- **U0845 (glory and glorification), related.** John 12:23; 13:31.

## 8. Divergent readings

- **D01. Dan 7:13: an individual, or the holy ones?**
  - **(a) An individual figure.**
    - He comes to the Ancient of Days and is given dominion (7:13-14). He is set apart from the holy ones, for whom judgement is given (7:22). The comparison «כְּ» describes a figure, as it describes each beast, and each beast stands for a king (7:17).
    - Later Scripture applies the figure to Jesus as one person (Mark 14:62; Matt 26:64; John 5:27; Rev 1:13).
  - **(b) A figure for the holy ones.**
    - The interpretation gives the kingdom to «קַדִּישֵׁי עֶלְיוֹנִין» (7:18) and to «עַם קַדִּישֵׁי עֶלְיוֹנִין» (7:27), and names no son of man. The beasts too are kingdoms (7:23).
  - This is held in the book as H-Dan-08, open for the first hearers.
  - Later Scripture discloses (a), and it also gives the twelve thrones with him (Matt 19:28). This is recorded; the matter is not closed for the first hearers (H04).
- **D02. The time of the coming of the Son of Man** (Matt H-03; Mark.P3.H-04; entry (a)).
  - **(a) Within that generation, and seen "from now".**
    - «οὐ μὴ τελέσητε τὰς πόλεις ⸀τοῦ Ἰσραὴλ ἕως ⸀ἂν ἔλθῃ» (Matt 10:23).
    - «εἰσίν τινες ⸂τῶν ὧδε ἑστώτων⸃ οἵτινες οὐ μὴ γεύσωνται θανάτου ἕως ἂν ἴδωσιν» (16:28).
    - «οὐ μὴ παρέλθῃ ἡ γενεὰ αὕτη ἕως ἂν πάντα ταῦτα γένηται» (24:34).
    - «ἀπ’ ἄρτι ὄψεσθε» to the council (26:64).
    - J. Stuart Russell (tier 8) reads all of these as one coming within the lifetime of the hearers: "Our Lord therefore told His judges that they, or some of them, would live to see Him coming to judgment, or coming in His kingdom" (library copy, lines 7337-7372; also 2325-2345, 4805-4830). This is an outside reading, recorded and tested against the wording.
  - **(b) The coming at the end of the age, to all nations.**
    - «ἐν τῇ συντελείᾳ τοῦ αἰῶνος» (Matt 13:40-41).
    - «⸀συναχθήσονται ἔμπροσθεν αὐτοῦ πάντα τὰ ἔθνη» (25:32).
    - «Περὶ δὲ τῆς ἡμέρας ἐκείνης καὶ ὥρας οὐδεὶς οἶδεν ... οὐδὲ ὁ υἱός» (24:36; Mark 13:32).
    - «οὕτως ἐλεύσεται ὃν τρόπον ἐθεάσασθε αὐτὸν πορευόμενον εἰς τὸν οὐρανόν» (Acts 1:11).
  - **(c) More than one coming in the sayings.**
    - The coming to the Ancient of Days (Dan 7:13 «וְעַד־עַתִּיק יוֹמַיָּא מְטָה»), seen from now at the session (Luke 22:69 has only the session).
    - The kingdom seen by some before death: in the transfiguration that follows at once (Matt 17:1), or in the resurrection.
    - The coming to judge at the end.
  - Left open; handed on (H05).
- **D03. Acts 7:56: is Stephen's use part of the concept?**
  - **(a) Not counted.** The entry excludes "any use of the phrase by another speaker to name Jesus". The Matthew and Mark records say that only Jesus uses it.
  - **(b) Counted.**
    - The entry's exclusion is stated of the Gospels ("in Matthew only Jesus uses it of himself").
    - The same author wrote Luke 22:69 and Acts 7:56, and the words are Jesus' own, «ὁ υἱὸς τοῦ ἀνθρώπου ... ἐκ δεξιῶν ... τοῦ θεοῦ». Stephen sees the saying fulfilled and names the one seen by the name Jesus gave himself.
    - The entry's open matter (c) brings the verse into this study.
  - Why he stands is handed on by the Acts book (Acts.P3.H-08) and in U0590 (U0590.H08). It is not decided here.
  - Left open; handed on (H02).
- **D04. Heb 2:6: the title, or man in general?**
  - (a) The psalm's «υἱὸς ἀνθρώπου» is man, set over creation. Hebrews says «νῦν δὲ οὔπω ὁρῶμεν αὐτῷ τὰ πάντα ὑποτεταγμένα» (2:8) and then «βλέπομεν Ἰησοῦν» (2:9): Jesus fulfils what is said of man.
  - (b) The writer hears in «υἱὸς ἀνθρώπου» the one Jesus named himself, and reads the psalm of him directly.
  - The words have no article, as in the psalm. Left open (H03).
- **D05. Rev 1:13 and 14:14, "one like a son of man".**
  - **Rev 1:13.** It is the comparison of Dan 7:13, not the title. The one seen is the risen Jesus: «ἐγενόμην νεκρὸς καὶ ἰδοὺ ζῶν εἰμι» (1:18).
  - **Rev 14:14: (a) the same one.** The same words and the cloud (Rev.14.14a>L1); «στέφανον χρυσοῦν».
  - **Rev 14:14: (b) an angel.** «ἄλλος ἄγγελος» (14:15) follows, and angels come before (14:6, 8, 9); the one seated is told by an angel to reap.
  - Apparatus: «ὅμοιον ⸀υἱὸν» ] «υἱῷ» Treg RP.
  - Left open (H02).
- **D06. The text of the title at several places** (SBLGNT apparatus).
  - John 9:35 «ἀνθρώπου» WH NA28 ] «θεοῦ» Treg RP. With «θεοῦ» the verse belongs to U0565, not here. It is counted on the SBLGNT text.
  - John 3:13: Treg RP add «ὁ ὢν ἐν τῷ οὐρανῷ».
  - RP adds the title at three places that SBLGNT does not print:
    - Matt 18:11 «Ἦλθεν γὰρ ὁ υἱὸς τοῦ ἀνθρώπου σῶσαι τὸ ἀπολωλός»;
    - Matt 25:13 «ἐν ᾗ ὁ υἱὸς τοῦ ἀνθρώπου ἔρχεται»;
    - Luke 9:56 «ὁ γὰρ υἱὸς τοῦ ἀνθρώπου οὐκ ἦλθεν ψυχὰς ἀνθρώπων ἀπολέσαι, ἀλλὰ σῶσαι».
    - These are not counted, because they are not in the fixed edition.
  - Luke 17:24: «ἐν τῇ ἡμέρᾳ αὐτοῦ» – WH.
  - Recorded, not weighed (H08).
- **D07. The source and sense of the title on Jesus' lips.**
  - **(a) From Dan 7:13-14.** The heavenly figure given dominion. The sayings of the clouds and of authority given take up its words (Mark 14:62; John 5:27). In the Gospels the article points to a known figure, «ὁ υἱὸς τοῦ ἀνθρώπου».
  - **(b) The ordinary Aramaic for "a man" or "this man", used by Jesus of himself** («בַר אֱנָשׁ» means a human being; Dan.P3.sense.15).
    - The sayings of lowliness (Matt 8:20) and of eating and drinking (Matt 11:19 «Ἰδοὺ ἄνθρωπος φάγος») read naturally so.
    - The crowd does not know whom it names (John 12:34).
  - **(c) The mortal man of Ps 8 and Ezekiel**, whom God remembers and sends.
  - Outside reading: 1 Enoch (translation only) shows a Jewish writing calling a heavenly judge "that Son of Man"; its date is citation needed.
  - The text defines the title by what the sayings say. It states no source. Left open (H10).
- **D08. Matt 12:32 and Luke 12:10: a word against the Son of Man forgiven.**
  - (a) The title is Jesus in his present hiddenness: men may misjudge him, but not the Spirit's work.
  - (b) Mark's parallel has the general «τοῖς υἱοῖς τῶν ἀνθρώπων» (3:28), and some read the saying of men in general.
  - The Matthew and Luke wording is the title with both articles. Recorded (H10).
- **D09. Matt 24:30 «τὸ σημεῖον τοῦ υἱοῦ τοῦ ἀνθρώπου».**
  - (a) The sign that is the Son of Man himself, seen coming.
  - (b) A sign in heaven that goes before him.
  - The text names no other sign. Recorded.
- **D10. Mark 10:45 and Matt 20:28 with Isa 53:10-12.**
  - (a) An allusion: «δοῦναι τὴν ψυχὴν αὐτοῦ λύτρον ἀντὶ πολλῶν», with Isa 53:10 «אִם־תָּשִׂים אָשָׁם נַפְשׁוֹ» and 53:11-12 «לָרַבִּים», «רַבִּים». This is held in Matthew (Matt.20.24a>L0).
  - (b) No link: «λύτρον» does not render «אָשָׁם», and the Greek of Isaiah has no «λύτρον». This is the Mark record (Mark.10.41a>L2, removed).
  - The Greek of Isa 53:12 reads «ἀνθ’ ὧν παρεδόθη εἰς θάνατον ἡ ψυχὴ αὐτοῦ» (Rahlfs), with the verb of the handing over (U0788) and «ψυχή». Mark 10:45 has «δοῦναι τὴν ψυχὴν αὐτοῦ». This is recorded for the reading, not weighed.
  - Handed on (H06).

## 9. Observations (perceived from the text; not links)

- **O1.** The title is Jesus' own in all four Gospels, and no letter uses it. This is recorded as the text's own pattern, not as a theme: each Gospel book states it in its own record (Matthew and Mark "only Jesus uses it"; John "the crowd's question").
- **O2.** Matt 24:30 and Rev 1:7 both join Dan 7:13 (the coming with the clouds) and Zech 12:10, 12 (the tribes mourning, the one pierced). Matthew uses the title and Revelation does not. The Revelation record already links the two (Rev.1.7a>L1 → Matt 24:30, completed: "takes up the saying of Jesus that joins Daniel 7.13 and Zechariah 12"). The books do not overlap in the reference (Matthew AD 60-68; Revelation AD 81-96). Rev 1:7 is not counted here, because the title is absent (2c).
- **O3.** Ps 80:16, 18 Greek has «υἱὸν ἀνθρώπου» twice, for «בֵּן» and «בֶּן־אָדָם». No later text takes the verse up.
- **O4.** Thrones and judgement.
  - Dan 7:9 «כָרְסָוָן רְמִיו» has thrones in the plural, and 7:22 says judgement was given for the holy ones.
  - Matt 19:28 sets the twelve on twelve thrones with the Son of Man on the throne of his glory. Matt 25:31-32 sets him on the throne, with all the nations gathered. Matt 16:28 speaks of him coming «ἐν τῇ βασιλείᾳ αὐτοῦ», and Dan 7:14 gives him a kingdom.
  - 1 En 62:5; 69:27-29 (translation) has "that Son of Man" on "the throne of his glory".
  - No words are shared with Daniel beyond these common ones, so these are observations.
- **O5.** «ἀποδοκιμασθῆναι» (Mark 8:31) is the verb of Ps 118:22, which Mark quotes at 12:10 «Λίθον ὃν ἀπεδοκίμασαν οἱ οἰκοδομοῦντες». Mark 9:12 says only «γέγραπται». The text does not join 8:31 to the psalm; this is recorded, not linked.
- **O6.** Each time Jesus is confessed or questioned as the Christ or Son of God, he answers in the title.
  - Peter (Mark 8:29-31; Luke 9:20-22; Matt 16:16 after 16:13).
  - Nathanael (John 1:49-51).
  - The high priest (Mark 14:61-62; Matt 26:63-64).
  - The council (Luke 22:67-69).
  - This is perceived in four books; the text states no reason for it.
- **O7.** John 5:27 «υἱὸς ἀνθρώπου» and Rev 1:13; 14:14 «ὅμοιον ⸀υἱὸν ἀνθρώπου» are the three anarthrous uses of the New Testament outside Heb 2:6. Each stands where Daniel's figure is in view: judgement given (Dan 7:14) or the vision itself.

## 10. The open matters of the entry, as investigated

1. **(a) The time of the coming** (Matt H-03). The readings are in D02. Handed on (H05).
2. **(b) The session, with U0590.** Closed by the council (d12 q27), and recorded as related in section 7. The four places are Matt 26:64; Mark 14:62; Luke 22:69; Acts 7:56. This study adds Luke 22:69, which the entry does not name.
3. **(c) Acts 7:56.** See D03. It is left open whether it is counted (H02). Why he stands stays with Acts.P3.H-08 and U0590.H08.
4. **(d) and (f) The relation to U0542.** See section 7. This study reads the two as overlapping, and the dispute is handed on (H01).
5. **(e) One concept within the unit.** Confirmed by reading.
   - The same title is on the same speaker's lips in the four Gospels.
   - The parallel sayings agree word for word (Matt 9:6 = Mark 2:10 = Luke 5:24; Matt 20:28 = Mark 10:45; Matt 26:64 = Mark 14:62).
   - John adds the descent and ascent, the lifting up and the glorifying; Matthew adds the throne of glory.
6. **The entry's exclusion of "another speaker".**
   - In the Gospels it holds: no one but Jesus uses the title.
   - John 12:34 is counted here as the crowd's report of his own saying, as U0846 also holds the verse (d12 q28).
   - The exclusion's reach outside the Gospels is open (D03-D05; H02, H03).
7. **Luke.** Luke has 25 verses with the title, and no Luke record is merged in this unit. The Luke sayings are held in U0560 (Luke.P3.concept.17) and U0542 (Luke.P3.concept.36). A concept link is queued for each Luke passage counted. The Books field lacks Luke and Daniel (H09).
8. **The question raised for the director at U0846** (Luke's announcements; the handing over of Mark 9:31; 10:33). It is not for this study to decide, and is not decided. Recorded in section 7.

## 11. Changes queued

The queue has lines in 5 books, with the phase "concept study U0828" and analyst s-U0828. They are appended only.

- **Concept links (46).** One line for each counted passage that no merged record holds:
  - Daniel 1 (Dan.7.13a).
  - Luke 22, every Luke passage counted.
  - Matthew 18, the passages of Matthew not among the seven named.
  - John 5 (John.6.26a, John.6.52a, John.8.28a, John.12.34a, John.13.31a).
  - Each line gives the span exactly as printed, the edition and the test.
- **A link (1).** Luke.17.22a → Luke 9:22, repetition (section 6).
- **Readings (3).**
  - John.9.35a: D06, the reading «θεοῦ» Treg RP.
  - Matt.24.29a: D09, the sign of the Son of Man.
  - Mark.10.41a: D10, added to the removed link record.
- **Not queued.**
  - No concept link for the four passages left open (2b).
  - No link between the Gospels (they overlap).
  - No link for the observations O2-O7.

## 12. Matters handed on

The matters are in handed-on.jsonl, each with its passages, every option with its support, and what would settle it.

- U0828.H01: U0542 beneath U0828 [disputed].
- U0828.H02: other speakers' uses outside the Gospels, Acts 7:56; Rev 1:13; 14:14.
- U0828.H03: Heb 2:6.
- U0828.H04: Dan 7:13, an individual or the holy ones, for the first hearers (with H-Dan-08).
- U0828.H05: the time of the coming (with Matt H-03 and Mark.P3.H-04).
- U0828.H06: Mark 10:45 / Matt 20:28 and Isa 53, where the book records differ.
- U0828.H07: John 3:13 and Prov 30:4, where the John records differ.
- U0828.H08: the text of the title (John 9:35; 3:13; the RP additions).
- U0828.H09: the Books field (add Luke and Daniel).
- U0828.H10: the source and sense of the title; Matt 12:32 / Luke 12:10 with Mark 3:28.

No matter is closed in this record.

## 13. Sources

- **Hebrew and Aramaic.** WLC (OSHB), plain.md.
- **Greek New Testament.** SBLGNT, plain.md. The SBLGNT apparatus is the repository copy.
- **Greek Old Testament.** Rahlfs (CCAT, library) at Dan 7:9-14, 22, 27; 8:17; 10:16; Ps 8:5; 79:16, 18; 143:3; 145:3; Num 23:19; 21:9; Gen 28:12; Job 16:21; 25:6; 35:8; Isa 51:12; 56:2; Ezek 2:1; Prov 30:4. Swete at Dan 7:13-14 (repository).
- **Writings of the period.** 1 Enoch (Charles) and 2 Esdras (KJV Apocrypha), apocrypha-pseudepigrapha branch, English translations only. Their dates are citation needed.
- **Tier 8.** J. Stuart Russell, The Parousia (library, INDEX line 22).
- **Lexicon.** None was consulted. The senses stated are read from the contexts cited.
- **Project records.**
  - The three merged records.
  - Dan.P3.reading.1, H-Dan-08, Dan.P3.sense.15 and Dan.P3.title.8.
  - Ezek.tit.1.
  - The link records named above.
  - The entries of U0542, U0846, U0788, U0590 and U0217.
  - The record of U0217 (this analyst, as s-U0217).
  - The council decisions d08 and d12 as the entries cite them.
- No modern copyrighted translation is quoted. English renderings are the analyst's own, except the quotations from Charles's 1 Enoch and the KJV Apocrypha, which are in the public domain.
