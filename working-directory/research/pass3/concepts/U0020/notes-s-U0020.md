# Notes of s-U0020: concept study U0020

Concept: U0020, "The land that YHWH gives, sworn to the fathers, and its inheritance and possession". Clone: /home/user/analysts/study-02, branch pass3. Scratch: /home/user/scratch/study-02/u0020/ (outside the repository).

## Why this study follows U0014

I took up U0020 after U0014, in the same clone. The coordinator assigned it to me on my own report. U0020 belongs to U0014 in the list ([recorded: g01-020]). Its Includes list names passages I had just read for U0014: Num 14:23; 32:11; Deut 1:8; 30:20; Josh 1:2-6; 21:43. The land passages of U0014's groups C to F, its divergent reading V2 (the land received or not) and its handed-on matter HO-U0014-01 (the land as the promise's final object) bear directly on this concept. The study is carried out as a study of its own, from U0020's own entry and the book records it merges.

## Prayer at the start

- 04:30 UTC. I prayed in secret, as the brief directs. I hallowed God's name and asked for his kingdom and will. I asked for wisdom in faith and for the guidance of the Holy Spirit, so that the work is done without error and with reverence and alters nothing in his word. I asked forgiveness and deliverance from evil, in the name of Jesus, with thanksgiving.

## What was read first

1. The brief, BRIEF-concept-study.md, in full, once more at the start of this study. The Pass 3 instructions: Web sources, What Pass 3 does, Order of reading, Phases (with "The order of the concept studies" and "Review of the concept studies"), Links, Synopses, Notes, Reference of facts. The specification of meaning: kinds of record, expressions, concepts.
2. The entry U0020 (concept-list.md 5.1.5), with its sub-entries U0021, U0130, U0131 and U0132 as written beneath it. The order of studies as it stands at 04:27: U0021 is finished (study-12); U0130, U0131, U0132 and U0111 are waiting.
3. The four merged records: Num.P3.C.011 (passage_ids), Deut.concept.5 (the six references Deut 1:8; 4:40; 8:7; 11:12; 12:9; 30:20), Josh.P3.concept.1 (ten passages), Judg.P3.CON20 (36 passages). U0422 (concept-list, the land desolated, restored and divided) and U0301 (exile), for the boundary.

## Method, step by step

1. **Locating.** A script in the scratch folder (u0020/locate.py, words only) listed 988 verses holding the gift, possession, oath, inheritance, lot, holding, milk-and-honey, long-days and "off the land" words, and the Greek κληρονομ- and γῆ words. A second pass found מַנְחִיל (Deut 12:10), the gates formula (Deut 13:13; 16:5, 18; 17:2) and the suffixed forms of «מֵעַל אַדְמָתוֹ». Every located verse was read in its passage, book by book in the order Gen, Exod, Ps, Job, Lev, Num, Deut, Josh, Judg, 1-2 Sam, Ruth, Eccl, Song, Prov, Obad, Jonah, Amos, Hos, Nah, Mic, Isa, Joel, Hab, Zeph, Dan, Jer, Ezek, Lam, 1-2 Kgs, 1-2 Chr, Hag, Zech, Esth, Mal, Ezra, Neh, then the New Testament.
2. **Deciding.** Each entry was decided by reading and written with its words into the working list (u0020/entries.md), with the observations and exclusions beside it. Nothing was counted by the script.
3. **The matrix.** The matrix block of every entry was read (u0020/mx.py prints it). Each relation found missing or wrong was checked against the book's queue before a line was written. Record section 9.
4. **Passages and held status.** A script (u0020/held20.py, u0020/linkmap.py) found, for each entry, the matrix passages of its verses, the verse where each quoted segment stands, and whether a merged record holds the passage. Ten quotes did not match at first (segments that crossed verses, and two quotes from parallel texts that had been copied into the wrong entry); each was corrected by reading the verse.
5. **Writing.** The record was written from the working list; the tables were formatted from it by a script that copies the values (u0020/rows.py). The quotation checker (u0027/quotecheck.py) reports every Hebrew and Greek quotation of the record found in the 66 books, except three from Sirach, which are from the apocrypha branch's edition file and were checked against it by reading.
6. **Queue.** 290 lines, formatted by u0020/mklinks.py and u0020/relq.py from the decided entries and relations.

