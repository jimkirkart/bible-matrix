# Review 2 of the concept studies: member d01

Pass 3, phase 4, "Review of the concept studies". Standing council member d01, 2027-01-02. Assignment: `/home/user/tools/council/review2-d01.md`. This is the second review, of the 44 studies finished since the first. d01's share is four studies, and d01 took part in writing none of them: U0198, U0115, U0093 and U0548. They were reviewed in that order.

**What each study was tested against.**
- The Pass 3 instructions: phase 4, "How Scripture is read", "Review of the concept studies" and "Links".
- `instructions/pass3/BRIEF-concept-study.md` and the specification of meaning.
- The rules at the head of the four decision files of review 1 (`council/register/decisions-review1-d01.md`, `-d04.md`, `-d07.md`, `-d10.md`). They are cited below as "d01 rule n", "d04 Rn", "d07 Rn" and "d10 rule n".
- The points from the first review that the studies' assignments added (`/home/user/tools/studies/U0158.md`).

**Texts read.**
- `source/bible/<book>/pass3/prep/plain.md` (WLC/OSHB; SBLGNT), with each book's `prep/matrix.md`, `pass3/links.jsonl` and `queue.jsonl`.
- The Greek Old Testament in the CCAT Rahlfs of the library (`sources/ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/`).
- The SBLGNT apparatus in the library (`sources/raw.githubusercontent.com/LogosBible/SBLGNT/master/data/sblgntapp/text/`).
- The reference of facts (`facts/order-of-writing.json`) for the signatures the studies added.

**How the checks were made.** For each study:
- Every Hebrew, Aramaic and Greek quotation in the record was located in the edition: strictly (NFD), then loosely (without accents, maqaf and marks), and, for the Greek Old Testament, in Rahlfs. Each quotation found only loosely was then read against its verse.
- Each queued concept link was checked for a passage id that exists and a span that lies inside that passage's verses.
- Each queued link between passages was checked for direction and for exact words at both ends.
- Each claim about the Greek or the apparatus was read at its place.
- Each handed-on matter was read against the record.

Scripts located words and printed text. Every finding below was judged by reading. Queue lines added in this review carry the phase "review 2 of the concept studies". Register entries are in `council/register/review2-d01.md`. Notes: `council/notes/2027-01-02-d01-review-2.md`.

---

## U0198. Ḥesed (חסד): loyal kindness within a bond

**What I read.**
- The entry (concept list 21.1.2, with 21.1.2.1-2).
- `concepts/U0198/record.md` (210 passages, 231 verses, sections 1-13), `notes-s-U0198.md` and `handed-on.jsonl` (H1-H10), in full.
- The 158 queue lines of phase "concept study U0198" in 29 books, and the 51 of phase "concept study U0198 (correction)" in 10 books.
- In Hebrew, with context:
  - every passage of group A in section 2a, read at its verse and the verses around it;
  - Gen 19; 24; 1 Sam 20:1-42; 2 Sam 9; 15:19-22; Ruth 1-4; Hos 2; 4; 6; Mic 6:6-8; 7:1-20;
  - the set-aside verses of section 2c, enough of them to judge the line between a designation and the concept (Ps 4:4; 30:5; 37:28; 50:5; 148:14; 149; 1 Sam 2:9; Prov 2:8; 14:34; Esth 2:9, 17; Job 37:13).
- In Greek, the New Testament verses of sections 2a and 2d, and every Greek Old Testament reading the record cites (among them Gen 19:19; 20:13; 21:23; 24:12, 27, 49; 32:11; 40:14; 47:29; Exod 15:13; Jer 3:12; Prov 11:17; 20:6; 2 Chr 35:26; Ruth 2:20), in Rahlfs.
- The link records of Luke 1:51-75 (`luke/pass3/links.jsonl`), for the new link K07.

The quotations stand in the edition, apart from those corrected below. Some quotations differed from the edition only in the order of combining marks (for example «חַסְדְּךָ» with the dagesh after the sheva). These are the same text, and they are not findings. Every queued span lies within its passage. First hearers are kept apart from later disclosure, in K05 and K08 explicitly. The new link Luke 1:72-73 → Mic 7:20 is sound. It points from the later text to the earlier. Four words stand together at both ends: ἔλεος/חֶסֶד, Abraham, "our fathers" and the oath. This is a run of shared words, not one word (d01 rule 2, d10 rule 1), and the Luke analyst already links 1:54-55 to the same verse (Luke.1.51a>L0). The outside sources are marked "citation needed" where the library lacks them (the Targum and Peshitta of Job 6:14; the Hebrew of Sirach). The signatures for Ruth and Esther are the analyst's first under any of its study names.

