# Notes of s-U0051: concept study of U0051, "The name of YHWH"

Clone /home/user/analysts/study-11, branch pass3. Assignment: /home/user/tools/studies/U0051.md. Editions: WLC (OSHB) and SBLGNT from each book's pass3/prep/plain.md; Greek Old Testament from the CCAT morphological text of Rahlfs (project library). Scripts, which only locate words and print text, are kept in /home/user/scratch/study-11/u51/.

## Prayer at the start

- 2027-01-02: prayed, with thanks, that the name of the Lord be hallowed in this study of his name, that his kingdom come and his will be done in it, for wisdom asked in faith, for the guidance of the Holy Spirit so that nothing be added to his word or taken from it, for forgiveness and for deliverance from error and from evil, in the name of Jesus.

## Stage 1: what was read first

- The assignment; the brief (BRIEF-concept-study.md) in full; the Pass 3 instructions in full, with phase 4, "The order of the concept studies", "Review of the concept studies" and "Reference of facts"; the specification of meaning; the order of writing (facts/order-of-writing.json, order.sequence); the source hierarchy given in the assignment.
- The entry U0051 (concept-list.md section 21), with the units beneath it (U0052 21.1, U0053 21.2, U0196 21.3, U0235 21.4, U0543 21.5) and the neighbouring units whose names hold the name (U0031, U0040, U0049, U0129, U0177, U0207, U0439, U0650, U0869, U0916, U0315, U0054), so far as they bear on the boundary.
- The three merged records: Exod.P3.CON01, Deut.concept.33, Amos.P3.concept.16.
- The order of studies as it stands after commit 90934efb: U0051 assigned to study-11; U0052 assigned to study-01; U0053, U0196, U0054, U0439, U0040, U0129, U0235, U0543, U0869, U0031, U0916 waiting.

## How the passages were found

- Scripts in /home/user/scratch/study-11/u51/ only located words and printed text:
  - loc.py matched the STEPBible glosses of plain.md ("name", "remembrance", "memorial", "renown") and, in the New Testament, Greek tokens beginning ὀνομ- or ἐπονομ- (after a first form that also caught οἰκονομ- and κληρονομ- was corrected), giving hits.txt (1,051 verses), sorted into the order of writing (hits_sorted.txt);
  - show.py, win.py, rd.py and heb.py printed the verses with their glosses and passage identifiers; lxx.py printed the CCAT Rahlfs Greek; lk.py and lkset.py printed the matrix links and links.jsonl records of given passages.
