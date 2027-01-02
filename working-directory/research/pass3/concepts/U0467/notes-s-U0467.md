# Notes of s-U0467: concept study of U0467, "YHWH stirs the spirit and turns the heart"

Analyst: s-U0467 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-10, branch pass3. Begun 2027-01-02.

## Why U0467 was taken up after U0350

The same analyst took up this study directly after the study of U0350, "Plotting against YHWH", which it completed and pushed as s-U0350 (commit 02ce4a04). Before that it had done U0252, "YHWH's counsel that stands, and the plans of men". At the close of U0350 I advised U0467, and the coordinator assigned it. The reasons:
- U0467 belongs to U0252 [agreed], and the U0252 study read and counted passages where God turns the heart or stirs the spirit: Prov 21:1; Jer 51:11; 2 Sam 24:1; Josh 11:20; Rev 17:17. The U0252 record (section 5) said that U0467 holds them as the turning of the heart.
- U0350 met this concept at Rev 17:17, where God gave into the kings' hearts to do his mind.
That reading was still held. This study tests the U0252 record's statement afresh (Josh 11:20 in particular: see the record's section 5 and H4).

U0467 is studied here as a study of its own: from its own entry (concept-list.md 43.8, also named at 62.7.3 and 113.9.2; list/w07-entries.md), its two merged records (Hag.concept.7; Ezra.concept.2) and the passages they cite.

## Prayer at the start

I prayed that the Father's name be hallowed and His will done in this study, that He give wisdom, in faith, to read His word as its authors meant it, guided by His Spirit, adding nothing to it and altering nothing in it, that He forgive my errors and keep the work from error and evil, in the name of Jesus, with thanksgiving.

## Read for this study

- The assignment (tools/studies/U0467.md), in full. Its "Points from the first review" are the same as in the U0350 assignment.
- BRIEF-concept-study.md, read again in full for U0350 today and unchanged since. The Pass 3 instructions, the specification of meaning and order-of-writing.md were last changed at 2027-01-02 01:58 UTC (commit 3e7ee0ec), and are unchanged since my full readings.
- The entry (43.8), with its four open matters:
  - Esther's favour (U0501), kept open by g06;
  - "the king of Assyria" in Ezra 6:22 (Ezra.ho.4);
  - the relation to U0455 (one member);
  - the relation to U0252 (agreed between g06.33 and G05-066; g06 judged g06.33 and g02.E104 related but distinct).
- The merged records, in full: Hag.concept.7 (haggai/pass3/concepts.jsonl) and Ezra.concept.2 (ezra/pass3/concepts.jsonl). Ezra.concept.2 names Ezra 1:1, 1:5, 6:22, 7:27 and 9:9; it does not name 7:28, which the entry includes.
- The book records the entry names: Ezra.ho.4 (ezra/pass3/handed-on.jsonl); Ezra.L.r12 and Ezra.L.c3 (ezra links); Hag.L.r2 (haggai links); 2Chr.36.22a>L3, >L5, 2Chr.P3.obs.05 and 2Chr.30.10a>P3.03 (2-chronicles links); Jer.P3.L.255 (jeremiah links); Neh.L.new.1 and Neh.L.new.2 (nehemiah links); 1Kgs.P3.H-09 and 1Kgs.P3.ws.20 (1-kings); Jer.P3.SYN.378 (jeremiah synopses).
- The entries of the neighbouring units in concept-list.md: U0058 (24), U0355 (65.2), U0409 (4.6.2), U0451 (65.4), U0501 (188), U0455 (113.9), U0511 (195.1), U0093 (43). I also read the U0252 record's statements on U0467 (section 5 and passage 19) and the U0093 record's P74 and contained list.

## Stage 1: the fact of the date of Haggai

- Haggai had 7 signatures in facts/order-of-writing.json. I verified it myself and signed as s-U0467, {"date":"2027-01-02","time":"06:59","analyst":"s-U0467"}, in commit 3238f67e. I pulled just before writing and pushed at once after. The file was written with indent 1 and no trailing newline; it had ended with a newline before.
- Basis: Hag 1:1; 2:10, 20 (the second year of Darius); Ezra 5:1; 6:14; Josephus, Antiquities 11.3-4 (library, gutenberg 2848: Darius son of Hystaspes, after Cambyses and the Magi; the work hindered "till the second year of the reign of Darius"; Haggai and Zechariah); Wikipedia "Darius the Great" for the accession in 522 BC, so that the second year is 520 BC.
- The Wikipedia article was not in the library. I downloaded it in full once: en.wikipedia.org/wiki/Darius_the_Great/index.html, HTTP 200, 780533 bytes, at 06:59 UTC. I entered it in INDEX.md in its sorted place and read the index again after 11 seconds; the row was there.
- No other fact used has fewer than ten signatures, except Esther (2), Malachi (8) and 2 Thessalonians (3). I use no date of those three books: their passages are observations only and are not placed in time. I have not signed any fact under an earlier study name that I signed here.

## Stage 2: the passages

- Scripts, all in /home/user/scratch/study-10/ (they locate words and print text; they judge nothing):
  - locate.py, regex over the consonantal text of every plain.md;
  - show.py, which prints verses;
  - pid.py, verse to matrix passage;
  - mlinks.py, which prints for each passage its matrix links, its Pass 3 link records and its queue lines (output u0467/mlinks.out);
  - lxx.py, CCAT Rahlfs in Greek letters.