### Plainly wrong (corrected)

1. **2 Sam 15:20, the Greek** (section 2a; section 4). The record said that "the Greek does not render the words" «חֶסֶד וֶאֱמֶת». Rahlfs, 2 Kgdms 15:20, ends «καὶ κύριος ποιήσει μετὰ σοῦ ἔλεος καὶ ἀλήθειαν». The Greek renders the words, and it supplies the subject and the verb that the Hebrew leaves unwritten. The correction is marked under the verse. 2 Sam 15:20 is added to section 4's list of places where ἔλεος renders חֶסֶד. No queue line is needed: the queued concept link for 2Sam.15.19a says nothing of the Greek.
2. **1 Sam 20:8, 14-15, the count and the speaker** (section 7, under U0138). The record said that "what Jonathan asks in the covenant of YHWH is called ḥesed four times (1 Sam 20:8, 14, 15)". The noun stands three times, once in each verse. And 20:8 is David's request to Jonathan («וְעָשִׂיתָ חֶסֶד עַל־עַבְדֶּךָ כִּי בִּבְרִית יְהוָה הֵבֵאתָ אֶת־עַבְדְּךָ עִמָּךְ»), not Jonathan's. Corrected and marked. The support for the study's reading (H3) does not change. H3 states the count rightly ("three times") but carries the same slip about the speaker. It is noted in the record and not changed in `handed-on.jsonl`.
3. **Quotations not as the edition prints them.** Each is corrected in place and marked, with the earlier form kept. None of the queue spans is affected.
   - Matt 23:23, twice (sections 1 and 4): «τὴν κρίσιν καὶ τὸ ἔλεος καὶ τὴν πίστιν» left out SBLGNT's marks. Section 2a already quotes it rightly as «τὴν κρίσιν καὶ ⸂τὸ ἔλεος⸃ καὶ τὴν πίστιν».
   - Luke 10:37 (section 1): «ὁ ποιήσας» for the edition's «Ὁ ποιήσας». Section 2a has it right.
   - 1 Pet 1:24 (K10): «πᾶσα δόξα αὐτῆς» for «πᾶσα δόξα ⸀αὐτῆς».
   - Prov 2:8 (section 2c): «וְדֶרֶךְ חסידו יִשְׁמֹר» was quoted without the ketiv marked. The first review's point requires the mark, and the record gives it at 1 Sam 2:9 and Ps 59:11. Marked (ketiv; qere «חֲסִידָיו»).

### Left open by the text (readings added)

1. **D15. 2 Sam 15:20, whose ḥesed.** The record counts the verse as YHWH's ḥesed. The Hebrew names no one. (a) YHWH's, as a wish: 2 Sam 2:6 has the same pair with YHWH as subject, and the Greek supplies «κύριος ποιήσει». (b) David's or Ittai's: the pair stands straight after «שׁוּב וְהָשֵׁב», of a foreigner released from service, and ḥesed is done within such bonds (3:8; 16:17). In either reading the verse names ḥesed within a bond, so the concept link stands.

### Other findings (dispute register)

- **rv2-d01-001.** The 51 correction lines link the U0418 and U0138 passages to U0198 as well. For U0418 they go against the council's d01 rule 5 ("is not given a second concept link"). They follow the first review's point. U0138's containment is disputed, so the two sets are not alike.

### The matters the study handed on

H1-H10 are sound. Each rests on wording correctly quoted, and each states its options fairly. Two notes:
- H3's slip about who asks at 1 Sam 20:8 is corrected in the record (correction 2).
- H9 says the idiom ποιεῖν ἔλεος μετά stands at Jas 2:13. It does not: Jas 2:13 has «τῷ μὴ ποιήσαντι ἔλεος», without μετά. Section 4 of the record states this rightly ("It rests on ποιεῖν ἔλεος"). The option in H9 is not affected.

