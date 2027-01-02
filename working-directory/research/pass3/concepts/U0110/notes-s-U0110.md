# Notes of s-U0110: concept study U0110, Cutting off from the people

Analyst: s-U0110 (Claude Opus 5.5). Date: 2027-01-02. Clone: /home/user/analysts/study-11, branch pass3. Scratch (outside the repository): /home/user/scratch/study-11/ and its folder u110/.

## Why U0110 was taken up after U0108

This analyst finished U0108 (Impurity of death and its cleansing) as s-U0108. That study counted Num 19:13, 20, where the one who touches the dead and does not purify himself "shall be cut off" («וְנִכְרְתָה הַנֶּפֶשׁ הַהִוא מִיִּשְׂרָאֵל»; «מִתּוֹךְ הַקָּהָל»), and read Num 9:13, where the clean man who neglects the Passover is cut off; decision 47 of d02 names those verses in U0110. Its final message named U0110 as the waiting concept on which that reading bore most directly, and the coordinator assigned U0110 to this analyst, in clone study-11, as s-U0110 (the assignment /home/user/tools/studies/U0110.md). It is a study of its own: its passages were read from its own entry, its merged record and the text, not taken over from the U0108 record.

## Prayer at the start

I prayed at the start of the study, after reading the assignment and the rules of the reviews and the first list of located verses, and before the passages were read for the record, that God's name be hallowed in it, for wisdom asked in faith to read what Scripture says of the cutting off of a soul from his people as its authors meant it, and that the Holy Spirit guide the work and keep it from error and from any change to his word, in the name of Jesus and with thanksgiving.

## What was read first

