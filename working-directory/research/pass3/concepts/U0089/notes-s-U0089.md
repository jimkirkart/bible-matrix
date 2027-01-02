# Notes of s-U0089: concept study U0089, God's discipline: "whom YHWH loves he reproves"

Analyst: s-U0089. Clone: /home/user/analysts/study-12, branch pass3. Date: 2027-01-02. Assignment: /home/user/tools/studies/U0089.md. I read it in full, including "Points from the first review of the concept studies". That section says Swete's Greek Old Testament is at working-directory/sources/texts/swete-pass2/, and that a fact signed under an earlier study name of mine is not signed again.

## Why this concept was taken up

I took up U0089 after U0116 (the blessing and curse set before Israel, and the curse carried out), which I finished as s-U0116 today. That study handed on, as its item 2, the question the entry of U0089 leaves open from g01-090: does the sevenfold discipline of Lev 26 (וְיָסַפְתִּי לְיַסְּרָה, לֹא תִוָּסְרוּ, וְיִסַּרְתִּי) belong here, or only to the curses of the covenant (g01-117)? My reading of Lev 26 and of the later passages that take it up (Jer, Ezek, Dan 9, Neh 9) still bears directly on that question. So in my U0116 report I named U0089 (rank 1, waiting) as the concept most closely related, and the coordinator assigned it to me with the order of studies updated: "assigned 2027-01-02, study-12, taken up by s-U0116". It is studied as a study of its own, from its own entry and the passages that the entry and its book records cite.

## Prayer at the start

I prayed that God's name be hallowed in this work. I asked for wisdom to read his discipline of those he loves as the text gives it, without adding to it or taking from it, for the Spirit's guidance, and for forgiveness of my errors, in the name of Jesus, with thanks.

## Stage 1: what was read first