H10 (passages of U0052 and U0519 linked to U0198 as well) should be decided with rv2-d01-001 and with d01 rule 4 ("one member or word of a formula that another concept holds as a whole, is not a basis").

**Count for U0198: corrections 3; readings added 1; register entries 1.**

---

## U0115. The kinsman-redeemer, redemption and release in the jubilee

**What I read.**
- The entry (concept list 55, with U0171 at 55.1).
- `concepts/U0115/record.md` (36 passages, sections 1-9), `notes-s-U0115.md` and `handed-on.jsonl` (U0115.H01-H05), in full.
- The 24 queue lines of phase "concept study U0115" in 8 books, and the Leviticus analyst's line in `ruth/pass3/queue.jsonl`.
- In Hebrew: Lev 25:1-55 and 27:1-34 in full; Ruth 2:19-4:17; Num 5:5-10; 36:1-9; Jer 32:6-15; 34:8-22; Ezek 7:10-13; 11:14-17; 46:16-18; Isa 61:1-3; Neh 5:1-13; and the passages the record sets apart, enough of them to judge its line (Exod 21:2-8; Deut 15:12; Isa 58:6; Prov 23:10-11 with 22:22-23 and Jer 50:34; 1 Kgs 16:11).
- In Greek: Luke 4:16-21.
- The Greek Old Testament readings the record cites, in Rahlfs (Lev 25:10, 25; Num 5:8; Ruth 2:20; 4:4, 5, 14; Ezek 7:12-13; 11:15; Jer 39:7-8).
- The link records named in section 5: Isa.61.1a>P3-L1, Neh.L.new.9, Jer.P3.L.174, Ezek.46.16a>L0 and Ruth.4.3a>L0. Each stands as the record says.

All the quotations stand in the edition. The quotations that the strict check did not find are of two kinds:
- those that run over a verse break;
- the ketiv/qere forms, which the record marks as its Editions section says («ketiv ⟨qere: …⟩»).
The word counts of section 3 were checked by reading. They are right for גֹּאֵל, for גְּאֻלָּה and for the verb in Ruth 3:13; 4:4, 6. Every queued span lies within its passage. The tests of section 1 are applied to every passage in section 2, and the passages within the entry's range that fail them are set apart and handed on (H04), as the first review's point requires. Isa 61:1-2 and Luke 4:18-21 keep the first hearers apart from what Luke 4:21 says was fulfilled. The outside readings of Josephus (English only, and said to be so) and Tobit are recorded and tested against the wording, and they are not followed. The signature for Ruth is the analyst's first under any of its study names.

### Plainly wrong (corrected)

1. **Q01, the link Ezek 7:13 → Lev 25:27-28** (section 5; D09; section 9).
   - The study queued a link (allusion) from Ezek.7.10a to Lev.25.25a. Its record says that the reading it rests on is open (D09 (a) against (b)).
   - The council's d10 rule 3: "Where a link would rest on one reading of a passage that the text leaves open, the link is not made while the reading is open. The relation is recorded as an observation beside the divergent reading."
   - The two ends also share only the common words «מִמְכָּר» and שׁוּב. No run of words or mark of citation points to Lev 25 in particular (d01 rule 2).
   - Corrected: Q01 is withdrawn by a line appended to `ezekiel/queue.jsonl`. The line asks for an observation with the wording at both ends and both readings. The record is marked at P32, in the table of section 5, at D09 and at Q01. The earlier wording is kept.
2. **Section 3, the Qal of גאל: Lev 25:33 missing.** «וַאֲשֶׁר יִגְאַל מִן־הַלְוִיִּם» stands in a counted passage (P06). It is the one Qal of the chapter that the list of the verb's uses leaves out. Added and marked, and who its subject is was left to the word study. No queue line is needed.

### Left open by the text (readings added)

None. The record states each open reading with its support (D01-D14).

### Other findings (dispute register)

- **rv2-d01-002.** Ezek 7:10-13 is counted, and linked to the concept, on reading D09 (a). The record keeps that reading open and does not hand it on (d01 rules 1 and 4).

### The matters the study handed on