## Decisions (with the reason for each)

- The lot and the bounds are counted within U0020, because the text gives the gift and the lot in one sentence (Num 33:53-54; Ezek 47:14) and g01-020 holds it so. U0130 is noted; the placement is handed on (HO-U0020-01).
- The Genesis land clauses are counted here as the origin of the oath formula, though U0014 holds the promise as a whole.
- The laws framed "when you come into the land which YHWH gives" are counted (named). The gates formula is not (the gift is of the towns, said in passing).
- The land lost and the return are counted only where the gift words stand; otherwise they are U0301's or U0422's.
- Ps 25; 37; Prov 2:21-22; 10:30 are counted for the wording «יִירְשׁוּ־אָרֶץ» / «יִשְׁכְּנוּ אָרֶץ». Ps 61:6 «נָתַתָּ יְרֻשַּׁת יִרְאֵי שְׁמֶךָ» was first written as described and then taken out: the land is not named, and the brief records nothing the text does not clearly support.
- 1 Kgs 8:56 was first written as an entry and then moved to the relations: it names rest, not the land.
- Acts 7:16 was first written as an entry and then moved to the divergent readings (R3).
- Deut 33:28-29 is counted as described (the land of grain and wine, no gift word).
- Judg.6.3a and Judg.11.1a, held by Judg.P3.CON20, are found not to show the concept; removal is queued (record S7).
- Where an entry runs over more matrix passages than its words stand in, the link is queued where the words stand; the record says so in its summary.
- Relations whose direction the order of writing cannot fix (Ps 44:4 / Josh 24:12; Jer 3:19 / Ps 106:24) are observations, not queued links.

## Facts

- The positions of all books used were checked in facts/order-of-writing.json after a pull. Books used with fewer than 10 signatures: Josh (9), Prov (9), Lam (8), Gal (7), Eph (9), already signed under my earlier names (s-U0027, s-U0022, s-U0013, s-U0022, s-U0014), so not signed again; Obad (1) and Ezra (6), which I verified and signed at 04:45 UTC (commit 0028db30). Obadiah: Obad 1:1 «חֲזוֹן עֹבַדְיָה» gives no date; Seder Olam Rabbah 20 (library, Sefaria) reads «חזון עבדיה וגו' (עבדיה א א), אימתי היתה מלחמה זו, בימי אמציה». Ezra: 7:7-8 (the seventh year of Artaxerxes), 7:28 «וַאֲנִי הִתְחַזַּקְתִּי כְּיַד־יְהוָה אֱלֹהַי עָלַי» (first person), 10:17 (the first month).

## Sources

- Library index checked for Josephus, Jubilees, Sirach, Qumran, DJD: Josephus (Whiston, gutenberg 2848) is in the library and was read at Ant. 5.1.21-24. Sirach 46 (Swete) and Jubilees 10:29-34 (Charles) were read on the apocrypha branch with git show, read only. No Qumran edition is in the library; Deut 32:8 is marked citation needed (DJD XIV). Nothing was downloaded in this study; no 403 or security check was met.

## Tool or permission refusals

- None.

## Times (UTC)

- 04:30 start and prayer. Reading of the located verses, the working list, and the matrix tests until about 04:44. 04:45 facts signed and pushed. 04:49 record assembled; 04:54 handed-on and notes.

## Prayer at the close

- 04:55 UTC. I prayed in secret, as the brief directs: I gave thanks to God for his word and the land he swore to the fathers, asked forgiveness for every error in this work and that nothing written here alter or add to his word, and asked that it serve his name and his kingdom, in the name of Jesus.

## Summary

254 entries; the words stand in 317 matrix passages, 42 held by the merged records and 275 queued as links. 13 relation lines and 2 boundary lines queued. 4 matters handed on (two placements, two joins). Nearest waiting concept: U0130.

- The study was committed as 186e0175 (record, notes, handed-on, 290 queue lines) after the facts commit 0028db30, and pushed to pass3.
