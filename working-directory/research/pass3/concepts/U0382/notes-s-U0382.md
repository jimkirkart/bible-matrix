# Notes of s-U0382: concept study U0382, YHWH rejoicing over his restored people

Analyst s-U0382 (A01 in facts/analysts-of-the-concept-studies.md). Clone study-02, branch pass3. Date 2027-01-02.

## Why U0382 was taken up after U0340

This analyst worked before as s-U0013, s-U0027, s-U0022, s-U0014, s-U0020, s-U0130, s-U0379, s-U0381 and s-U0340. At the close of U0340 (Israel made a name and praise among the peoples), the analyst named U0382 as the nearest waiting concept, for three reasons:
- U0382's merged record, Zeph.P3.concept.20, stands in the same passage (Zeph.3.14a, with 3:18-20 beside it) that U0381 and U0340 read in full.
- The placement question handed on in HO-U0381-01 and HO-U0340-01 (the numbering of the Zephaniah record's placement fields) is the question the entry's writer's note raises on U0382's Belongs to.
- The joy passages named in the merged record (Isa 62:5; Jer 33:9 beside them) were read in context for U0340.

The coordinator assigned U0382 to this analyst on that ground. The study is done as a study of its own, from U0382's entry and record; the U0381 and U0340 records are points of comparison, not foundations. The rules decided in the second review (decisions-review2-d02, d05, d08, d11) were read before counting, with those of review 1.

## Opening prayer

08:51 UTC: Prayed in secret, with thanks, asking to see what the text says of YHWH's own joy over his people, and to keep it apart from the people's joy and from what I would like it to say.

## Read first (08:49-08:51)

- /home/user/tools/studies/U0382.md in full (77 lines). It differs from U0340.md only in the concept, the list file (w06) and the review-2 points.
- The rules at the head of decisions-review1-d01, d04, d07, d10 and decisions-review2-d02, d05, d08, d11.
- git log shows no change to working-directory/instructions/ since 01:58, so the brief, the instructions and the specification read for U0379 this session are the current text.
- The entry (concept-list.md 115.3.3.7), with the writer's note on Belongs to. The merged record Zeph.P3.concept.20 in full, and Zeph.P3.link.a17 (Zeph 3:17 to Deut 30:9).

## Log
- 08:51-08:53: Scratch folder u0382 set up (scripts copied from u0340). locheb.py lists OT verses with the verbs שׂוּשׂ, שָׂמַח, גִּיל, רָנַן, עָלַץ, עָלַס, חָפֵץ, רָצָה (and the nouns מָשׂוֹשׂ, חֵפֶץ, שִׂמְחָה) in a verse that names God or where the verb is first person singular: 228 verses. They were split by the person of the verb (113 third masculine singular or first singular; 115 others) and every reference was read. locheb2.py did the same for אָהַב, שָׁעַע and the nouns שָׂשׂוֹן, גִּילָה, רִנָּה, שַׁעֲשֻׁעִים, אַהֲבָה (128 verses). A third search found the second masculine singular forms addressed to God and the noun רָצוֹן. A Greek search (MorphGNT lemmas) found χαρά, χαίρω, εὐφραίνω, ἀγαλλιάω, συγχαίρω or εὐφροσύνη in a verse with θεός, πατήρ, κύριος or οὐρανός: 42 verses, all read.
- 08:53-08:54: Candidates read in context with rng.py. Tests fixed (record section 1): A, YHWH is the subject of a verb of joy; B, over his people; C, a setting of restoration in the verse or its matrix passage. The tests were applied alike. 5 entries are counted (Zeph 3:17, which the merged record holds; Deut 30:9; Isa 62:5; Isa 65:19; Jer 32:41). Held: the delight and favour words (HO-U0382-03), love without joy (HO-U0382-04), Jer 33:9 (HO-U0382-05), and Luke 15 with Matt 18:13 (HO-U0382-06). Everything else was set aside by class (record section 7).
- 08:54: Links checked in the matrix, links.jsonl and queue.jsonl:
  - Zeph.3.14a>L1 to Isa 62:5 (completed). The Isaiah end, Isa.62.1a>L7, was removed for direction.
  - Zeph.P3.link.a17 to Deut 30:9.
  - Isa.65.17a>L4 to Isa 62:5 (in Isaiah's hold list).
  - Jer.32.39a>P3-L1 (Jer.P3.L.209) to Deut 28:63, queued by the Deuteronomy analyst, who removed Deut.28.62a>L1 from the earlier end.
  - Deut.L.new.82, from Deut 30:9 to 28:63.
  No concept link of U0382 is queued anywhere yet.
- 08:54-08:55: Rahlfs read with beta.py (Zeph 3:17; Deut 28:63; 30:9; Isa 62:5; 65:19; Jer 39:41 = MT 32:41; Jer 40:9 = MT 33:9; Ps 146:11 = MT 147:11; Ps 149:4). Swete Jer 39:41 and 40:9 agree with Rahlfs. The OSHB XML was read at Ps 85:2 (Ketiv «שבות», Qere «שְׁבִית») and Hag 1:8 (Ketiv «ואכבד», Qere «וְאֶכָּבְדָה»). The SBLGNT apparatus at Luke 15:7 and 15:10 shows word order only.
- 08:55: INDEX.md checked. The Targum of Zephaniah 3 was already in the library. Five chapters were downloaded in full from the Sefaria API (HTTP 200 each) and entered in INDEX.md; the index was read again 11 seconds later and the lines were there:
  - Targum Jonathan on Jeremiah 32 and 33, and on Isaiah 62 and 65;
  - Onkelos Deuteronomy 30.
  Licences are as stated in the files. Only the Aramaic is quoted.
- 08:56: Facts: Deut, Isa, Jer, Zeph, Ps, Ezek, Num and Mal each have 10 distinct analysts, and Hos has 11. Luke has 10 signatures from 9 distinct analysts, and Mic 11 from 9. A01 has signed both, so this analyst cannot add a signature. No fact of Luke's or Micah's order is used: Luke's passages are held, and Mic 7:18 is set aside without a direction. Matt and Hag are named only among the passages held or set aside, and no fact of their order is used.
- 08:58-09:00: record.md written (14 sections), followed by handed-on.jsonl (HO-U0382-01 to -08). quotecheck.py was run on both. Every WLC and SBLGNT quotation was found. The quotations it does not find are the Rahlfs, Targum and apparatus quotations, the Ketiv/Qere forms, and the root citation «שׂוּשׂ עַל»; each was checked by eye against beta.py and the library files.
- 09:00-09:01: 7 lines appended:
  - deuteronomy/queue.jsonl: 1;
  - isaiah/queue.jsonl: 3;
  - jeremiah/queue.jsonl: 2;
  - zephaniah/queue.jsonl: 1.
  They are 4 concept links, each naming HO-U0382-02, and 3 cross-language lines. git diff --numstat shows additions only, each appended line parses as JSON, and every WLC span is found by quotecheck.
- The Swete text of Jer 39:41 ends «αὐτούς,» (acute before the comma), where Rahlfs has «αὐτοὺς». The Jeremiah line quotes Rahlfs and says that Swete agrees in its words.

## Closing prayer

09:01 UTC: Prayed in secret, giving thanks for the text read today, and asking that what is held and handed on here be weighed rightly by those who decide it.

## Resume note

The study is complete. To resume or check it:
- Record: research/pass3/concepts/U0382/record.md. Handed-on matters: handed-on.jsonl.
- Scratch, outside the repository, in /home/user/scratch/study-02/u0382/:
  - locheb.py and locheb2.py, with their outputs heb_hits.txt, keep.txt, rest.txt and heb2.txt;
  - the queue lines in qlines.txt.
- The Greek search was run inline and is recorded in the log above.
- The five Targum and Onkelos chapters downloaded for this study are listed in INDEX.md at 08:55.