- The brief (BRIEF-concept-study.md), read in full again today. The Pass 3 instructions, read in full again (phase 4, the order and the review of the concept studies, Reference of facts); they have not changed since my first study (last changed in 3e7ee0ec, before efa818c6). The specification of meaning and the order of writing, read in full in my first study today and unchanged since. The source hierarchy, as given in the assignment.
- The entry: concept-list.md 101.1.1 (line 6751), with its place beneath U0261 and its Belongs to U0627. It contains U0262 and overlaps U0156 and U0106. Near it are Lev 26 (U0116) and Ps 94:12; it notes Hos 11:3 (U0156). Its Excludes: the punishment of the wicked (U0087), the test of Job 1-2, anger that destroys the son (Prov 19:18), the scoffer (Prov 9:7-8), and Heb 5:8. It states two open disagreements: the discipline of human fathers (g03 23.1.1 against g08.E45), and Lev 26 (g01-090 / g01-117).
- The merged records: Job.P3.concept.15, Prov.P3.concept.7 and Heb.P3.C.024, read in full. Prov.P3.concept.21 (U0262, contained) was read for the relation.
- The finished studies that name U0089: U0106 (Job 23:10 is Job's word only), U0156 (overlap; H5 on the place of Heb 12:5-11; D7 on Prov 3:12b), U0157 (2 Sam 7:14, an observation), U0217 (H4: 1 Cor 11:32, where judging and discipline meet), U0627 (contains U0089 at Heb 12:5-8), U0628, U0801, and my own U0116 (its handed-on item 2).

Open questions of the entry, for this study:
1. Does the discipline of human fathers belong to the concept, or only serve as the comparison (Prov 13:24; 22:15; 23:13-14 against Heb 12:9-10)?
2. Does the discipline of Lev 26 belong here (g01-090 / g01-117)?
3. Job: the speakers and the frame. How is the concept held in a book whose frame gives another cause?
4. The relation to U0156 at Deut 8:5, Prov 3:12 and Heb 12:5-11 (U0156.H5).
5. Job 23:10 with U0106.
6. Ps 94:12 is "near it", and Hos 11:3 is noted by the writer.
7. The Excludes of U0217 at 1 Cor 11:32 (U0217.H4).
8. Prov 3:12b: MT «וּכְאָב» against LXX «μαστιγοῖ» (U0156 D7, where it was recorded for U0089).

## Stage 2: locating the passages

Scripts (in /home/user/scratch/study-12/) located words already known to express the concept; reading decided every passage.
- lem.py lists every verse of the OSHB (working-directory/sources/texts/openscriptures-hebrew-bible/) with the lemmas 3256 יסר and 4148 מוּסָר (88 verses), and 3198 יכח and 8433 תּוֹכַחַת/תּוֹכֵחָה (83 verses). Every verse was printed from plain.md (pref.py) and read in its setting.
- MorphGNT (working-directory/sources/texts/morphgnt-and-swete/) gave the lemmas παιδεύω, παιδεία, παιδευτής, ἐλέγχω, ἔλεγχος, ἐλεγμός and μαστιγόω. Every verse was read.
- Passages without those words, where affliction is described as sent for good, were found by reading the settings of the above, the links of the matrix and the passages named by the studies U0106, U0156, U0157, U0217 and U0627: Deut 8:2-3, 16; Ps 119:67, 71, 75; Isa 27:7-9; 38:15-17; Lam 3:27-33; Mic 7:8-9; 1 Kgs 11:39; Job 34:31-32.
- Links: mxio.py prints, for each section of a candidate passage, its outgoing links and the "← from" lines of the matrix. lstat.py prints each link's Pass 3 action in every links.jsonl, with any queue line that names it. Queues were searched for the sections and for U0089. Findings:
  - Prov.3.11a>L0 → Job 5:17 is completed (Prov.P3.link.c4).
  - Job.5.17a>L0 → Hos 6:1 was removed (Job.P3.link.r27), and a link Hos 6:1 → Job 5:18 is queued by the Job analyst.
  - Job.5.17a>L1 ~ Deut 32:39 is held as a parallel without direction.
  - Rev.3.19a>L1 → Heb 12:6 was removed; Rev.3.19a>L0 → Prov 3:12 is completed.
  - Heb.12.4b>L2 → Deut 8:5 holds; U0156 queued the correction of its target verse.
  - 2 Cor 6:9 → Ps 118:17-18 was added in Pass 3 (2Cor.6.3a>P3-L0); the matrix does not print it.
  - Jer 31:18 → Deut 8:5 is queued by U0156.
  - No link joins Ps 94:12 to Job 5:17, or Jer 10:24 to Ps 6:2 / 38:2; both are proposed (record section 12).

Read in full in the original, with the Greek where cited:
- Job 4:3; 5:17-27; 12:18; 13:10; 20:3; 22:4; 23:8-14; 33:14-30; 34:31-32; 36:5-16; 40:2; 42:7-8.
- Ps 2:10; 6:2-3; 16:7; 32:3-9; 38:2-3; 39:8-12; 50:17; 66:10-12; 73:13-17; 89:31-35, 39-40, 50; 94:8-15; 118:17-18; 119:65-75; 141:5.
- Lev 19:17; 26:18-28.
- Deut 4:36-37; 8:2-5, 16; 11:2-7; 21:18; 22:18; 32:39.
- 2 Sam 7:14-15; 1 Chr 17:13; 1 Kgs 11:38-39; 12:11, 14; 2 Chr 33:10-13.
- Prov 1:2-8, 23-30; 3:11-12; 4:1, 13; 5:12, 23; 6:20-23; 7:22; 8:10, 33; 9:7-8; 10:17; 12:1; 13:1, 18, 24; 15:5, 10, 12, 31-33; 16:22; 19:18, 20, 25, 27; 22:15; 23:12-14, 23; 24:25, 32; 25:12; 27:5; 28:23; 29:1, 15, 17, 19; 30:6; 31:1.
- Hos 5:2, 14-6:1; 7:12-15; 10:10; 11:1-4.
- Mic 7:8-9.
- Isa 8:11; 26:16; 27:7-9; 28:26-28; 38:15-17; 48:10; 53:5.
- Hab 1:12-13.
- Zeph 3:2, 7.
- Jer 2:19, 30; 5:3; 6:8; 7:28; 10:23-25; 17:23; 30:11-17; 31:18-20; 32:33; 35:13; 46:27-28.
- Ezek 5:15; 23:48.
- Lam 3:27-40.
- NT: Heb 5:8; 12:4-14; 1 Cor 11:29-32; 2 Cor 6:9; Eph 6:4; 1 Tim 1:20; 2 Tim 2:25; 3:16; Titus 2:11-12; Jas 1:2-4, 12; 1 Pet 1:6-7; Rev 3:19.

Ketiv and Qere, from the OSHB notes (script qere.py), marked in every quotation:
- Job 5:18 וידו / וְיָדָיו
- Job 33:19 וריב / וְרוֹב
- Job 33:21 ושפי / וְשֻׁפּוּ
- Job 33:28 נפשי / נַפְשׁוֹ and וחיתי / וְחַיָּתוֹ
- Deut 8:2 מצותו / מִצְוֺתָיו
- Lam 3:32 חסדו / חֲסָדָיו
- Lam 3:39 חטאו / חֲטָאָיו
- Ps 73:16 היא (not quoted)

Greek Old Testament:
- CCAT Rahlfs (lxx.py).
- Swete, from working-directory/sources/texts/swete-pass2/ (swete.py). Swete prints Prov 3:12 «ὃν γὰρ ἀγαπῷ Κύριος ἐλέγχει», where Rahlfs has «ἀγαπᾷ ... παιδεύει».
- SBLGNT apparatus (library) read for Heb 12:7, 8, 9, 11; Rev 3:19; 1 Cor 11:32; Titus 2:11.

Writings of the same cultures, read in the CCAT Greek:
- Wis 3:5; 11:9-10; 12:22
- 2 Macc 6:12-16
- Pss. Sol. 10:1-3; 13:9-10
- Jdt 8:27
- Sir 18:13-14

Philo:
- De congressu eruditionis gratia was not in the library. I downloaded it in full from First1KGreek (tlg0018.tlg016, ed. Wendland) and read §§171-180.
- While locating it, I first downloaded tlg013 (De confusione linguarum) and tlg014 (De migratione Abrahami) in error. Both are kept in the library and entered in the index as unread beyond their titles.
- The three index lines were read again ten seconds after writing.

BDB: the library holds only the Blue Letter Bible guide to BDB, not the lexicon entries. The guide has no entry for כאב, so a claim about the verb of Prov 3:12b is marked "citation needed".

## Stage 3: the tests of admission

The tests are stated in record section 2:
- A: named.
- B: described in other words.
- The speaker is named for words that a speaker utters.

Passages that meet a test only in part are listed there under "Counted with a qualification". Where the entry leaves a matter open, the passages bearing on it are listed apart, with every reading, and are neither counted nor excluded:
- the human fathers' discipline;
- the discipline of Lev 26 and the covenant strokes on the people.
Job 23:10 is in the entry's Includes but does not meet the tests: it names testing, not discipline. It is not counted, and it is handed on as a finding on the list.

Facts: the order of writing is used for every book.
- Job (6 signatures), Habakkuk (7) and Titus (5) are not signed, because the basis of each is tradition only.
- Leviticus, Lamentations, Hebrews and 1 Corinthians are signed already under s-U0021, and Proverbs under s-U0177; they are not signed again.
- Every other book used has 10 signatures.

## Stage 4: writing the record

- The record was written in the order of writing, with the tests A and B stated in section 2, and 33 passages counted. Nine of them are counted with a qualification: passages 3, 5, 6, 7, 14, 17, 21, 23 and 32.
- Two groups of passages bear on the entry's open disagreements: the human fathers' discipline, and Lev 26 with the covenant strokes. They are listed apart in section 2, neither counted nor excluded, with every reading and its support in section 9 (F1, F2).
- Job 23:10, though in the entry's Includes, is listed as examined and not admitted, because its wording names testing, not discipline.
- Checking the quotes:
  - Every Hebrew and New Testament quotation was checked with the quote checker against each book's plain.md, with the Ketiv notes resolved and the SBLGNT markers stripped.
  - The Greek Old Testament quotations were checked with a new script, qlxx.py (scratch folder), against the whole CCAT text with punctuation stripped. So were those of the writings of the same cultures.
  - Swete's Prov 3:12 was checked in swete-pass2, and Philo's words in the First1KGreek file of De congressu.
- Corrections made while checking:
  - the section of Hab 1:12 is Hab.1.12b, not Hab.1.12a;
  - Heb 12:11 reads «εἰρηνικὸν»;
  - Philo's «ἐκάκωσε» is now given with the LXX's «ἐκάκωσέν σε»;
  - one table cell was rewritten so that each Hebrew quotation stands whole.
- Before I cited them, these were looked up in their files: the speaker field of Prov.3.11a ("the father (teacher)"), the Note of Heb.12.4b>L0 ("adding μου ... reading παιδεύει"), U0106's P015, U0156's D7, and Jer.P3.L.216.

## Stage 5: matters handed on

handed-on.jsonl has four items:
1. the human fathers' discipline;
2. Lev 26 and the covenant strokes, with U0116's item 2;
3. Job 23:10 in the Includes;
4. the entry's Books and Includes, including Ps 94:12.
The place of Heb 12:5-11 (U0156.H5) and 1 Cor 11:32 (U0217.H4) are already handed on by those studies. They are cited, not handed on again. How Job holds the speakers' words (F3) is recorded and not handed on, because the entry already states the speakers and the Excludes.

## Stage 6: the queue

queue_u0089.py (scratch folder) was run with --check first. It caught one span, Jer 30:11, which I had quoted wrongly («אַךְ אֹתְךָ», not «וְאֹתְךָ»). It also caught two Hebrew letters typed by mistake into a Greek word of the Job 23:10 note. Both were corrected before the lines were appended.
- Appended: 39 lines in 15 queues, pulled first. They are 36 concept links for the sections of counted passages that no merged record holds, 2 proposed links (Ps 94:12 → Job 5:17; Jer 10:24 → Ps 6:2), and a note on Job.23.8a.
- Each proposed link was looked up in the matrix, links.jsonl and queue of both books.
- Every queue file was parsed again as JSON after the push.
- The closely related concept still waiting is U0158, the wilderness: testing, humbling and provision. It is rank 1 in the second group, and overlaps this concept at Deut 8:2-5, 16.

## Prayer at the close

At the close I prayed in thanks for the work and asked that what was recorded be true to the text. I asked that the matters left open be weighed rightly by those who take them up.
