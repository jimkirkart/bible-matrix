# Review 3 of the concept studies: member d02

Pass 3, phase 4, "Review of the concept studies (part of phase 4)". Standing council member d02, 2027-01-02. This is the third review. d02's share is seven studies, none of which d02 took part in writing: U0058, U0828, U0517, U0107, U0409, U0560 and U0056. They are set out below in that order.

Tested against: the Pass 3 instructions (phase 4; "How Scripture is read"; "Review of the concept studies"; "Links"), `BRIEF-concept-study.md`, `specification-of-meaning.md`, `BRIEF-concept-council.md`, and the rules in force when each study was written. U0058, U0107 and U0828 were written under the rules of review 1 (`council/register/decisions-review1-d01.md`, `-d04.md`, `-d07.md`, `-d10.md`; decided about 05:45). U0409, U0056, U0517 and U0560 were written after the decisions of review 2 (`decisions-review2-d02.md`, `-d05.md`, `-d07.md`, `-d08.md`, `-d11.md`, with d07's consolidation at their head) and are judged by them. What the later rules would change in the earlier studies is set out separately, under "Under the later rules". Each study's entry is its section of `council/concept-list.md`. Texts read: `source/bible/<book>/pass3/prep/plain.md` (WLC/OSHB; SBLGNT), the matrix and `pass3/links.jsonl` of the books concerned, the SBLGNT apparatus in `sources/texts/translations-and-variants/variants/sblgntapp/`, the Greek Old Testament from the CCAT morphological text of Rahlfs, and the Targum files from Sefaria in the source library. Scripts (in `/home/user/scratch/council-g02/`, outside the repository) printed verses, located every quoted Hebrew and Greek word in the edition, pointed and unpointed, checked every queued span and passage id against plain.md and matrix.md, and dumped each study's queue lines. The scripts judged nothing; every finding below rests on reading.

Register entries are in `council/register/review3-d02.md`. Notes: `council/notes/2027-01-02-d02-review-3.md`. Queue lines added in this review carry the phase "review 3 of the concept studies". Every note added to a record begins "Corrected in review 3 by d02" or "Added in review 3 by d02", with the date and the reason, and keeps the earlier wording.

---

## U0058. The hardening of the heart

Analyst A14 (s-U0058), written 07:27-07:33. Judged by the rules of review 1.

### What I read

- The entry (concept list 24), the record in full (40 passages in 17 books, sections 1-13), the notes, `handed-on.jsonl` (H1-H6) and the 23 queue lines of phase "concept study U0058" in their books.
- In the original, every counted passage: Exod 4:21; 7:3-4, 13-14, 22; 8:11, 15, 28; 9:7, 12, 34-35; 10:1, 20, 27; 11:10; 13:15; 14:4, 8, 17; Job 9:4; Ps 95:7-11; Deut 2:30; Josh 11:20; 1 Sam 6:6; Prov 28:14; Isa 63:17; Dan 5:20; Ezek 2:4; 3:7-9; 2 Chr 36:13; Zech 7:11-12; Heb 3:7-15; 4:7; Rom 2:5; 9:17-18; Matt 19:8; Mark 10:5; 16:14; Acts 19:9.
- Of those set aside: the stiff neck (Exod 32:9; Deut 10:16; 2 Kgs 17:14; Jer 7:26; Neh 9:16-17), Isa 6:10 and its quotations, John 12:40, Rom 11:7, 25, 2 Cor 3:14, Eph 4:18; and, not named by the record, Isa 48:4 and Jer 5:3.
- The Greek of Exod 8:11; 10:1; 13:15; 14:8; Deut 2:30; Ezek 2:4; 3:7; Zech 7:12; 4 Kgdms 2:10, and Daniel OG (which has no 5:20), in Rahlfs.
- The outside writings the record uses: Josephus (the library's Whiston text), Jubilees 48:15-17, Sirach 3:26 and 16:10 and 1 Esd 1:46 (read from the apocrypha-pseudepigrapha branch with `git show`).

Every quotation stands in the edition as quoted. The only words not found are the Qere of Dan 5:21 and the RP reading «ἐξ ὑμῶν τις» at Heb 3:13, both marked as such in the record. Every queued span stands in plain.md, and every passage id covers its verse. The links the record names (Deut.2.30a>L0, Josh.11.19a>L0, 1Sam.L.new.3, 1Sam.6.4a>L0, Ps.95.7c>L0, Heb.3.7a>L0, Heb.3.12a>L0, Heb.4.1b>L1, Rom.9.17a>L0 and L1) stand in the matrix or in `pass3/links.jsonl` as the record states them, and each joins the words it names at both ends. The facts: the record's note that Job has seven signatures and that A14 had signed it already as s-U0252 is true, so no signature was owed. The claim that קשׁח stands only at Isa 63:17 and Job 39:16 is true of the Hebrew text.

### Plainly wrong (corrected)

1. **The placement of Ps 95 and the direction of Ps 95:8 → Exod 17:7.** The record says "Ps 95 has no Hebrew heading ... The record does not date the psalm more closely than the collection", and section 7 states "Ps 95:8 takes up Exod 17:7" with no basis of direction. Psalms and Exodus overlap in the reference of facts. The rule in force is that a psalm is placed by its heading or its content, with the basis stated (d01 rule 3), and that events told as past are a basis of direction (d07 R2). Ps 95 tells the wilderness as past: «אֲשֶׁר נִסּוּנִי אֲבוֹתֵיכֶם» (95:9), «אַרְבָּעִים שָׁנָה אָקוּט בְּדוֹר» (95:10), the oath (95:11). The content places the psalm after the forty years and gives the direction the record states; the record gave neither. **Changed:** a dated note after the Order of writing and under the section 7 line, keeping the earlier wording, with the Greek heading and Heb 4:7 «ἐν Δαυὶδ λέγων μετὰ τοσοῦτον χρόνον» kept apart as what the Greek and the later text say. **Queued:** one line in `psalms/queue.jsonl` on Ps.95.7c recording the basis of the direction of Ps.95.7c>L0; the link itself is unchanged. The concept line on Ps.95.7c is not made wrong by this.

### Left open by the text (readings added)

1. **Exod 13:15, «כִּי־הִקְשָׁה פַרְעֹה לְשַׁלְּחֵנוּ».** The record counts it as the hardening "described". The words also bear the idiom "made it hard (was loath) to send us", with the Hiphil and an infinitive, as in 2 Kgs 2:10 «הִקְשִׁיתָ לִשְׁאוֹל» and Gen 35:17 «בְהַקְשֹׁתָהּ בְּלִדְתָּהּ». The Greek renders Exod 13:15 «ἐσκλήρυνεν ... ἐξαποστεῖλαι» and 4 Kgdms 2:10 «ἐσκλήρυνας τοῦ αἰτήσασθαι» alike, so it does not decide. Added to section 8 as D4, with "citation needed" for a lexicon or commentary. Nothing is corrected: the passage is counted on its wording under review-1 rules, and the reading does not make the count plainly wrong.

### Other findings (dispute register)

1. **rv3-d02-001.** Isa 48:4 «כִּי קָשֶׁה אָתָּה» and Jer 5:3 «חִזְּקוּ פְנֵיהֶם מִסֶּלַע» meet T1 in its "described" form as the record states it, but are neither counted nor recorded as read. Options: count them (with H2), or record them beside the excluded stiff neck.

### The matters the study handed on

H1-H6 are sound and are not repeated. H2 (the reach of the concept beyond Pharaoh) is the largest: the entry's Description is of Pharaoh, and the record counts 19 passages outside Exodus, each queued "subject to U0058.H2". H4 (the overlap with U0105 at Ps 95 and Hebrews) and H5 (the agent in Exodus) are rightly left open. The queued link Q-L1 (Ezek 3:7 → 2:4, repetition within the book, «חִזְקֵי־לֵב» / «וּקְשֵׁי־לֵב») joins words at both ends and runs from the later verse to the earlier.

### The other queue lines

The 22 concept lines and Q-L1 are sound under the rules of review 1: each names its span, its test and the matters it is subject to.

### Under the later rules

- Review-2 rule 5 (d07): lines that rest on widening the Description, or on an open bound, are held. The Description names Pharaoh. Of the 22 concept lines, those on Exod 13:15 and 1 Sam 6:6 and Rom 9:18 meet it in their own words; the other 19 (Job 9:4; Ps 95:8; Deut 2:30; Josh 11:20; Prov 28:14; Isa 63:17; Dan 5:20; Ezek 2:4; 3:7; 2 Chr 36:13; Zech 7:12; Heb 3:8, 13; 4:7; Rom 2:5; Matt 19:8; Mark 10:5; 16:14; Acts 19:9) rest on H2 and would be held until it is decided. The lines already say so.
- Review-2 rule 3: with the reading D4 open, the line on Exod.13.14a would be held.

**Count for U0058: corrections 1; readings added 1; register entries 1.**

---

## U0828. The Son of Man

Analyst A09 (s-U0828), written 08:13-08:28. The assignment had the middle list of points, without the exceptions of the second review. Judged by the rules of review 1.

### What I read

- The entry (concept list 330) and the entries of the units it contains (U0542, U0846, U0217, U0788); the record in full (72 passages counted, 4 left open, 25 read and not counted), the notes, `handed-on.jsonl` (H01-H10), and the 50 queue lines of phase "concept study U0828" (46 concept links, 1 link, 3 readings).
- In the original, every counted passage in the four Gospels, Dan 7:9-14, 18, 27 (Aramaic), and of those set aside Acts 7:56, Heb 2:6, Rev 1:7, 13; 14:14, Matt 16:21, Mark 3:28, Ps 8:5, Ezek 2:1 and Dan 8:17.
- The Greek of Dan 7:13-14 in Rahlfs (Old Greek) and the Theodotion text as the record quotes it from Swete; the SBLGNT apparatus at each place where the record cites it.
- The later records of the same analyst that bear on this one: U0846, U0788 and U0560.

Every quotation of the Hebrew, Aramaic and SBLGNT stands in the edition as quoted; the words not found by script are the Old Greek, Theodotion and RP readings, which I checked by hand. Every queued span stands in plain.md and every passage id covers its verse. The links the record names from the sayings to Dan 7:13 (Matt.26.62a>L0, Mark.13.24a>L2, Mark.14.55b>L1, Luke.21.25a>L0, John.5.25a>L1) stand in the matrix, each from the later text to the earlier.

### Plainly wrong (corrected)

1. **Dan 7:13-14 counted, and linked, because the Gospels take it up.** The record's T2 counts "an Old Testament text whose wording the sayings of the Son of Man take up", and a concept line is queued on Dan.7.13a on the basis "the earlier text that the Gospels take up". The rule in force: "a passage whose bearing on the concept is stated only by a later text is not linked on that ground alone. The later text is counted, and the earlier passage is recorded as what the later text discloses"; where its own bearing is open the readings are recorded and handed on (d07 R3). The record itself holds the passage's own bearing open (individual or the holy ones, H04; H-Dan-08), and the entry's Description is "Jesus' own designation of himself". The record is also uneven with its own test: Rev 1:13 and 14:14, in Daniel's wording, are left open and not counted. **Changed:** dated notes at T2, at the counts and at the Daniel heading of section 2a, keeping the earlier wording and the record of what the first hearers could understand; the counts become 71 passages, 78 verses and 45 concept links. **Queued:** one line in `daniel/queue.jsonl` withdrawing the U0828 line on Dan.7.13a; the links from the sayings to Dan 7:13 are untouched. H09 (the Books field) loses its Daniel option, since no Daniel passage is counted now; its Luke option stands.

### Left open by the text (readings added)

None. The readings the record gives (D01-D06) cover what the text leaves open.

### Other findings (dispute register)

1. **rv3-d02-002.** Second concept links to U0828 on sayings that show only what a contained entry names (U0846, U0788, U0217): about eighteen lines, among them Luke 9:44; 22:22, 48; Matt 17:22; 26:2, 24, 45; John 3:14; 8:28. The later U0846 record's appeal to d05 rule 5 for these double links reads that rule the wrong way round; this is recorded in the entry.

### The matters the study handed on

H01-H10 are sound. H04 (Dan 7:13, individual or collective) is the ground on which the correction above rests and is rightly left open. H09 (Books) stands for Luke. H02 and H03 (Acts 7:56; Rev 1:13; 14:14) are rightly left open by the entry's exclusion.

### The other queue lines

- The 45 remaining concept lines are sound in their spans and passage ids; their standing under d01 rule 5 is rv3-d02-002.
- The link line (Luke.17.22a → Luke.9.18b, the same clause «πολλὰ παθεῖν καὶ ἀποδοκιμασθῆναι» in Luke's own two announcements) joins the same words at both ends and runs from the later verse to the earlier. It is sound under the rules of review 1.
- The three reading lines are sound.
- John 12:34 is counted as the crowd's report of his own saying (12:32); that agrees with the entry, which excludes the crowd's question but not the saying it reports.

### Under the later rules

- Review-2 rule 1 with d05 rule 5: the lines of rv3-d02-002 whose words are the contained entry's own Name wording would be held.
- d02 and d05 (review 2) on an author's recurring clause: the link Luke.17.22a → Luke.9.18b would be doubtful, being Luke's own formula repeated rather than a taking up; it would be recorded as an observation.

**Count for U0828: corrections 1; readings added 0; register entries 1.**

---

## U0517. Servants of God, and slaves of kings in the land

Analyst A07 (s-U0517), written 09:13-09:22, with the full list of points. Judged by the rules of review 2.

### What I read

- The entry (concept list 198), the record in full (21 passages: 13 counted, 8 undetermined and held), the notes, `handed-on.jsonl` (H01-H08) and the 7 queue lines of phase "concept study U0517" (4 concept lines, 1 reading, 2 corrections).
- In the original: Deut 28:45-48; Judg 3:7-8, 12-14; Jer 5:18-19; 17:1-4; 2 Chr 12:5-8; 36:20; Ezra 4:13, 20; 5:11-12; 9:6-15; 10:10-11; Neh 1:10; 2:19-20; 5:1-18; 9:32-37; Lev 25:39-47.
- The merged records Ezra.concept.19 (Ezra 9.8a, 9.10b) and Neh.concept.21 (1.10a, 2.19a, 5.1a, 9.32a, 9.36a), which agree with the record's "held" column.
- The LXX of Neh 5:18 (2 Esdr 15:18) for the reading line.

Every quotation stands in the edition as quoted. Every queued span stands in plain.md and every passage id covers its verse. The two correction lines are right: Ezra.L.c14 is the correction of Ezra.3.1b>L5 and the Joshua relation is Ezra.10.10a>L0 and L2; the 9:36 span of Neh.L.new.10 does stand in Neh.9.36a, outside its from-passage Neh.9.32a. The link Neh.L.new.10 joins «לֹא עֲבָדוּךָ», «הִנֵּה אֲנַחְנוּ הַיּוֹם עֲבָדִים» to Deut 28:47-48 «לֹא־עָבַדְתָּ», «וְעָבַדְתָּ אֶת־אֹיְבֶיךָ», from the later text to the earlier.

### Plainly wrong (corrected)

None.

### Left open by the text (readings added)

None. D01-D04 cover what the text leaves open.

### Other findings (dispute register)

1. **rv3-d02-003.** Concept lines on Ezra.9.6a (Ezra 9:6-7) and Neh.5.6a (Neh 5:6-8), whose blocks hold no form of עבד, against the study's test that requires one and its treatment of Ezra 9:13-14 (counted with the speech, no line). The lines may stand on the Includes (Ezra 9:7) and on «הַנִּמְכָּרִים» as the word of the sold brother (Neh 5:8; Lev 25:39), so this is not corrected.

### The matters the study handed on

H01-H08 are sound. H05 (Neh 9:16-17 for U0056) was tested in the review of U0056 below and holds: it is corrected there. H03 (six passages before the exile held) and H07 (Books) are rightly handed on; the Deuteronomy line names H07 and the Includes name Deut 28:47-48, so it stands under review-2 rule 5.

### The other queue lines

The reading line on Neh.5.17a (D03, «הָעֲבֹדָה», with Rahlfs «ἡ δουλεία») and the lines on Ezra.5.11a and Deut.28.45a are sound.

**Count for U0517: corrections 0; readings added 0; register entries 1.**

---

## U0107. Clean and unclean, holy and common, and distinguishing between them

Analyst A11 (s-U0107), written 07:53-08:04, with the old points. Corrected at 08:59 by the same analyst, writing as s-U0110 (15 hold lines on U0108's passages). Judged by the rules of review 1; the analyst's correction is judged by the rules it cites.

### What I read

- The entry (concept list 50) and the entries of the units it contains (U0489, U0108, U0444, U0445, U0114), with U0064 above it; the record in full (198 passages in 40 books), the notes, `handed-on.jsonl` (H01-H11), the dated correction, and the 218 queue lines (203 concept links and the 15 hold lines).
- In the original: every Ezekiel passage counted (P111-P133), Hag 2:10-19, Zech 13:1-2; 14:20-21, Lev 10:10-11; 11:43-47; 15:31; 20:3, 25; Num 5:1-4; 19; Deut 26:12-14; Jer 7:30; 32:34; Ps 79:1; 2 Chr 29:15-19; 36:14; Eccl 9:2; Mark 7:19; Acts 10:15; Titus 1:15; and the passages named in H06 and H10.
- The merged records Lev.P3.concept.4 and Ezek.concept.12, and the merged record of U0489 (Hag.concept.13).
- The facts: A11 signed Ecclesiastes, Haggai and Titus at 08:03; no earlier identifier of A11 had signed them, so the signatures are proper.

Every Hebrew and Greek quotation stands in the edition as quoted, and every Ketiv and Qere is marked. The words not found by script are the Targum, LXX and apocrypha quotations, which I checked by hand where the count rests on them (Ezek 42:20, D08). Every queued span stands in plain.md; the "out of range" results of the passage-id script on 2Chr.29.15a, Num.6.9a and Matt.23.27a come from references to whole passages that run over two blocks, and each span stands in the id it names.

### Plainly wrong (corrected)

1. **Ezek 5:11 (P112) linked to U0107 as well as lying wholly in the contained U0444.** The record writes "In the entry's Contains under U0444" and queues a U0107 line. The passage's words, «יַעַן אֶת־מִקְדָּשִׁי טִמֵּאת בְּכָל־שִׁקּוּצַיִךְ וּבְכָל־תּוֹעֲבֹתָיִךְ», are U0444's Original terms and Includes, and show nothing U0107 names beyond them. The rule in force: a passage that shows only the narrower concept reaches the broader through the containment and gets no second link (d01 rule 5). The analyst's own later correction applied the same rule to another recorded containment (U0108). **Changed:** a dated note at P112 and a dated correction at the end of the record, keeping the earlier wording. **Queued:** a hold line on Ezek.5.11a in `ezekiel/queue.jsonl`. The other passages counted for the sanctuary defiled are not corrected (rv3-d02-004).

### Left open by the text (readings added)

None. D01-D16 cover what the text leaves open.

### Other findings (dispute register)

1. **rv3-d02-004.** The other U0107 lines on the sanctuary defiled (Ezek 23:38-39; Lev 20:3; Jer 7:30; 32:34; 2 Chr 36:14; Ps 79:1) under the containment of U0444: whether their words show what U0107 adds («חִלֵּל», "which he had hallowed", the nations' act), and whether U0444 reaches outside Ezekiel.
2. **rv3-d02-005.** The line on Hag.2.10b, kept by the analyst's correction on the ground "the holy and the unclean set side by side", has the span of 2:13 only, which shows U0108's «טְמֵא־נֶפֶשׁ» and U0489's passing; the ground is in 2:11-12.
3. **rv3-d02-006.** The nineteen concept lines on the passages counted "by comparison", queued while H06 is open and the entry excludes "sin as such".

### The matters the study handed on

H01-H11 are sound. H02 (U0489 and Hag 2:11-14) is rightly open, and rv3-d02-005 concerns only the line. H05 (scope outside Leviticus and Ezekiel; U0444 against the exclusion of the land) and H06 (the nineteen passages counted by comparison with sin) are the largest: the nineteen are counted where the wording uses the law's state or means of cleansing of sin or of the city (for example Ps 51:9 «תְּחַטְּאֵנִי בְאֵזוֹב וְאֶטְהָר»; Ezek 36:25 «וּטְהַרְתֶּם מִכֹּל טֻמְאוֹתֵיכֶם וּמִכָּל־גִּלּוּלֵיכֶם»). Most name the state in their own words rather than set it as the standard of a simile, so counting them is not plainly contrary to d04 R1, and the handing on is sound. The lines queued on them while H06 is open are a separate matter (rv3-d02-006). H10 (thin wording, for example Eccl 9:2 «וְלַטָּהוֹר וְלַטָּמֵא») is rightly handed on. The analyst's correction of 08:59 is sound in the fifteen lines it holds; of the lines it keeps, Ezek.43.6a (the wall, 43:8) and Num.5.1b (three sources sent out) show what U0107 adds, and Hag.2.10b is rv3-d02-005.

### The other queue lines

The remaining concept lines are sound in span and passage id; their standing under H05, H06 and H10 is with those matters.

### Under the later rules

- Review-2 rule 5 (d07) with d08 6(c) and d11 S5: lines that rest on widening the Description or on an open bound are held. The lines outside Leviticus and Ezekiel that rest on H05, the nineteen lines of H06 and the lines of H10 would be held.
- d05 rule 5 (review 2): wording that the narrower entry gives as its own is the narrower's. U0489's Name is "how they pass"; the line on Hag.2.10b would be held. The lines of rv3-d02-004 whose words are U0444's Original terms (Ezek 23:38; Jer 7:30; 32:34) would be held.

**Count for U0107: corrections 1; readings added 0; register entries 3.**

---

## U0409. The new heart and new spirit

Analyst A16 (s-U0409), written 08:57-09:03, with the full list of points. Judged by the rules of review 2.

### What I read

- The entry (concept list 65.3, with the note at 4.6.2 and open disagreement 1), the entries of U0155 (above it, agreed), U0408, U0363 and U0467; the record in full (5 passages counted), the notes, `handed-on.jsonl` (H1-H6) and the 5 queue lines of phase "concept study U0409".
- In the original: Jer 24:1-7; 31:33; 32:36-41; Ezek 11:17-21; 18:30-32; 36:24-32; 37:14; Deut 5:29; 10:16; 29:3; 30:1-6; Jer 4:4; 1 Sam 10:9; Ps 51:12; 2 Chr 30:12; Zech 7:12; Ezek 2:4; 3:7; 2 Cor 3:3, 6; John 3:5; Eph 4:23-24; Col 3:10; Titus 3:5; Rom 2:29; 7:6.
- The Greek of Ezek 11:19; 18:31; 36:26 and Jer 39:39 (MT 32:39) in Rahlfs; the Targum of Ezek 11:19; 36:26-27 in the Sefaria files the analyst entered in the library; the links the record names (Ezek.18.30a>L0, Ezek.36.24a>L0-L2, Jer.P3.L.210, Jer.P3.L.212, 2Cor.3.1a>L1-L2, John.3.5a>L0, 2Chr.30.10a>P3.03) and the removal of Ps.51.12a>L0 in `psalms/pass3/links.jsonl`.
- The later notes of the same analyst (U0410), which take this record as given and change nothing in it.

Every quotation stands in the edition as quoted. The Targum words not found by script differ only in the order of the combining marks; read by eye, each stands in the file (Ezek 11:19 «לֵב דְחִיל וְרוּחַ דְחִילָא ... בְּמֵעֵיהוֹן»; 36:26; 36:27 «וְיַת רוּחַ קוּדְשִׁי אֶתֵּן בְּמֵיעֵיכוֹן»). Rahlfs reads «καρδίαν ἑτέραν» at Ezek 11:19 and «ὁδὸν ἑτέραν καὶ καρδίαν ἑτέραν» at Jer 39:39, and adds «εἰς ἐμέ» at Ezek 18:31, as the record says. Every queued span stands in plain.md and every passage id covers its verse. The links each join the words the record names at both ends. Jer.P3.L.212 joins «לְיִרְאָה אוֹתִי» (Jer 32:39) to «לְיִרְאָה אֹתִי» (Deut 5:29), the same word in full and defective spelling, and each end is quoted as it stands. Each link runs from the later book to the earlier (Deuteronomy before Jeremiah in the reference of facts). Where Jeremiah and Ezekiel overlap, the record gives no direction and leaves it with U0408.H10.

### Plainly wrong (corrected)

None.

### Left open by the text (readings added)

None. H5 (one heart or another heart) and the section 8 readings cover what the text leaves open, and the record keeps the Targum and the Greek apart from the Hebrew.

### Other findings (dispute register)

None. I tested in particular:
- **The Jeremiah lines against the Books.** Jer 24:7 and 32:39 meet the Description in their own words, a heart given by YHWH to his people whom he brings back (24:6; 32:37), and the entry's Includes name them. Under review-2 rule 5 the lines stand, and H1 hands on the widening of the Books.
- **The containment.** U0409 is contained in U0155, whose Includes also name Jer 24:7 and 32:39-40 and whose record Jer.P3.concept.06 holds them. The link queued here is to the narrower unit, so no second link to the broader is made.
- **The boundary.** Of the passages set aside, Deut 30:6 (YHWH's own act after the return, but of circumcising the heart), 2 Chr 30:12 («לָתֵת לָהֶם לֵב אֶחָד», the words of the promise in Hezekiah's day), and Ps 51:12 (one man's prayer) are the nearest. Each is handed on with the bound (H3), not set aside without a reason.
- **Later Scripture.** 2 Cor 3:3 has the words of the heart of flesh and stone but does not say a heart is given or made new; it is not counted, and H6 hands it on. That keeps what Ezekiel's hearers could understand apart from what Paul discloses.

### The matters the study handed on

H1-H6 are sound. H4 records that the entry and its merged record disagree at Ezek 36:26-27 (the entry excludes YHWH's spirit; the merged record calls the gift "not separable" from it). The record keeps the two apart and does not harmonize them, and that is right.

### The other queue lines

The five concept lines are sound.

**Count for U0409: corrections 0; readings added 0; register entries 0.**
