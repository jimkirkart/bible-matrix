# Notes of s-U0039: concept study of U0039, YHWH dwelling in the midst of his people

Analyst: s-U0039 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-08, branch pass3. Begun 2027-01-02.

## Why this study was taken up

I took up U0039 directly after finishing U0413 (the covenant formula), in the same clone. The reason is that the reading of U0413 bore directly on it. In Exod 29:45-46, Lev 26:11-12, Ezek 37:26-28, Zech 2:14-15 and 8:3, 8, 2 Cor 6:16 and Rev 21:3, the formula stands beside YHWH's dwelling in the midst of his people. I told the assigning agent, and it assigned U0039 to me; it was still waiting, item 19 of the first group in the order of studies. I study it as a study of its own, from its own entry and the records it merges.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and His will be done in it, that He give me wisdom in faith to read His word as its authors meant it, guided by His Spirit, that I add nothing to it and alter nothing in it, that He forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## State of the work (kept so the study can be resumed exactly)

**Stage 1, the reference of facts.** As s-U0413, earlier the same day, I had signed order.canon_fact and the dates of Gen, Exod, Lev, Num, Deut, 2Kgs, Jer, Ezek, Hos and Zech. I did not sign those again as s-U0039: a second signature from the same analyst is not an independent check. As s-U0039 I verified twenty more facts against their basis texts (plain.md of each book) and, where a fact rests on tradition, against the library copy of the source. Those sources were Seder Olam Rabbah 20 (Sefaria, for Joel), Irenaeus, Against Heresies 3.1.1 and 5.30.3, and Eusebius, Church History 3.23 and 6.14 (newadvent). The facts signed: Ps, Josh, 1Sam, 2Sam, Mic, Isa, Joel, Zeph, 1Kgs, 1Chr, 2Chr, Hag, Matt, John, Acts, 1Cor, 2Cor, Eph, Heb, Rev. They are signed {"date":"2027-01-02","time":"02:52","analyst":"s-U0039"}, committed and pushed in 08058fde.

**Stage 2, the reading.** I read the entry (concept list section 20) with the neighbouring units U0036, U0038, U0040, U0273, U0430, U0583, U0833, U0569 and U0280. I read the nine merged records (Exod.P3.CON23; Lev.P3.concept.9; Num.P3.C.001; Joel.P3.concept.9; Zeph.P3.concept.12; Ezek.concept.25 and 26; 1Kgs.P3.concept.06; Zech.P3.concept.5) and every passage in WLC or SBLGNT, with the LXX (CCAT Rahlfs, betacode converted for reading).

I found further passages by reading the books, with a script that locates the words only. It searched for:
- שכן with YHWH, his glory or his cloud;
- מִשְׁכָּן, מִקְדָּשׁ;
- בְּתוֹךְ and בְּקֶרֶב with YHWH;
- הִתְהַלֵּךְ בְּתוֹךְ;
- יָשַׁב of YHWH's seat;
- Greek σκηνόω and κατασκηνόω, κατοικέω and ἐνοικέω, ναός, κατοικητήριον.

I read each hit in its context and judged each one myself.

Result: 103 passages (87 OT, 16 NT), in the order of the reference.

Read and not counted (record section 12), among others:
- Gen 3:8; 9:27; 28:16-17;
- Deut 12:5, 11 (the name; D4); 33:12; 33:16;
- Lev 20:3; 21:23; 26:2, 31;
- Jer 7:3, 7 (D5, Vulgate citation needed: not in the library); Jer 7:12;
- Isa 60:13; Hos 5:15; Lam 2:1, 7; Mal 3:1;
- Matt 1:23; 18:20; Col 1:19; 2:9.

Same-period writings were read for usage only: 2 Macc 14:35, Wis 9:8, Sir 24:8-11, Tob 13:11 (CCAT), Jubilees 1.16, 26-28 (English only, branch apocrypha-pseudepigrapha, read with git fetch and git show FETCH_HEAD:site/data/text/Jub.js), and the Targums on Joel 2:27; 4:17, 21 and on Exod 24:16 (Sefaria, library).

**Stage 3, the matrix.** I printed the outgoing matrix links and the pass3 links.jsonl records of each passage (links39.py) and tested them against the wording. The links that hold are listed in record section 11. I found four problems:
- Deut.23.10b>L0 was kept with the kind "unchanged";
- the Joel 4:17 span sits on Joel.P3.link.a11, whose from-passage is Joel.2.25a;
- Ezek.37.26a>L1 lacks the 37:26 span;
- Ezek.concept.25 lacks 37:26, 37:28 and 43:9.

I judged four new links probable: Deut 23:15 → Num 5:3, 2 Sam 7:6-7 → Lev 26:11-12, Josh 22:19 → Num 35:34 and Rev 7:15 → Ezek 37:27. There are two within-book links: Zech 8:3 → 2:14 and 1:16, and Ezek 48:35 → 35:10 (possible).

**Stage 4, writing.**
- record.md in 13 sections.
- handed-on.jsonl with U0039.H1 to H5. H1: placement under U0036. H2: U0040, both directions. H3: U0273. H4: Num 16:3 in both Includes and Excludes. H5: the overlap with U0833 and U0569 at John 1:14 and 2:19-21.
- The queue: 79 lines, phase "concept study U0039". These are 10 link or record changes plus 69 concept-link lines, one per matrix passage not carried by a merged record.
  - By book: Deut 7, 2Sam 2, Josh 5, Ezek 3, Joel 1, Zech 1, Rev 6, Exod 5, Ps 13, Num 1, 1Sam 2, Hos 1, Mic 1, Isa 6, Jer 4, 1Kgs 1, 1Chr 2, 2Chr 4, Hag 1, Heb 2, 1Cor 2, 2Cor 1, Eph 1, Matt 1, John 3, Acts 3.
  - Before committing, I checked every Hebrew span in the queue against the book's plain.md. The edition puts dagesh before the vowel, so my typed spans were replaced by the edition's own character order (fix39.py, same letters and marks). Spans that run across a verse boundary were split with " ... ".
  - Greek spans are quoted without the SBLGNT apparatus signs.
  - Every queue line parses as JSON. The diff adds lines and deletes none.
- The quotations in record.md are typed in Unicode's standard order of marks. To search them in plain.md, compare after NFC normalisation.

**Scripts** (in /home/user/scratch/study-08/, outside the repository; they locate and print only): show.py, pid.py, lxx.py, locate39.py, mblock.py, links39.py, ho39.py (writes handed-on.jsonl), q39.py (appends the queue lines), chk39.py, fix39.py.

**No refusal** by a tool or a permission check was met. Nothing was fetched from the web in this study; all sources were already in the library.

**Closely related waiting concepts** in the order of studies: U0036 (item 18), because the placement H1 is decided with it; and U0583 (item 21), the narrower concept beneath this one, whose passages 1 Cor 3:16-17, 6:19, 2 Cor 6:16 and Eph 2:19-22 are read here.

State: finished 2027-01-02.

## Prayer at the close

I gave thanks to the Father for His word and for the work given to finish, asked Him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve His people, in the name of Jesus.