1. The assignment in full, with its points from the reviews, which now include the rules decided in the second review (the second concept link on a passage of a contained concept; a held link where the count rests on an open reading; links outside the entry's Books; a passage in an account counted for its own words; a later text counted for its own words).
2. The brief, read again in full. The Pass 3 instructions, the specification of meaning and the reference of facts are unchanged since their last commit (3e7ee0ec), read in full for the earlier studies of this analyst on the same day; the section "Reference of facts" was read again for the signature.
3. The rules at the head of every decisions file of review 1 (d01, d04, d07, d10) and review 2 (d02, d05, d08, d11).
4. The entry U0110 at 52 of the concept list, with U0119 at 57 beside it; the merged record Lev.P3.concept.11; decision and question 47 of d02; the order of studies (U0110 in the third group, assigned to this clone).

## The rules of review 2 applied to this analyst's earlier lines (before the U0110 reading)

The coordinator's message named the rule on a second concept link for a passage of a contained concept as bearing on U0108.H01. Read with S4 of decisions-review2-d11, rule 5 of decisions-review2-d05, rule 4 of decisions-review2-d02 and rule 7 of decisions-review2-d08, it answers H01 in principle: a passage whose own words show only U0108 gets no U0107 link. Following the practice of another analyst who corrected its own lines at the start of its next study (s-U0634, record of U0634, dated correction), this analyst, as the same analyst (A11), appended 15 hold lines (phase "concept study U0107", analyst s-U0107) on the U0107 lines on passages that show only U0108, and wrote a dated correction at the end of the U0107 record and a dated note at the end of the U0108 record (commit a527fdec). The U0107 lines that show what U0107 adds stand, and are listed in the correction. The other rules of review 2 that bear on the U0107 lines outside Leviticus and Ezekiel (d08 rule 6, d11 S5, with U0107.H05) were not applied; they are left to the council, as the correction says.

## Method

- Every passage was read in its context in the edition (each book's `pass3/prep/plain.md`, WLC (OSHB) and SBLGNT). A locating script (scratch u110/loc.py) listed, from the macula-hebrew table in the library, every verse with the verb כרת in the niphal, hiphil or hophal (151 occurrences), and u110/prkrt.py printed each verse from the edition (krt-print.txt); every one was read. The Greek New Testament was searched by word for ἐξολεθρεύω and ἐκκόπτω. A second locating script, run inline on the same table and not kept as a file, listed the verses where the piel of חלל stands with «קֹדֶשׁ יְהוָה» in one verse (two verses: Lev 19:8; Mal 2:11; record O05). The scripts located words and printed text only; every judgement was made by reading.
- The matrix passage of each verse was found by u110/pid.py; the links of every passage read were dumped from the matrix, every book's pass3/links.jsonl and every queue (u110/links-dump.txt, 432 lines) and read before any link was judged.
- The LXX (CCAT) was read at every counted place (scratch lxx.py); the SBLGNT apparatus for Acts 3:23 (library); Jubilees from the branch apocrypha-pseudepigrapha by `git show FETCH_HEAD:site/data/text/Jub.js`, after `git fetch origin apocrypha-pseudepigrapha` (English only); BDB for כָּרַת.
- The library's INDEX.md was checked before the fetch. One file was downloaded in full from Sefaria (Mishnah Keritot 1, HTTP 200); its row was appended to INDEX.md and read again eleven seconds later; the time first written in the row (09:02) was wrong and was corrected to the true time (08:54) in the same row, and read again after eleven seconds. Its Hebrew is stated as copyright and its English is CC-BY-NC; neither is quoted. No request met a 403 or a security check. No file from the library was committed.
- Hebrew and Greek spans were checked against the editions by script (scratch u280/fixquotes.py, u64/grk.py), which compares and normalizes code points only. The spans not found in the SBLGNT are, by reading, the LXX quotations, each checked by printing the CCAT text.

## The tests applied

T1 (the removal), T2 (the ground) and T3 (YHWH the agent, not the community's execution) were applied to every counted passage in its own wording. All 29 meet all three; none failed. Three are counted on another verb of the same act (Lev 23:30 «וְהַאֲבַדְתִּי», Ezek 14:9 «וְהִשְׁמַדְתִּיו», Deut 29:20 «וְהִבְדִּילוֹ»), each with the "from" of the people. Passages that fail T3 (removal by men: Ezra 10:8; 1 Cor 5:2, 13; John 9:22; the king in Ps 101:8 and 1 Sam 28:9) or T1 (a line, a house, a name, the wicked in general, a remnant or a nation) are in section 2a and, where the reading could go either way, handed on (H04).

## Decisions

1. **Passages outside the Description's offences and the Books** (Genesis, Exodus, Deuteronomy, Ezekiel, Malachi, Acts) meet T1-T3 in their own words, in the formula of the Name or by YHWH's own sentence. Their belonging rests on reading the Description's list of offences as instances, not a bound, which would widen the Description; so they are counted, their concept links are queued as held, and the scope is handed on (H02), by d08 rule 6 (c) and d11 S5.
2. **Num 9:13; 15:30-31; 19:13, 20** are named in the Includes and held by no U0110 record (Num.P3.C.015 is merged in U0119, Num.P3.C.016 in U0108); by d02 rule 7 a concept link is queued on each, and it stands. U0108 and U0119 neither contain nor are contained by U0110, so the passages are linked to each unit whose concept their words show (d08 rule 7).
3. **No new link.** Mal 2:11-12 with Lev 19:8 meets the wording test, but rests on the sense of «קֹדֶשׁ יְהוָה» in Mal 2:11, which is open; handed on (H06) with no line. The held link Num.9.13a>L0 rests on the formula alone; the reading favours an observation; handed on (H03), no line.
4. **Lev 23:30** is held within Lev.23.26a and counted as described with 23:29; the entry's misquotation of it is handed on (H05).

## Facts

- The date of Acts had nine distinct analysts (ten signatures, two by identifiers of one analyst). Its basis was verified from the text (Acts 1:1-2, the address to Theophilus and the former book; 16:10, the "we"; 28:30-31, the two years in Rome, ending «ἀκωλύτως») and signed as s-U0110 at 08:53 UTC (commit ae098cf0), after a pull and with a push at once. No identifier of this analyst had signed it.
- Genesis, Exodus, Leviticus, Numbers, Deuteronomy, Ezekiel have ten distinct analysts; Malachi has ten and is signed already by A11; order.canon_fact has ten. None of these was signed.

## Counts

- Passages counted: 29 (Genesis 1, Exodus 5, Leviticus 14, Numbers 4, Deuteronomy 1, Ezekiel 2, Malachi 1, Acts 1); 14 held by Lev.P3.concept.11.
- Passages read and not counted: section 2a of the record, in seven groups (151 located uses of the verb read).
- Readings left open: D01-D06. Observations: O01-O06.
- Queue lines of U0110: 15 in 7 books (Exodus 5, Numbers 4, Ezekiel 2, Genesis 1, Deuteronomy 1, Malachi 1, Acts 1); 4 stand (Numbers, named in the Includes) and 11 are written as held with H02.
- Correction of the earlier study: 15 hold lines on U0107 lines (Numbers 10, Ezekiel 3, 2 Kings 1, Matthew 1), with the dated correction in the U0107 record and a dated note in the U0108 record.
- Matters handed on: H01-H06.
- Facts signed: 1 (the date of Acts).
- Library rows added: 1 (Sefaria Mishnah Keritot 1).
- Refusals by a tool or a permission check: none. One push was rejected by the remote as a race with another push, and one pull met a conflict in ezekiel/queue.jsonl; every line of both sides was kept and the push was made after the rebase.

## Stages

0. Correction of the U0107 lines under the rules of review 2 (commit a527fdec); signature of Acts (ae098cf0).
1. Record and notes begun (6a757ded).
2. 15 concept links of U0110 queued (372ad359), built by scratch u110/genq110.py from the record's spans, each line checked as JSON and its passage found in the book's matrix.
3. Six matters handed on (handed-on.jsonl, H01-H06), with these notes completed.

## Prayer at the close

I prayed at the close of the study with thanksgiving for the work given, asking that what is recorded here be true to God's word and serve its right reading, that its errors be found and corrected, and that the name of the Lord be hallowed, in the name of Jesus.
