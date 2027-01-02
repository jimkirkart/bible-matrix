# Notes of s-U0107: concept study U0107, Clean and unclean, holy and common, and distinguishing between them

Analyst: s-U0107 (Claude Opus 5.5). Date: 2027-01-02. Clone: /home/user/analysts/study-11, branch pass3. Scratch (outside the repository): /home/user/scratch/study-11/ and its folder u107/.

## Why U0107 was taken up after U0070

This analyst finished U0070 (Approach to the holy) as s-U0070. Its final message named U0107 as the waiting concept on which that reading bore most directly: the description of U0107 rests on Lev 15:31 («וְלֹא יָמֻתוּ בְּטֻמְאָתָם בְּטַמְּאָם אֶת־מִשְׁכָּנִי»), which stands in U0070's Includes and was counted there, and the U0070 study had read the passages of the approach in uncleanness (Lev 12:4; 15:31; 22:3; Num 5:2-3; 9:6-13; 19:13, 20; 2 Chr 23:19; 30:17-20) and handed on their relation to U0107 (U0070 H09). The coordinator then assigned U0107. Each passage is read again here for this concept, with its own tests; the U0070 and U0064 records are used for what they found, not as decisions. Facts signed as s-U0280 (Job, 2 Peter) and as s-U0064 (Joel, Habakkuk, Malachi, 1 John, 1 Timothy) are not signed again; s-U0070 signed none.

## Prayer at the start

I prayed at the start of the study that God's name be hallowed in it, for wisdom asked in faith to read what Scripture says of the clean and the unclean, the holy and the common, as its authors meant it, that the Holy Spirit guide the work and keep it from error and from any change to his word, in the name of Jesus and with thanksgiving.

## What was read first

1. The assignment (/home/user/tools/studies/U0107.md) in full, with "Points from the first review of the concept studies". The brief was read again in full; the Pass 3 instructions, the specification of meaning and the reference of facts, read in full for U0280 earlier the same day, have not changed since (their last commit, 3e7ee0ec, precedes those studies).
2. The entry U0107 at 50 of the concept list (named also at 28.7 under U0064), with its Includes and excludes, Belongs to (U0064, disputed), Contains (U0489 agreed; U0108, U0444, U0445, U0114 recorded), its books (Leviticus, Ezekiel) and its four open disagreements; and the entries beneath it (50.1-50.5).
3. The two merged records: Lev.P3.concept.4 (27 passages) and Ezek.concept.12 (Ezek 22:26; 42:20; 44:23), with Ezek.concept.11 and Ezek.concept.39 beside it.
4. The records of U0070 and U0064 (this analyst's), the finished records that bear (U0111, U0053), the links of every matrix passage read (the matrix, each book's pass3/links.jsonl and both queues), and the council's registers of review 1 with the d07 review 2 of U0070 (commit c5e68b53), whose two lessons are applied here (below).

## Method

- Every passage was read in its context in the edition (each book's `pass3/prep/plain.md`, WLC (OSHB) and SBLGNT). A locating script (scratch u107/loc.py) listed, from the macula-hebrew table in the library, the verses where a lemma of טמא, טהר, חל, נדה, בדל, גאל or שקץ stands (440 verses, loc-heb.txt); the verses were printed by book (heb-lev.txt, heb-ne.txt, heb-other.txt), and a list of Greek verses located by word stems was printed from SBLGNT (nt-loc.txt, 196 verses; it holds some verses with none of the concept's words, set aside on reading). The scripts located words and printed text only. Which verses show the concept, and on which test, was decided by reading each one in its context; passages without those words (Gen 35:2; Isa 6:5-7; Zech 3:3-5; John 13:10-11; 1 Tim 4:3-5 and others) were found by reading the books, the merged records and the links of the passages read.
- The links of every counted passage were dumped from the matrix, the book's pass3/links.jsonl and both queues (scratch u107/links-dump.txt), and read before any link was judged. After stage 1 every pass3/links.jsonl was read again for records in the other formats (from/passage fields, `link` fields of removals), and the record was corrected (stage 1b, below).
- Hebrew and Greek spans were checked against the editions by script (fixquotes.py, grk.py), which normalizes code points only. The spans not found in the editions are, by reading, the Qere forms marked beside their Ketiv, the Targum and Mishnah quotations (checked against the library files by printing them), and the LXX, Apocrypha, Psalms of Solomon, apparatus and 1 Clement quotations (checked by printing them from the library and the Apocrypha branch, read with git show only).
- The record was written in parts and assembled by script (scratch u107/assemble.py), which numbers the entries and fills the cross-references; P-numbers in the text are filled from references, not written by hand.
- The queue lines were built by script from the record's spans, the record's stated basis, and a table of spans copied from the edition for each matrix passage of a multi-passage entry whose own verse differs from the record's span (scratch u107/genq107.py); they were dumped, their spans checked, then appended.

## The tests applied