- Every candidate was read in its context and judged by reading: 373 Old Testament and 48 New Testament verses were kept as candidates (cand.txt, ntc.txt), in 360 passage groups (groups.txt). Passages without the word were added by reading: Exod 6:6-8 (held by Exod.P3.CON01), John 8:58 and Rev 1:8 (the words of Exod 3:14 in the Greek). Zeph 3:12 and Jas 5:14 were added on a second reading (the trust in the name as in Isa 50:10; the name of the Lord as in U0543's description).
- Passage data: u51/p/p01.txt-p06.txt, one line per passage (pid | ref | span | basis | how | take-up).
  - The first span check failed for every Hebrew span because the combining marks were typed in another order than plain.md has them; fix.py replaced each span by the identical-letter substring of plain.md (comparison ignoring only the order of marks), and then every span was found exactly. Two Greek spans were cut to avoid variant signs (Acts 2:21 rewritten to the unmarked words; Rev 15:4 the same).
  - build.py ordered the passages by the order of writing and the text, numbered them P001-P334 and rendered section 2; assemble.py put the record together and wrote the queue lines.

## Stage 2: the passages

- 334 passages, P001-P334: 293 in the Old Testament and 41 in the New, in 41 books. 20 are held by the three merged records.
- The boundary (record section 2a): men's calling on the name (U0031) and the names of other gods, places, the king, the city and men are not counted; Joel 3:5 stays with U0031 while Acts 2:21 and Rom 10:13 are counted; Deut 9:28 names no name and is not counted, though the entry names it; the name of Jesus without the Father's name or an Old Testament name (Heb 1:4; Matt 12:21; Rev 19:12-16) is left to U0869.

## Stages 3-4: words, timelines, take-ups, relations, divergent readings

- Record sections 4-10. Eleven divergent readings (D01-D11), twelve observations (O01-O12), six timelines (T01-T06), fourteen take-ups on existing links (K01-K14).
- The Greek Old Testament was read with lxx.py for every Greek form the record cites.
- Outside Scripture: Josephus, Ant. 2.12.4 (Whiston, library); Philo, De vita Mosis 2.114-115, 203-208 (library Greek); Mishnah Sanhedrin 7:5 (added to the library in this study from the Sefaria API, index line re-read 10 s after writing; cited by reference only); the Apocrypha in the CCAT Greek. The apocrypha-pseudepigrapha branch was not needed: the Greek texts cited are in the CCAT library copy.
- No Heiser, no "name theology" scholarship, no Targum of Exod 3:14 or Lev 24:16, and no Hebrew grammar or lexicon is in the library: each is marked "citation needed" in the record.

## Stage 5: changes, matters handed on, facts

- Queue: 336 lines appended in 41 books' queue.jsonl (314 links of unheld passages to U0051; 16 lines recording D01-D11 and O02, O07, O10, O11, O12). Each file was checked to end with a newline before appending, every line was checked as JSON, and the diff showed only added lines (commit e8c91647).
- Handed on: U0051.H1-H4 (Books fields; six units holding a use of the name with no relation to U0051; the name in the New Testament; Exod 6:3).
- The reference of facts: the record uses the order of writing for 41 books. Fifteen facts had fewer than 10 signatures; each was verified and then signed as s-U0051 (commit 1849c6ae, pulled before writing and pushed at once):
  - from Scripture, in plain.md: Josh 24:26; 15:63; Judg 17:6; 1:21; 18:30; Prov 1:1; 25:1; Amos 1:1; Zeph 1:1; 2:13; Ezra 7:7-8; 10:17; Neh 1:1; 5:14; 13:6; Phil 1:1, 13; 4:22;
  - from tradition, in the library copies: Job, Bava Batra 14b ("Moses wrote his own book ... and the book of Job"); Joel, Seder Olam Rabbah 20 («יואל ונחום וחבקוק נתנבאו בימי מנשה»); Mal, Targum Jonathan on Malachi 1:1 («דְיִתְקְרֵי שְׁמֵיהּ עֶזְרָא סַפְרָא»); Mark, Irenaeus, Against Heresies 3.1.1 ("after their departure, Mark ... did also hand down to us in writing"); 1-2 Tim, Jerome, Lives of Illustrious Men 5 (Paul dismissed by Nero, and beheaded in Nero's fourteenth year); Jas, Eusebius, Church History 2.23, with Josephus' Antiquities 20 (James put to death when Festus was dead and Albinus on the way).
  - The first attempt rewrote the whole file with another indent; it was undone before any commit and the file rewritten with its own indent, so that the diff holds only the fifteen signatures.

## The related concept still waiting

- U0053 (Profaning and sanctifying YHWH's holy name; item 29 of the order of studies, first group, waiting). It stands beneath U0051 (agreed), and its placement beneath U0196 and U0439 is disputed. This study has read every passage of the holy name profaned and sanctified (Lev 18-24; Amos 2:7; Jer 34:16; Isa 48:11; Ezek 20; 36; 39; 43; Matt 6:9), has handed on its Books field (H1), and has recorded the readings on Lev 24:11-16 (D04) and the ground of Ezek 20 and 36 in Josh 7:9 and Isa 48:9-11 (O07). U0439 (For the sake of his name) would follow closely, and its relation to U0051 is handed on (H2).

## Prayer at the close

- 2027-01-02: prayed in thanks for the word read, that what is recorded of his name be true to the text and neither added to nor taken from, that the reviewer and the council be given wisdom in the matters handed on, and that his name be hallowed among all who read it, in the name of Jesus.