H01-H05 are sound. Each states its passages in words correctly quoted, and gives both options.
- H02 should be read with d01 rule 4 ("a concept is never read into a word simply because the word occurs"). The study counts Jer 34:8-20 by the word «דְּרוֹר» alone ("the word only"). The release kept there is the seventh year's (34:14, from Deut 15:12), and the record says so. Whether the words of Lev 25:10, taken up by Jeremiah (the held link Jer.34.8a>L0), bring the passage into this concept is part of what H02 asks. So it is not entered again.
- H03 (Prov 23:10-11) rightly leaves the referent of «גֹּאֲלָם» open, against U0255.

**Count for U0115: corrections 2; readings added 0; register entries 1.**

## U0093. YHWH reigns: the kingship, throne and rule of YHWH over all

**What I read.**
- The entry (concept list 43, and 62.4).
- `concepts/U0093/record.md` (106 passages, sections 1-13), the notes and `handed-on.jsonl` (HO-U0093-01..08), in full.
- The queue lines of phase "concept study U0093" in every book they stand in, with their spans against the passage ranges of the matrices.
- In Hebrew and Aramaic: each quoted passage at the verses the record cites. I checked every quotation against the edition by script and read the verse wherever the check did not find it. I read the context more widely where a finding turned on it: Jer 8:18-9:2 and 10:1-16, Num 23:18-24, Deut 33:2-5, Isa 40:21-23 and Isa 6:1-5.
- In Greek: Rev 4:2-11, 7:15, 19:4-8 and each other New Testament passage at the verses cited; the SBLGNT apparatus at each place the record cites it; and the Rahlfs readings it cites (Num 23:21; Deut 33:5; Pss 92, 96, 98 Rahlfs).

Most quotations stand in the edition. The ketiv forms are marked (K), as the Editions section says. The exceptions are corrected below. The queued spans lie within their passages, except for the one at Rev.19.6a (correction 1). The tests (a)-(c) of section 1 are stated before the passages and named at each one.

### Plainly wrong (corrected)

1. **P104, Rev 19:4-6: a span outside its passage, and a passage id left out.**
   - The queued concept link on Rev.19.6a has the span «τῷ θεῷ τῷ καθημένῳ ἐπὶ ⸂τῷ θρόνῳ⸃ ... Ἁλληλουϊά, ὅτι ἐβασίλευσεν κύριος, ὁ ⸀θεός, ὁ παντοκράτωρ». Rev.19.6a runs 19:6-8, but the first words stand at 19:4, in Rev.19.4a (19:4-5).
   - Corrected by two lines appended to `revelation/queue.jsonl`. The first limits the Rev.19.6a span to «ὅτι ἐβασίλευσεν κύριος, ὁ ⸀θεός, ὁ παντοκράτωρ». The second links Rev.19.4a at «τῷ θεῷ τῷ καθημένῳ ἐπὶ ⸂τῷ θρόνῳ⸃», basis "named" (test (b), the throne).
   - The record is marked at P104, in the count (143 ids, 106 queued) and in section 13.
2. **Section 4, Isa 40:22.** The quotation «יֹשֵׁב עַל־חוּג הָאָרֶץ» lacked the article, which the edition prints: «הַיֹּשֵׁב». P44 quotes it rightly. Corrected from the edition and marked.
3. **Section 10 (m), 1 Tim 1:17.** The record quotes the apparatus as «+ σοφῷ RP». The file prints «+ σοφῶ RP», without the iota subscript. Corrected to the file's form and marked. The sense is unchanged.
4. **Section 1, the entry's quotation given as Rev 4:2.** «ὁ καθήμενος ἐπὶ τοῦ θρόνου» does not stand at Rev 4:2, which reads «ἐπὶ τὸν θρόνον καθήμενος» (so P99). The words stand at Rev 7:15, with the marks «ὁ καθήμενος ἐπὶ ⸂τοῦ θρόνου⸃». The slip is the entry's, and the record repeated it. A note was added beneath the line, and the earlier wording is kept. The entry's Name field has the same citation. That belongs to the list and is noted here for it, not corrected.

### Left open by the text (readings added)

None. The open readings are stated with both sides in section 10 (a)-(m).

### Other findings (dispute register)

- **rv2-d01-003.** Jer 8:19 is counted and linked on the reading "her king" = YHWH, which section 10 (c) keeps open. Num 23:21 and Deut 33:5 stand on the same kind of ground, yet they are set apart and handed on (d04 R4; d01 rule 1; d10 rule 3).
- **rv2-d01-004 (for the list).** The entry's Books field names twelve books. The study counts passages in sixteen more.