- Searches: Hiphil of עור with God as subject; הפך / סבב / נטה / נגע / סות / נתן with לֵב or רוּחַ; נתן חֵן, (לְ)רַחֲמִים / חֶסֶד לִפְנֵי, נטה חֶסֶד; in the New Testament δίδωμι ... καρδία, διανοίγω τὴν καρδίαν, ἐνεργέω τὸ θέλειν, δίδωμι χάριν ἐναντίον.
- 43 candidate passages were read in full, with their context. Two were removed by my own tests:
  - Exod 35:34, skill given to the heart, not a resolve (O8);
  - Jer 51:1, «רוּחַ מַשְׁחִית» read as a wind by the Jeremiah record and by the Greek (D5, O11).

  41 passages remain. passages.tsv (pid | folder | ref | span | basis | how) was checked by canon.py, which replaces each span with the identical words of the edition text: all 41 were found.
- I checked Ketiv and Qere in the OSHB files for all 41 verses and the verses cited beside them. Only Ezra 4:2 has one, and it is outside the words I quote.
- Greek: CCAT Rahlfs for the Old Testament, with Swete for Ezra 6:22, Jer 28:11, 2 Chr 21:16, 1 Kgs 18:37, Isa 41:2 and 1 Chr 5:26. Swete's Ezra 6:22 has no «κύριος» and reads «καρδία» (record section 9). 1 Esdras and the Greek Esther come from the apocrypha-pseudepigrapha branch by git fetch and git show (site/data/text/1Esd.js, EsthGk.js), kept in scratch u0467/apo. I wrote nothing to that branch.
- The SBLGNT apparatus of Philippians was not in the library. I downloaded it in full once (raw.githubusercontent.com/LogosBible/SBLGNT/master/data/sblgntapp/text/Phil.txt, HTTP 200, 3925 bytes, 07:04 UTC). curl saved it first to a temporary path, and I then moved it into the library folder, the only copy. I entered it in INDEX.md in its sorted place and read the index again after 11 seconds; the row was there.
- Josephus, Antiquities 11.1.1-2 (library, Whiston's translation), read for the stirring of Cyrus (record section 10).

## Stage 3: the matrix and the queue

- For every passage I looked up the matrix, the book's pass3/links.jsonl, the book's queue.jsonl and the book's pass3/queue.jsonl. No line in any queue names U0467.
- Held by merged records: 6 passages (Hag.1.12b; Ezra.1.1b, 1.5a, 6.19b, 7.27a, 9.8a). I queued concept links for the other 35, and a line adding the span of Ezra 7:28 to Ezra.7.27a.
- New link queued: Isa 41:25 → 41:2 (callback, probable), Q-L1. No other link was proposed. The recurring expressions (O9, O10, O14) are recorded as expressions; a recurring expression is not a link.
- Not queued again: the link Ps 106:46 ↔ 1 Kgs 8:50 (already queued by U0921); the 2 Sam 24:1 / 1 Chr 21:1 divergence (U0318 D10, U0533 D2); the Chronicles frame 1 Chr 5:26 / 2 Chr 36:22, which the 2 Chronicles analyst has answered.
- write.py (scratch u0467) writes handed-on.jsonl and appends the 37 queue lines. It runs as a dry run unless given --go. It appends only, and adds a leading newline where a queue lacks a final newline.

## Stage 4: the record

- The record is record.md, assembled from part1.md, s2.md (made by gen_s2.py from passages.canon.tsv and mnotes.txt) and part3.md in scratch u0467.
- checkq.py (scratch u0467) checks that every quoted Hebrew or Greek string occurs in the edition texts: plain.md, CCAT, and the apocrypha files. Five strings are not found, and each is explained:
  - three from Swete, which checkq does not read («ἐπέστρεψεν καρδία βασιλέως», the longer Ezra 6:22 clause, «Θαγναφαμάσαρ»); I checked them by hand in swete-pass2;
  - «εἰ ὁ θεὸς ἐπισείει σε ἐπ’ ἐμέ», where I restored the elision mark that the converter drops (CCAT prints E)P');
  - «γνώμην μίαν», the RP reading in the SBLGNT apparatus of Rev 17:17.

  Lexical forms are written without guillemets, so that they are not taken for quotations.
- Tests applied to every counted passage. The ones met in another mood are Gen 43:14, 1 Kgs 8:50 and Neh 1:11 (prayers), Exod 3:21 (a promise) and 1 Sam 26:19 (a supposition). 1 Kgs 18:37 meets them on either reading. None fails them.

## Review points of the first review, as applied

- Links: each looked up in the matrix, links.jsonl and both queues before being called held, removed or missing (record section 2, "Matrix").
- Sources: the library index and working-directory/sources/ checked. Swete, the SBLGNT apparatus, BDB and Josephus are held. Philippians' apparatus was added. The Cyrus Cylinder is not in the index and is marked citation needed.
- Signatures: Haggai signed once, as s-U0467. I did not sign it earlier under another name.
- Open matters: every open matter of the entry and of the book records is handed on with all readings (H1-H4, H8), and my leaning is stated without closing it.
- Concept links: queued for all 35 counted passages not held, and the 7:28 span.
- Quotations: every Hebrew and Greek word quoted as the edition prints it. The apparatus marks are kept. Ketiv and Qere are checked. The elision restored at 1 Sam 26:19 is stated.

## Refusals

None. No tool or permission check refused an action.

## Concept to advise next

U0058, "The hardening of the heart" (order of studies 31, waiting). The boundary this study drew between God turning or stirring the will and God hardening it (H5: Ps 105:25; Exod 14:5; Deut 2:30; Josh 11:20) is the outer edge of U0058. My reading of those passages, and of why hardening was excluded here, bears on that study directly. U0355 (52, waiting) and U0409 (63, waiting) are also near (H5, H6), but less directly. U0455 and U0501 are not in the order of studies.

## Prayer at the close

I gave thanks to the Father for the work finished, asked Him to forgive what I have done amiss in it and to let nothing in it lead anyone from His word, in the name of Jesus.