The tests are stated in the record, section 1: T1 the state named (clean or unclean, of persons, beasts, food, things or land); T2 the means or time of cleansing; T3 the bar of the unclean from the holy, or the holy defiled; T4 the holy and the common, or the distinguishing. Every one of the 198 passages counted meets at least one test in its own wording. Tally of tests met (a passage may meet more than one): T1 115, T2 82, T3 63, T4 58. Basis: named 173, named in other words 4, described 2, by comparison 19. The nineteen counted by comparison are handed on together (H06); the six counted on thin wording (Eccl 9:2; Amos 7:17; Matt 10:8; 11:5; Luke 7:22; 1 Tim 4:3-5) are recorded and handed on (H10). No counted passage fails the tests as stated. Ten matrix passages inside or beside counted ranges carry no queue line because the wording is not in them: Gen.7.1a, Gen.7.5a, Num.9.14a, Deut.14.21b, Zech.13.2b, Rom.14.17a, Matt.15.12a, Mark.7.9a, Titus.1.12a, and 1Cor.8.7a (section 2a).

## Decisions

- The two pairs are read as one unit with two axes, as the entry names them (Lev 10:10); passages are counted for the pair their wording names.
- The land defiled by forbidden acts, the sexual defilement of persons, the bare moral use and the unclean spirits are not counted, as the entry excludes them, and are handed on where the wording presses (H05, H06, H08, H09). The sanctuary defiled is counted on T3, in line with the Contains U0444.
- The passages of the approach in uncleanness are read as belonging to both U0107 and U0070; this is the answer to U0070 H09, handed on with the scope (H05).
- On U0064, U0489, Ezek 42:20 with Zech 14, and U0114 the study records both readings and its own leaning, and closes none (H01 to H04).
- No new link is proposed; the relations without shared words are observations (O03, O04, O07, O10, O11).
- Review lessons applied (d07 review 2 of U0070): (a) the psalms are placed by heading or content, as rule 3 of review 1 and R2 require: Ps 51 by its heading (Nathan's coming after Bathsheba, in David's reign) after 2 Samuel, and Ps 79 by its content (the temple defiled and Jerusalem in heaps) after 586 BC with Lamentations; (b) the Leviticus links removed in Pass 3 (Lev.P3.link.r7, r8, r11, r12, r13 to r15, r31, r32, r75, recorded with a `link` field) are reported as removed, not as standing or pending, and the relations are given where they are held at the later ends (Ezek.46.19a>L1; Hag.L.c7; Isa.66.15a>L3; Ezek.L.new.1). Links added in Pass 3 in other formats (Ezek.L.new.27 and others; record section 12) were read and entered; Ezek 22:26 → Zeph 3:4 is now reported as held (Ezek.L.new.27), not queued.

## Facts

Three books with fewer than ten signatures were signed, after reading each testimony against the text (commit 0f8479e2, 08:03 UTC):
- Ecclesiastes (970-931 BC): 1:1 «דִּבְרֵי קֹהֶלֶת בֶּן־דָּוִד מֶלֶךְ בִּירוּשָׁלִָם» and 1:12 «אֲנִי קֹהֶלֶת הָיִיתִי מֶלֶךְ עַל־יִשְׂרָאֵל בִּירוּשָׁלִָם» say what the testimony quotes; the narrator speaks of Qoheleth in the third person and in the past in 12:9-10 («וְיֹתֵר שֶׁהָיָה קֹהֶלֶת חָכָם»). The testimony rightly says the text does not name Solomon. Signatures now 6.
- Haggai (520 BC): 1:1, 1:15, 2:10 name «בִּשְׁנַת שְׁתַּיִם לְדָרְיָוֶשׁ» and 2:1, 2:20 stand within it; Ezra 5:1 and 6:14 name Haggai's prophesying. Signatures now 9.
- Titus (AD 62-68, tradition): 1:1 names Paul, 1:4 Titus, 1:5 «ἀπέλιπόν σε ἐν Κρήτῃ», 3:12 Nicopolis, as the testimony says; the years rest on the tradition the testimony names, which the text neither gives nor contradicts. Signatures now 6.
Colossians (6) and Galatians (9) were not signed, for this study does not use them as counted books. Books signed before by this analyst (Job, 2 Peter; Joel, Habakkuk, Malachi, 1 John, 1 Timothy) were not signed again.

## Counts

- Passages counted: 198, in 40 books (record section 2); 29 held by the merged records (26 by Lev.P3.concept.4, 3 by Ezek.concept.12).
- Concept-link lines queued: 203 (one per matrix passage of the 169 passages not held), in 40 books' queue.jsonl (commit 1826da2b).
- Links proposed: none.
- Matters handed to the standing council: H01 to H11 (handed-on.jsonl, commit 194e8432).
- Matters left open in the record: readings D01 to D11 and D13 to D16; D02 and D03 citation needed; observations O01 to O12; section 9, item 7.
- Library rows added: three (sefaria Mishnah_Kelim.1, Onkelos_Leviticus.10, Targum_Jonathan_on_Ezekiel.44), each read again after writing.
- Commits: 63d17283 (stage 1, record), cc856d46 (stage 1b, record corrected), 1826da2b (stage 2, queue), 194e8432 (stage 3, handed on), 0f8479e2 (facts), and this one (notes).
- Refusals: none.

## Prayer at the close

I prayed at the close in thanksgiving for the work given, asking that what is true in it serve the reading of God's word and that what is mistaken be found and corrected by the council, in the name of Jesus.