### The matters the study handed on

HO-U0093-01..08 are sound. Each names its passages by id, quotes the wording correctly, and states both options with their support.
- HO-U0093-02 (the kingdom of God and of Christ, 1 Cor 15:24-28; Rev 11:15; 12:10) is the same matter as the disputed placement of U0548. It should be decided together with U0548's HO matters.
- HO-U0093-07 (the sense of «יְהוָה מָלָךְ», "has become king" or "reigns") rightly includes Rev 19:6 «ἐβασίλευσεν». After correction 1 its passage id Rev.19.6a still stands.
- HO-U0093-08 should be read together with rv2-d01-003.

**Count for U0093: corrections 4; readings added 0; register entries 2.**

## U0548. The kingdom of God, the kingdom of heaven, the kingdom of God and of Christ

**What I read.**
- The entry (concept list 217).
- `concepts/U0548/record.md` (122 passages, sections 1-13), `notes-s-U0548.md` and `handed-on.jsonl` (HO-U0548-01..08), in full.
- The 107 queue lines of phase "concept study U0548" in 13 books, with their spans against the passage ranges of the matrices.
- In Greek: each counted passage at the verses cited. I checked every quotation against the edition by script and read the verse wherever the check did not find it. I read the context more widely where a finding turned on it: Rom 5:12-21 and 6:12; Rev 20:4-6; 22:5; 1 Cor 4:8; Mark 1:15; Matt 18:8-9.
- The SBLGNT apparatus at each place of section 10. Each reading stands in the file as the record gives it.

The quotations stand in the edition, except the two accents corrected below. The lemma forms of section 4 are marked as lemmas. Every queued span lies within its passage. The tests (a)-(d) of section 2 are named at each passage. The passages set apart in section 9 are set apart on stated grounds, tested against the wording.

### Plainly wrong (corrected)

1. **Section 9, Rom 5:17: the reason misstated.** The record sets apart Rom 5:14, 17, 21; 6:12 because "'reign' here is the reign of a power over men". That holds for death (5:14, 17a), sin (5:21; 6:12) and grace (5:21). But in 5:17 the subject of «βασιλεύσουσιν» is «οἱ τὴν περισσείαν τῆς χάριτος ... λαμβάνοντες», people who receive grace, and they reign. A note is added beneath the line, and the earlier wording is kept. The first ground, that the wording does not name the kingdom, stands. Whether 5:17 should be counted is not settled here (rv2-d01-005).
2. **Two accents at the end of quotations** (section 7, Mark 1:15; section 9, Matt 18:8-9). «Πεπλήρωται ὁ καιρός» and «εἰσελθεῖν εἰς τὴν ζωήν» are the edition's «καιρὸς» and «ζωὴν», since a word followed by more words keeps the grave accent. Both were corrected from the edition and marked.

### Left open by the text (readings added)

None. The open readings are stated in section 10 and in the handed-on matters.

### Other findings (dispute register)

- **rv2-d01-005.** Rom 5:17 is set apart for not naming the kingdom, yet test (c) counts 1 Cor 4:8, Rev 20:4, 6 and 22:5, which do not name it either (d04 R4).
- **rv2-d01-006 (for the list).** The entry's Books field leaves out six books in which the study counts passages.

### The matters the study handed on

HO-U0548-01..08 are sound. Each names its passages by id, quotes the wording correctly, and states both options with their support.
- HO-U0548-01 and -02, on the relation to U0093 and U0389, are the same matters as HO-U0093-02 on the U0093 side. The council should decide them together.
- HO-U0548-03 rightly waits on -02, as the council decided.
- HO-U0548-08 (Matt 11:12; Luke 16:16; 17:21) keeps the senses of «βιάζεται» and «ἐντὸς ὑμῶν» open, as the text leaves them.

**Count for U0548: corrections 2; readings added 0; register entries 2.**

## Totals

**Four studies: corrections 11 (U0198 3, U0115 2, U0093 4, U0548 2); readings added 1 (U0198); register entries 6 (rv2-d01-001 to -006, two of them for the list).** Queue lines appended in phase "review 2 of the concept studies": 3 (one in `ezekiel/queue.jsonl`, two in `revelation/queue.jsonl`).
