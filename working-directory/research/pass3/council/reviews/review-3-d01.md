# Review 3 of the concept studies: member d01

Pass 3, phase 4, "Review of the concept studies". Standing council member d01, 2027-01-02. Assignment: `/home/user/tools/council/review3-d01.md`. This is the third review, of the 56 studies finished since the second. d01's share is seven studies, and d01 took part in writing none of them: U0196, U0675, U0274, U0105, U0408, U0559 and U0870. They were reviewed in that order.

**What each study was tested against.**
- The Pass 3 instructions: phase 4, "How Scripture is read", "Review of the concept studies" and "Links".
- `instructions/pass3/BRIEF-concept-study.md` and the specification of meaning.
- The rules at the head of the decision files of review 1 (`council/register/decisions-review1-d01.md`, `-d04.md`, `-d07.md`, `-d10.md`), cited as "d01 rule n", "d04 Rn", "d07 Rn" and "d10 rule n"; and the rules of review 2, cited as "R2-d07 rule n" where `decisions-review2-d07.md` states the rule three or more members agreed on, and otherwise by the member (for example "R2-d11 S5").
- The points each study's assignment carried (`/home/user/tools/studies/<unit>.md`). U0196 and U0408 were written with the points of the first review only. They are judged by the rules of review 1, and what the rules of review 2 would change is recorded apart, under "Under the later rules". The other five were written with the points of the second review as well (compare `/home/user/tools/studies/U0488.md`).

**Texts read.**
- `source/bible/<book>/pass3/prep/plain.md` (WLC/OSHB; SBLGNT), with each book's `prep/matrix.md`, `pass3/links.jsonl` and `queue.jsonl`.
- The Greek Old Testament in the CCAT Rahlfs of the library (`sources/ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/`).

**How the checks were made.** For each study:
- Every Hebrew, Aramaic and Greek quotation in the record was located in the edition: strictly, then loosely (without accents, maqaf and marks), and for the Greek Old Testament in Rahlfs. Each quotation found only loosely was read against its verse.
- Each queued concept link was checked for a passage id that exists and a span that lies inside that passage's verses.
- Each queued link between passages was checked for direction and exact words at both ends.
- Each link the record calls held, removed or corrected was looked up in the book's `links.jsonl`.
- Each handed-on matter was read against the record.

Scripts located words and printed text. Every finding below was judged by reading. Queue lines added in this review carry the phase "review 3 of the concept studies". Register entries are in `council/register/review3-d01.md`. Notes: `council/notes/2027-01-02-d01-review-3.md`.

---

## U0196. The honour owed to YHWH and his name: those who honour him he honours

**What I read.**
- The entry (concept list 21.3, with 21.3.1-2).
- `concepts/U0196/record.md` (58 passages, sections 1-12), `notes-s-U0196.md` and `handed-on.jsonl` (H1-H4), in full.
- The 46 queue lines of phase "concept study U0196" in 20 books.
- In Hebrew and Aramaic, with context: 1 Sam 2:27-36; 4:19-22; 6:5-6; 15:23-30; 2 Sam 6:20-22; 12:7-12; Lev 10:1-3; Num 15:30-31; Deut 28:58-59; Ps 22:24-25; 29:1-3; 50:1, 14-15, 22-23; 74:1; 79:1; 86:9-13; 96:7-8; Prov 3:9-10; 14:31; Isa 24:14-15; 25:1-3; 42:12-13; 43:23, 28; 58:13-14; Dan 4:31-34; 5:20-23; Jer 13:16; Ezek 16:59; 17:19; 22:8; 1 Chr 16:28-29; 2 Chr 36:16; Hag 1:8; Mal 1:6-14; 2:1-9; 3:16-20.
- In Greek: Luke 17:15-18; 1 Cor 6:19-20; Rom 1:21-25; 2:23-24; John 5:22-23, 41-44; 8:49-54; 12:26, 42-43; Acts 5:41; 12:22-23; Rev 4:11; 14:7; 16:9; and every LXX reading the record cites (all found in Rahlfs as quoted).
- The link records named in the record (Ps.96.7a>L0 removed and L1 held; Rev.4.8b>L1 removed; Rev.16.8a>L2, Dan.5.22a>L2, Mal.2.8a>L0, 1Sam.15.30a>L0, John.12.42a>L1 held; Acts.12.20a>L1 corrected; 2Sam.L.new.1 and Mal.L.a2 added; 2Sam.12.10a>L0 → 2 Sam 7:15 only). Each stands as the record says.

The Hebrew and Aramaic quotations stand in the edition, with the Ketiv as printed and the Qere marked (1 Sam 6:5; 2 Sam 12:9; Jer 13:16; Ezek 16:59; Hag 1:8; Dan 4:31-32; 5:23; Prov 19:16). Every queued span lies within its passage. The first hearers are kept apart from later disclosure (section 7), and where the text does not say that Malachi takes up 1 Samuel, the record claims nothing (D6). The outside sources are marked "citation needed" where the library lacks them (the Targum). No link between passages is queued. The psalms are placed by heading or content, not at the position of the book. The signatures were checked one per analyst (notes, "Reference of facts"), and the study corrects, by its own new signature, an omission on Jonah that its analyst made in three earlier studies.

### Plainly wrong (corrected)

1. **Rev 14:7, P57: a quotation without the edition's marks.** The record quoted «τῷ ποιήσαντι τὸν οὐρανὸν». The SBLGNT prints «προσκυνήσατε ⸂τῷ ποιήσαντι⸃ τὸν οὐρανὸν». Corrected in the record and marked, with the earlier wording kept. The same quotation stands in the basis of the queued line on Rev.14.6a. I appended a line to `revelation/queue.jsonl` that corrects the basis. The span and the link stand.
2. **Acts 5:41, section 3: the same.** The record quoted «ὑπὲρ τοῦ ὀνόματος ἀτιμασθῆναι». The SBLGNT prints «⸂κατηξιώθησαν ὑπὲρ τοῦ ὀνόματος⸃ ἀτιμασθῆναι», so the closing mark stands within the quotation (d10 rule 9). Corrected and marked. No queue line is affected.

3. **Section 8: a source said not to be held that the library holds.** The record said that "no Targum of the Former Prophets or of Malachi is held in the library for these verses", and it marked Targum Jonathan on Mal 1:6 "citation needed". The index lists Targum Jonathan on Malachi 1, downloaded at 03:25 that day, before the study began, and on 1 Samuel 15 (03:58). Malachi 2 and 3 were added at 08:40. I brought the record up to date under d10 rule 7 and kept the earlier wording. I read the Aramaic of Mal 1:6, 11, 14; 2:2, 9 and 1 Sam 15:30 and recorded what it shows as outside readings of tier 5: the pair honour and contempt kept as יקר / בסר; the same root for the despisers made despised (2:9, «בְּסִירִין»); and Mal 1:11 read as Israel's prayer accepted now, which bears on D5 and decides nothing. The "citation needed" stands for 1 Sam 2:30, since no copy of Targum Jonathan on 1 Samuel 2 is held. No queue line is affected.

### Left open by the text (readings added)

1. **D10. The placement of Ps 50 (P13, P14).** The record places Ps 50 in David's day by «מִזְמוֹר לְאָסָף» (50:1), with 1 Chr 16:5, 7 and 2 Chr 29:30. The same heading stands over Ps 79, «מִזְמוֹר לְאָסָף אֱלֹהִים בָּאוּ גוֹיִם בְּנַחֲלָתֶךָ טִמְּאוּ אֶת־הֵיכַל קָדְשֶׁךָ», which tells the sanctuary's ruin as past. «לְאָסָף» also heads Ps 74. So the heading does not by itself set a psalm in Asaph's lifetime, and Ps 50's content names only Zion (50:2). I added the reading. It bears only on the order of two passages, since the record gives no direction and queues no link between Ps 50 and another book.

### Other findings (dispute register)

- **rv3-d01-001.** Rom 1:24 (P47) is counted for the answer of dishonour. The object of «ἀτιμάζεσθαι» is «τὰ σώματα αὐτῶν», while the study's T1 asks for God as the object. The same question arises at Mal 2:9, which the entry names.
- **rv3-d01-002 (for the list).** The study counts passages in eighteen books outside the entry's Books (1 Samuel, Malachi), and many of them lie outside the Description's "in what is offered him and in how his priests serve". It hands on neither the Books nor the Description.
- **rv3-d01-003.** Seven passages whose place the study itself hands on (H3: Lev 10:3, Isa 58:13-14, Rev 4:11; H4: John 5:23; 8:49-50; 8:54; 12:26) are linked, not held. This stood under one member's practice in review 1. See "Under the later rules".

### Under the later rules

Under the rules of review 2, the study would change in these ways:
- The seven lines of rv3-d01-003 would be held, each naming H3 or H4 (R2-d07 rules 3 and 5; R2-d11 S5).
- The widening of the Books would be handed on, and the lines outside the Description would wait on it if the council reads the Description as binding (R2-d07 rule 5; R2-d08 rule 6(c)-(d)).
- P47 (Rom 1:24), whose count the record calls "a reading of the study", would be held with its readings recorded (R2-d07 rule 3), unless the council finds under rv3-d01-001 that the study's T1 covers it.
- The containment rule (d01 rule 5, already in force in review 1) changes nothing. The passages of U0034 that the study counts (Mal 1:11, 14) are named in the entry's Includes, and the other offering passages (1 Sam 2:29; Isa 43:23; Ps 50:14, 23) name the honour in their own words.

### Handed-on matters

H1-H4 are sound. Each gives the passages, each option with its wording, and what would settle it, and none closes in the record what it hands on. H1 gives a basis from the text for direction between the overlapping books 1 and 2 Samuel (2 Sam 6:21, «אֲשֶׁר בָּחַר־בִּי מֵאָבִיךְ וּמִכָּל־בֵּיתוֹ», presupposes the narrative of 1 Samuel). H2 agrees with U0053.H2 and does not repeat it. H4 is the same matter the study names for U0845 in section 12. The widening of the Books is not handed on, and it is entered here as rv3-d01-002.

**Count for U0196:** corrections 3; readings added 1; register entries 3.

---

## U0675. The Father who sent the Son (and the Spirit of his Son)

**What I read.**
- The entry (concept list 224.2), with its three open disagreements.
- `concepts/U0675/record.md` (62 passages, 12 holding entries, sections 1-12), `notes-s-U0675.md` and `handed-on.jsonl` (H1-H9), in full.
- The 57 queue lines of phase "concept study U0675": 52 concept links (john 42, 1-john 2, luke 4, matthew 2, mark 1, romans 1) and 5 span corrections to the merged records.
- In Greek, with context: Gal 1:1-4, 15-16; 4:4-7; Rom 8:3; 1 John 4:9-14; Luke 4:16-21, 43; 9:48; 10:16; 20:13; 24:49; Matt 10:40; 15:24; 21:37; 26:39, 42; Mark 9:37; 12:6; 14:36; Heb 3:1; 10:5-9; Acts 3:20, 26; 1 Pet 1:12; and in John 3:16-17, 34; 4:34; 5:19-38; 6:29-57; 7:16-33; 8:16-42; 9:4, 7; 10:18-38; 11:42; 12:44-50; 13:3, 16, 20; 14:10-31; 15:10-26; 16:5-30; 17:3-25; 20:21.
- In Hebrew: Isa 48:16; 61:1; Zech 2:12-15; Deut 18:18. In Rahlfs: Isa 61:1; Job 14:1.
- The merged records Gal.P3.K026 and John.P3.concept.03 in the books' `concepts.jsonl`, for the span corrections; the link records named in section 6 (Luke.4.16b>L2 and L0; 1John.4.7b>L1 in the hold record 1John.P3.links.hold, whose note gives the 1 John analyst's basis for direction, handed on there as H-1Jn-01; the Synoptic receiving links).

Every Greek quotation stands in the SBLGNT with its marks. Those the check found only loosely run across two verses and stand as quoted. Every queued span lies within its passage. The five span corrections are sound: the merged records give John 3:17, 4:34, 6:38 and 12:49 without the edition's ⸀, and Gal 1:16 with an acute where the edition has «ἐν ἐμοὶ». The tests S1-S4 are stated and applied to each passage, and the passages whose count turns on an open reading or bound are held without a line (B01-B12). No Old Testament passage is counted for what only the New Testament says of it: Isa 61:1 is recorded as what Luke 4:21 discloses, apart from what its first hearers could understand. The record makes no claim from the law of agency and marks it "citation needed" (the Mishnah is not in the library's index). The eight links outside the Books name H9. The fact 1John was verified and signed, and John was not signed twice by the same analyst.

### Plainly wrong (corrected)

1. **Section 5, "Plainest passages": four numbers point to the wrong passages.** The record had "6:38 (Q24); 12:49 (Q46); 17:18 (Q60); 20:21 (Q64)". In section 2, John 6:38 is Q23, 12:49 is Q44, 17:18 is Q57 and 20:21 is Q61. Q24, Q46 and Q60 are other verses (6:39; 14:10; 17:25), and there is no Q64. Corrected and marked, with the earlier wording kept. No queue line is affected.

### Left open by the text (readings added)

None. The readings that the text leaves open (1 John 4:9; the Gethsemane prayers and Heb 10:5-9; the parable; Heb 3:1 and John 9:7; Acts 3:20, 26; the Spirit sent by the Son; the coming out from the Father) are already in section 9, each with its support.

### Other findings (dispute register)

None.

### Handed-on matters

H1-H9 are sound. Each gives the passages, the options with their wording, the study's own reading and what would settle it. None is closed in the record. H1 carries the entry's open disagreement (c), and H2 carries (b). H6 rightly hands on the two merged passages that fail the study's tests (Gal 1:1; 1:16) instead of dropping them (R2-d08 rule 6(a)). H9 hands on the Books, and the eight lines outside them name it (R2-d07 rule 5).

**Count for U0675:** corrections 1; readings added 0; register entries 0.

---

## U0274. Restoration: YHWH restores the fortunes of his people

**What I read.**
- The entry (concept list 115.3.3, named again at 201.2.3), with its five open disagreements.
- `concepts/U0274/record.md` (77 entries, sections 1-14), `notes-s-U0274.md` and `handed-on.jsonl` (HO-U0274-01 to -11), in full.
- The 63 queue lines of phase "concept study U0274": 61 concept links in 10 books (42 of them outside the Books, each naming HO-U0274-02), and 2 lines for the cross-language record (Deut 30:3; Jer 33:26, 48:47, 49:6).
- In Hebrew, with context: Deut 30:1-5; Obad 17-21; Amos 9:11-15; Hos 2:23-25; 6:11-7:1; 11:10-11; Mic 7:8-14; Joel 4:1-8, 18-21; Zeph 2:7; 3:14-20; Jer 23:3-8; 29:10-14; 30:1-3, 12-18; 31:4-5, 15-17, 23-28, 38-40; 32:15, 37-44; 33:6-13, 26; 46:26; 48:47; 49:1-6, 39; 50:19; Ezek 16:53-55; 29:13-14; 36:8-12, 24-36; 37:11-14, 21-25; 39:25-28; Isa 14:1-2; 19:22; 44:26-28; 49:8, 19-20; 60:10, 21; 61:4-7; 65:8-9, 17-22; Zech 1:12-17; 8:4-13; 10:6; 14:10-11; Dan 9:2, 25; Ps 14:7; 53:7; 85:2; 102:14-17; 126:1-4; 147:2; Job 42:10; Lam 2:14.
- In Rahlfs: Deut 30:3; Jer 36:14 (MT 29:14); Jer 30:17-21 (the Ammon oracle, which ends without the restoration, as the record says); Jer 31:44; Jer 25:19; Jer 40:11; Dan 9:25 (OG); Hos 6:11; Job 42:10.
- The reference of facts, Ps (its notes place Ps 126 "after the return of 538 BC"); the library's INDEX.md, for the Targum.

The quotations stand in the edition. The Ketiv is given as WLC writes it and the Qere beside it (Ps 85:2; 126:4; Joel 4:1; Zeph 2:7; Jer 29:14; 33:26; 49:39; Ezek 39:25; Isa 60:21; Lam 2:14; Neh 1:9). The forms the check did not find are the Qere and citation forms, and they stand as the record gives them. Every queued span lies within its passage. The tests are stated and applied to each entry in its own words. The gathering passages, whose place the entry leaves open, are held without lines, in every book alike. The contained concepts are handled by d01 rule 5 and R2-d07 rule 1: Hos 11:11, Isa 65:21-22, Ezek 37:14 and Zech 8:12 are linked only for the act this concept adds. The direction of each take-up in section 9 rests on the reference where the books do not overlap, and on Dan 9:2 for Daniel and Jeremiah, where they do. The record calls no formula a link (d10 rule 2). The two cross-language lines are sound: Rahlfs lacks the expression where the record says. The signatures were checked one per analyst (notes, 09:16).

### Plainly wrong (corrected)

1. **The psalms set at the position of the book** (section 2, opening; section 10, "Psalms (the book at position 4)"). The assignment directs that each psalm be placed by heading or content, "never at the position of the book of Psalms". The record sets all eight first, before Deuteronomy. Yet its own section 10 gives Ps 102 after a destruction of Zion, and Ps 126 and 147 at or after a return. Ps 126:1, «בְּשׁוּב יְהוָה אֶת־שִׁיבַת צִיּוֹן הָיִינוּ כְּחֹלְמִים», cannot stand before Deuteronomy. Corrected and marked in both places. Ps 14, 53 and 69 stand in David's lifetime, after Deuteronomy. Ps 102, 126 and 147 stand after a destruction or return that the text does not name, and Ps 85 has no placement, so their places among the prophets are unsettled. The rows of the table are left in their order, with the correction above them. No count, direction or queued line depends on this (section 9 draws no direction between a psalm and another book).
2. **Three counted entries that do not meet test A** (section 1: "A passage is counted when its wording meets all three tests"). The table marks Q30 Joel 4:7, Q39 Jer 30:12 and Q43 Jer 31:17 "B, C". Joel 4:7 «הִנְנִי מְעִירָם מִן־הַמָּקוֹם» and Jer 31:16-17 «וְשָׁבוּ בָנִים לִגְבוּלָם» are a bringing back with no act of A2, the kind the record holds in Held 1. Jer 30:12 is the wound, healed in another passage (30:17). All three are held by merged records, so they stay in the count, and no line is needed. I marked them in section 3 as counted by the merged record alone (R2-d08 rule 6(a); the assignment's point "record any passage you count that does not meet them"). If the council decides HO-U0274-03 so that the bringing home is within the concept, Q30 and Q43 meet A.

### Left open by the text (readings added)

1. **The Targum on «שׁוּב שְׁבוּת»** (section 8; HO-U0274-11). The record says no Targum was read, and it marks "citation needed" only for verses whose Targum the library lacks (Jer 29:14; 30:3; Amos 9:14; Ps 126). That is right as far as it goes. But the library holds Targum Jonathan on Jer 32-33 and Ezek 16 and 39. There the noun is rendered «גָלוּת» throughout, even where the Hebrew object is the land: Jer 33:11, «אֲרֵי אָתֵיב יַת גָלוּת אַרְעָא». I added this as a tier-5 witness to the reading "captivity", beside the Greek and against the Hebrew uses where no captivity is named. It is for the word study.
2. **Hos 6:11 in the Targum** (Held 2; HO-U0274-04). «אַף לְהוֹן יִמְטֵי חוֹבִין בַּאֲתָבוּתִי גַלְוַת עַמִי». The Targum reads the harvest as judgement for sins and keeps the clause with 6:11. I added this as an outside reading and tested it against the wording, which names no sin. The passage stays held.

### Other findings (dispute register)

None. I weighed one likeness and found it sound. Jer 33:12-13 is counted, though the record holds Jer 50:19 and 23:3, saying that "their pasture and increase are not the Description's settling". In 33:12-13 the waste place «מֵאֵין־אָדָם» and «בְּכָל־עָרָיו» is inhabited again by shepherds, which is the land resettled. In 50:19 and 23:3 the people are a flock brought back to its fold. The test is applied alike. Section 11 marks "citation needed" for BDB, which the library holds. Since the record makes no claim from it, nothing is wrong in its content.

### Handed-on matters

HO-U0274-01 to -11 are sound. Each gives the passages, each option with its support, and what would settle it. HO-01 joins the earlier handings-on without repeating their decision. HO-02 hands on the Books, and every line outside them names it. HO-03 carries the entry's open disagreements on the gathering. HO-04 to -06 are open readings held without links. HO-07 to -09 are bounds, held. HO-10 gives evidence on the entry's open items without closing them. HO-11 is for the word study.

**Count for U0274:** corrections 2; readings added 2; register entries 0.

---

## U0105. YHWH's rest, and hearing his voice today: the rest that remains for the people of God

**What I read.**
- The entry (concept list 47, with 47.1-2) and its open disagreement on U0004.
- `concepts/U0105/record.md` (13 passages counted; B1, 22 held; B2, 3 held; sections 1-13), `notes-s-U0105.md` and `handed-on.jsonl` (H1-H5), in full.
- The 31 queue lines of phase "concept study U0105" in 13 books: 6 concept links, 22 held lines on H2 and 3 held lines on H1.
- In Hebrew, with context: Ps 95; 132; Deut 12:8-11; Isa 66:1-2; 1 Chr 28:2-3; 2 Chr 6:40-42; every B1 verse at its place (Exod 33:14; Num 10:33-36; Deut 3:20; 25:19; Josh 1:13-15; 21:43-45; 22:4; 23:1; 2 Sam 7:1, 11; 1 Kgs 5:18; 8:56; 1 Chr 22:9, 18; 23:25; 2 Chr 14:5-6; 15:15; 20:30; Isa 14:3; 28:12; 63:14; Mic 2:10); Gen 2:2-3; Exod 20:11; 31:17.
- In Greek: Heb 3:7-4:11; Acts 7:48-50; Matt 11:28-29; Rev 14:13; Rom 11:2. In Rahlfs: Ps 94:1, 8-11; 131:8, 14; Deut 12:9; Isa 66:1; Josh 21:44; Gen 2:2.
- The SBLGNT apparatus in the library for Heb 3:9, 10; 4:3, 7 and Acts 7:49. Each reading the record gives stands there.
- The OSHB XML of Ps 95, 132, Deut 12, Isa 66, 1 Chr 28 and 2 Chr 6. No counted verse has a Ketiv, as section 9 says.
- INDEX.md, for the analyst's later note on Philo.

Every queued span, linked or held, lies within its passage. The held lines name the handed-on matter on which they wait, and the six lines that stand meet the test in their own words. Five of them are outside the Books and name H3 (R2-d07 rules 3 and 5). Heb 3:12-15 is counted for the summons with the hardening, which the contained U0681 does not hold alone, so it is not a second link for "today" (R2-d07 rule 1). God's seventh-day rest (B2) is held and not counted on Hebrews' reading of it (R2-d08 rule 3). The first hearers' rest (the land, the resting place in Zion) is kept apart from Hebrews' disclosure. Every direction in section 7 is stated with its basis, and the one without a basis (Isa 66:1 → Ps 132:14) is recorded as unsettled and handed on (H5). No counted passage rests on an outside reading.

### Plainly wrong (corrected)

1. **Section 3: Isa 66:1 misquoted.** The record had «מְקוֹם מְנוּחָתִי». The edition reads «וְאֵי־זֶה מָקוֹם מְנוּחָתִי», with «מָקוֹם» in the absolute, and section 2 quotes it rightly. Corrected and marked. The same form stands in H3 of `handed-on.jsonl`. As in review 2, I noted it in the record and left the handed-on line as written. No queue span is affected.
2. **D2: the RP reading at Heb 3:9.** The record had «ἐδοκίμασάν με». The apparatus in the library prints «ἐδοκιμασάν με RP», as section 2 of the record already gives it. Corrected and marked.
3. **Section 10: Philo said not to be in the library.** The record said that Philo's writings on God's rest are not in the library's index. The analyst's own later note, made in the U0004 study, says that this is wrong. I tested the note as a finding. INDEX.md lists Philo, Legum Allegoriae I-III (First1KGreek), downloaded at 02:46 that day, before this study. So the note holds. I marked the correction, with the earlier wording and the note kept. The "citation needed" stands for the rabbinic writings. The record claims nothing from Philo, whose reading of Gen 2:2 is in the U0004 record (section 10). No queue line is affected.

### Left open by the text (readings added)

1. **D9. «ἐν Δαυίδ» in Heb 4:7 and the placement of Ps 95.** The record places the psalm on the Greek heading and cites Heb 4:7 in support. «ἐν Δαυίδ» may name the man through whom God spoke. Or it may name the book, as «ἐν Ἠλίᾳ» names a passage in Rom 11:2, and then Heb 4:7 dates the psalm only "so long after" Joshua. Both readings are recorded. No link rests on the difference.

### Other findings (dispute register)

None.

### Handed-on matters

H1-H5 are sound. H1 carries the entry's open disagreement on U0004. H2 is a real bound: the Includes give the first hearers' rest "with Deut 12:9", and Hebrews says Joshua did not give it (4:8) where Josh 21:44 says YHWH gave rest. H3 hands on the Books. H4 joins U0063.H5 and does not repeat it. H5 leaves the direction unsettled where the books overlap. One handed-on line (H3) carries the misquotation corrected above. The correction in the record serves for it.

**Count for U0105:** corrections 3; readings added 1; register entries 0.

---

## U0408. The new and everlasting covenant

**What I read.**
- The entry (concept list 4.6, with 4.6.2 and the twelve open disagreements), and the entries of U0409 (65.3) and U0013 (for its Includes of Isaiah's covenant forms).
- `concepts/U0408/record.md` (31 passages, sections 1-13), `notes-s-U0408.md` and `handed-on.jsonl` (H1-H10), in full.
- The 11 queue lines of phase "concept study U0408" (isaiah 4, ezekiel 2, and one each in luke, 1-corinthians, romans, matthew and mark).
- The merged records Jer.P3.concept.04, Ezek.concept.20, Heb.P3.C.009 and 2Cor.CO4 (passages and passage ids), and the link records the record names (Ezek.L.new.30, 31; 1Cor.11.23b>L3, L4 removed; Heb.13.20a>L1 removed; Ezek.11.17b>L1 "direction undetermined"; Jer.32.39a>P3-L2; Isa.55.1a>P3-L1; 2Cor.3.1a>L3 corrected). Each stands as the record says.
- In Hebrew, with context: Isa 24:5; 42:1, 6; 49:8; 51:16; 54:7-10; 55:1-5; 56:1-8; 59:16-21; 61:1, 4-9; Jer 24:5-7; 31:31-34; 32:1, 37-41; 33:8; 50:4-5; Ezek 11:17-20; 16:59-63; 34:23-31; 36:24-28; 37:21-28; Exod 31:16. The OSHB XML for every Ketiv in the counted verses.
- In Greek: Luke 22:19-20; Heb 7:20-22; 8:1-13; 9:1-22; 10:11-18, 26-31; 12:18-24; 13:20-21; 1 Cor 11:23-26; 2 Cor 3:1-18; Rom 11:25-27; Matt 26:26-29; Mark 14:22-25; the SBLGNT apparatus at Matt 26:28, Mark 14:24, Luke 22:19-20, Heb 7:22 and 10:17. In Rahlfs (CCAT) and Swete: Jer 38:31-34; 39:39-40; 27:5; Ezek 11:19; 16:60; 34:25; 36:26; 37:26; Isa 27:9; 54:10; 55:3; 59:20-21; Sir 17:12; 44:18. Jubilees 1:23 in Charles's English (the apocrypha branch).
- Targum Jonathan on Jer 31, 32 and Ezek 11, 36 (library; see correction 4).

The Hebrew and Greek quotations stand in the edition, with the SBLGNT marks kept where they stand within a span. The readings ascribed to Swete against Rahlfs at Jer 38:33-34 and Ezek 34:25 are as the two texts print them. Every queued span lies within its passage. The record keeps what the first hearers could understand (section 4, "What was spoken") apart from what the New Testament says was fulfilled, and it draws no direction between the overlapping books of Ezekiel and Jeremiah, though the texts' own dates would favour one (H10). The count adds up: 26 named and 5 described, of which 20 are held by merged records and 11 are queued. The signature on Hebrews is in the reference.

### Plainly wrong (corrected)

1. **The header: a Ketiv placed in a counted passage where none stands.** The header said that the counted passages hold two Ketiv, Ezek 16:59 and 37:22. Ezek 37:22 is not in a counted passage: the study counts Ezek 37:26-28. The OSHB marks one Ketiv in the counted verses, at Ezek 16:59. Corrected and marked. No queue line is affected.
2. **Heb 13:20 (passage 23): counted by a test it does not meet.** The record gave "test 1b, 1c". Test 1b asks for a covenant in the restoration after judgement, which YHWH says he will make, establish or give, or in which the people are joined to him. Heb 13:20-21 is a blessing that names «ἐν αἵματι διαθήκης αἰωνίου» and none of these. The word αἰώνιος alone is not 1b, as the record's own section 3 says of «בְּרִית עוֹלָם». The passage stays counted by 1c. The count is unchanged, and no queue line is affected (it is held by Heb.P3.C.009).
3. **Section 9: Heb 8:8-10 said to differ from Rahlfs "in three places".** It differs in more. Heb 8:8, 9 and 10 read «λέγει κύριος» where Rahlfs Jer 38:31-33 reads φησιν κυριος (so Swete, «φησὶν Κύριος»). Heb 8:8 has «καὶ ἐπὶ τὸν οἶκον Ἰούδα», and 8:9 has «κἀγὼ». Corrected and marked. The record's point, that Hebrews follows the Greek at 31:32, stands.
4. **Section 10: a source said not to be held that the library holds.** The record marked Targum Jonathan on Jer 31:31-34 "citation needed". The index lists it, downloaded at 03:23 that day, before the study began at 08:16. The Targum on Ezekiel 11 and 36 and on Jeremiah 32 entered at 08:55, after the study, and I brought them up to date under d10 rule 7. I read the Aramaic and recorded what it shows as tier-5 usage: «קַיָמָא חַדְתָּא» (Jer 31:31); «וַאֲנָא אִתְרְעֵיתִי בְהוֹן» for «בָּעַלְתִּי בָם» (31:32), a third rendering beside MT and the Greek, bearing on the matter already handed on (H-U0921-09); «לְמִדַע דַחַלְתִּי» (31:34); «לִבָּא חַד» at Jer 32:39, with the MT against the Greek «καρδίαν ἑτέραν»; and at Ezek 11:19 and 36:26-27 the fearing heart, the wicked heart "hard as stone", and «רוּחַ קוּדְשִׁי» (bearing on H6). The earlier wording is kept. No queue line is affected.
5. **U0408.H10: a Ketiv quoted without its Qere.** The hand-on quotes Jer 32:1 «בשנת הָעֲשִׂרִית לְצִדְקִיָּהוּ». «בשנת» is the Ketiv, with Qere «בַּשָּׁנָה» (d07 R5). I added the correction in the record at section 13. The hand-on itself is not changed, and the record's note serves for it. No queue line is affected.

### Left open by the text (readings added)

1. **D6. Who is addressed in Isa 59:21** (passage 3). The covenant is «בְּרִיתִי אוֹתָם», but what it gives is spoken to one "you": «רוּחִי אֲשֶׁר עָלֶיךָ וּדְבָרַי אֲשֶׁר־שַׂמְתִּי בְּפִיךָ». The "you" may be the people of 59:20, addressed as one, with its seed after it. It may be one figure with the Spirit upon him and YHWH's words in his mouth (42:1; 51:16; 61:1). Or it may be the Redeemer of 59:20. I recorded all three with their support. The count does not turn on it (the covenant is «אוֹתָם» on every reading). It bears on what Rom 11:27 leaves out when it quotes the verse.

### Other findings (dispute register)

- **rv3-d01-004.** Test 1b says that "YHWH says he will make, establish or give" the covenant, "or the people are joined to him in it". Isa 54:10, 59:21 and Rom 11:27, counted by it, have none of these. The question is whether that sentence is part of the test.
- **rv3-d01-005.** Isa 56:4-6, «וּמַחֲזִיקִים בִּבְרִיתִי» with «הַנִּלְוִים עַל־יְהוָה» and «מְקַבֵּץ נִדְחֵי יִשְׂרָאֵל», meets the words of test 1b. The study does not weigh it, although U0013's Includes list it beside the four Isaiah passages the study counts. It may instead be Sinai's covenant, kept by the sabbath, and so excluded.
- **rv3-d01-006.** Six lines whose place the study itself hands on (Isa 55:3 with D4; Matt 26:28 and Mark 14:24, H2; Luke 22:20, H3; Ezek 11:19-20 and 36:26-27, H6) are queued, not held. This is to be decided with rv3-d01-003.

### Under the later rules

Under the rules of review 2, the study would change in these ways:
- The six lines of rv3-d01-006 would be held, each naming its matter (R2-d07 rule 3). For Ezekiel 11 and 36 this follows also from R2-d07 rule 1: U0409's placement beneath U0408 is only disputed ("named here, not placed"), so the passages are linked by what their own words show, and whether words without «בְּרִית» show this concept is the open matter H6.
- The Isaiah lines on 54:10, 59:21 and 61:8 and the Romans line would stand under R2-d07 rule 5 while the widening of the Books waits on jim (H1), unless rv3-d01-004 is decided for option 2.
- R2-d07 rule 6 (events told as past as a basis for direction) does not decide H10. The dates there are headings of the words (Ezek 8:1; Jer 32:1), which d07 R2 of review 1 already counts as a basis. The study weighed them and handed the matter on.
- The containment rule (d01 rule 5, in force in review 1) changes nothing. The queued passages that show U0554 (Matt 26:28; Rom 11:27) or U0608 (the cup-words) name the covenant in their own words, which is what U0408 adds.

### Handed-on matters

H1-H10 are sound. Each quotes its passages as the edition prints them, apart from the Ketiv of H10 (correction 5), and each states its options with support and what would settle them. None is closed in the record. H1 hands on the Books, with the near passages. It should be read with U0013's Includes, which list the same Isaiah covenant texts and Isa 56:4-6 (rv3-d01-005). H2 and H3 rest on the apparatus as the library prints it. H4 and H5 carry the entry's open disagreements 3b and Heb.P3.WS.025. H6 rightly leaves U0409's placement to the council. H7 gives the wording at both ends for the links not made. H10 gives the texts' own dates without closing the direction. The analyst's report, in these notes, of two lapses in its own U0412 is for the reviewer of U0412 and is not tested here.

**Count for U0408:** corrections 5; readings added 1; register entries 3.

---

## U0870. Remembering and understanding after the glorification (ἐμνήσθησαν)

**What I read.**
- The entry (concept list 217.7.1), with the U0576 entry (217.7) and the words of d10 question 5 and d12 question 31.
- `concepts/U0870/record.md` (10 passages, B1-B7, M1, O1-O9), `notes-s-U0870.md` and `handed-on.jsonl` (H1-H9), in full. The U0576 record where it treats Luke 24:8 and the John passages (section 2b).
- The 11 queue lines of phase "concept study U0870" (john 6, luke 4, acts 1): 5 concept links and 6 held.
- In Greek, with context: John 2:13-22; 7:39; 8:27-28; 10:6; 12:12-16; 13:6-7, 18-19, 28, 31; 14:7-9, 16, 20, 25-29; 15:20; 16:1-33; 17:9; 20:1-10; Luke 9:44-45; 18:34; 22:61; 24:1-12, 25-32, 44-45; Acts 1:5; 11:15-17; Mark 14:72; Matt 26:75; 27:63; 1 John 2:20, 27. In Hebrew: Ps 69:1, 10; Zech 9:9. The SBLGNT apparatus at every verse section 9 cites, where it stands as the record gives it.
- The link records the record names, in the matrix and in `john`, `luke` and `acts/pass3/links.jsonl`.
- 2 Esdras 14:22, 40, Sir 39:6-7 and Wis 9:17 in the apocrypha branch (the branch's Swete is corrected where the digitized text has misprints, and the record quotes it as corrected).

The quotations stand in the edition, with the SBLGNT marks. Every queued span lies within its passage. Each held line names its hand-on. The study applies the rules of reviews 1 and 2, and it states them. It links the passages to the narrower concept U0870 and not a second time to U0576 (R2-d07 rule 1). It holds the passages that rest on an open reading (R2-d07 rule 3). It states the widening of the Books and hands it on for jim (R2-d07 rule 5). It keeps Mark 14:72, which the entry names but which fails T2, marked in the count and recommends the change (d08 rule 6(a)). Its outside claims are sourced from the branch or marked "citation needed" (1QpHab, the commentaries on John). No link between passages is queued, and the observations across the overlapping books draw no direction.

### Plainly wrong (corrected)

1. **Section 7: link states misreported.** The record said that the five links within John "the Pass 3 link records hold ... as completed". Three are completed records (John.14.25a>L0, John.20.8a>L0, John.14.28a>L1). John.14.25a>L1 and John.12.14a>L2 stand in John.P3.links.holds, the links that hold as they stand. The record also gave Acts.11.15a>L0 as "quotation", the matrix's kind, where the Pass 3 record corrected and retyped it "explicit citation". Corrected and marked. Each link stands either way, and no queue line is affected.

### Left open by the text (readings added)

1. **D6. What the other disciple believed at John 20:8** (passage 5). «καὶ εἶδεν καὶ ἐπίστευσεν» has no object, and «οὐδέπω γὰρ ᾔδεισαν τὴν γραφὴν» gives a reason. He may have believed that Jesus was risen, from what he saw of the cloths, or he may have believed Mary's report of 20:2, with 20:9 explaining why they did not yet believe more. The count does not turn on it, because the passage is counted on the Description's authority and is held by the merged record. I recorded both readings, with "citation needed" for commentaries.

### Other findings (dispute register)

- **rv3-d01-007.** John 16:16-23 is not weighed. It meets T1 in the disciples' words (16:18 «οὐκ οἴδαμεν τί λαλεῖ»). Whether it meets T2 turns on 16:23 «ἐμὲ οὐκ ἐρωτήσετε οὐδέν»: no more questions, because they will understand, or no requests, because they will ask the Father. The study's own search term «ἐν ἐκείνῃ τῇ ἡμέρᾳ» stands in the verse.
- **rv3-d01-008 (for the list).** Luke 24:6-8 is counted and linked to U0870. But d10 question 5 names Luke 24:8 with 18:34 and 24:45 as the Luke side on which the placement rests, and calls Luke 24:8, 45 U0870's "nearest places". The U0576 study held Luke 24:8 back to U0870. If the decision's words put the verse in U0576's Luke form, it now carries no link to the concept it belongs to.

### Handed-on matters

H1-H9 are sound. Each gives the passages with their wording, the options with support, and what would settle them. H1 and H5 are rightly marked for jim. H8 records the U0870 side of U0576.H6 without closing it. B7 (John 16:25) therefore has no line for either concept. That is not the held line that R2-d07 rule 3 speaks of, but the passage is neither counted nor set apart, and it is handed on. Which concept a held line would name is the matter itself. H9 covers Luke 24:25-27, 32 and 44-45 but not 24:6-8, which is rv3-d01-008. The analyst's report, in these notes, of a missing mark in its U0576 record (Luke 24:27) is for the reviewer of U0576. I checked it against the edition, and the edition does print «⸀διερμήνευσεν ... ⸀ἑαυτοῦ».

**Count for U0870:** corrections 1; readings added 1; register entries 2.

---

## U0559. The Scriptures of the prophets: spoken from God, written for those to whom the good news comes, and fulfilled in the Christ

**What I read.**
- The entry (concept list 222, with (a)-(i)) and the names of its contained units (U0096, U0560, U0785-U0788, U0870) and of U0777.
- `concepts/U0559/record.md` (128 passages, B1-B23, M1, O1-O10), `notes-s-U0559.md` and `handed-on.jsonl` (H1-H17), in full.
- The 105 queue lines of phase "concept study U0559" (82 concept links and 23 held) in 24 queues. I matched them against the record: each counted passage not held by a merged record has its line, and no line is without its passage.
- The nine merged records, with their passage lists: 46 passages, which agree with the record's "held".
- In Greek, at the words quoted and with context: every counted passage in Matthew, Mark, Luke, John, Romans, 1-2 Corinthians, Galatians, Hebrews, 1-2 Peter, 2 Timothy and Revelation, and in Acts where the record quotes it; the boundary passages B1-B11; and the set-apart places of O1 in Romans 9-11, 1 Corinthians and 2 Peter, with Rom 9:24-29 and 2 Pet 2:22. Rom 16:25-27 and Mark 15:28 in the SBLGNT apparatus, where the record quotes them. In Hebrew: B12-B23, with the OSHB XML for Ketiv (none).
- The Sirach prologue and 2 Esdras 14:22 in the branch; Josephus, Jewish War 6.5.4, in the library's Whiston (the quotation stands as given); and the index for Against Apion (not held, as the record says).

The quotations stand in the edition, with the SBLGNT marks. Every queued span lies within its passage. The study applies the rules of reviews 1 and 2. It keeps the merged passages that fail its test counted and marked (Mark 8:31; 13:7, 10; Luke 1:1; 1 Cor 4:6). It holds the boundary passages with lines that name their matter. It hands on the Books and the passages named by the entry that fail the test. It draws no direction between overlapping books except where the texts give one (Rom 15:26 after 1 Cor 16:1-3; Acts 1:1). The psalms are placed by heading or content, and Ps 102 is placed after Zion's ruin, as its content requires.

### Plainly wrong (corrected)

1. **John 20:9 (passage 64): counted by a test it does not meet.** The record gave "F1 (fulfilment word)". John 20:9 has «δεῖ» and no word of F1's list (πληρόω, ἀναπληρόω, ἐκπληρόω, πίμπλημι, τελέω, τελειόω). It meets F4: «τὴν γραφὴν ὅτι δεῖ αὐτὸν ἐκ νεκρῶν ἀναστῆναι». Corrected and marked. The count is unchanged. The queued line on John.20.8a gives "meets the test by F1" as its reason, so I appended a line to `john/queue.jsonl` correcting the basis. The span and the link stand.
2. **Section 1, containment: John 2:22 said not to speak of Scripture.** It does: «ἐπίστευσαν τῇ γραφῇ καὶ τῷ λόγῳ». The true ground by the study's tests (R2-d07 rule 4) is that the verse does not say what the Scripture says of him, nor that it is fulfilled. I stated that ground and kept the earlier wording. Whether the Includes' clause gives 2:22 a link here is rv3-d01-010. No queue line is affected.

### Left open by the text (readings added)

1. **D9. Heb 9:8 «τοῦτο δηλοῦντος τοῦ πνεύματος τοῦ ἁγίου»** (passage 116). The passage is counted by S1 alone. The Spirit may signify through the Scripture that ordains the tent and the yearly entry (as in 3:7; 10:15), or through the ordinance and its practice, which 9:6-7 tells in the present and 9:9 calls a «παραβολὴ». No word of writing or speaking stands in 9:6-10. I recorded both readings. The count rests on the first (rv3-d01-012).

### Other findings (dispute register)

- **rv3-d01-009 (for the list).** The Includes take in "the explicit citations of both letters" (2 Peter and 1 Corinthians). The study sets the 1 Corinthians citations apart as citations in argument (O1) and does not name 2 Pet 2:22. It hands on the like clauses for 1 Peter (H11) and Luke 23:46 (H13), but not this one.
- **rv3-d01-010.** John 2:22 and the Includes' "the disciples' remembering them after the resurrection": whether the verse is linked here or reaches U0559 only through U0870.
- **rv3-d01-011.** F2 is applied unevenly in Romans 9-11. Rom 9:25-26 is not weighed, though 1 Pet 2:10, with the same Hosea text, is counted. Rom 11:26 is set apart, though 1 Cor 15:54 is counted. Rom 11:8 is set apart, though Rom 10:16 is counted.
- **rv3-d01-012.** Heb 9:8 is counted on reading (a) of D9. The question is whether its line is held (R2-d07 rule 3).

### Handed-on matters

H1-H17 are sound. Each gives the passages with their wording, the options with support, and what would settle them. None is closed in the record. H1, H4 and H13 are rightly marked for jim. H4 and H5 keep the marked merged passages counted, as d08 rule 6(a) directs. H12 rightly holds the Old Testament witness at the bound and names U0363 and U0680. H15 and H16 carry the entry's open placements and (g). H17 joins the handed-on matters of the 1 and 2 Peter records and does not repeat them. What is not handed on is entered as rv3-d01-009. The analyst's notes leave the Luke 24:27 quotation in its U0576 record to the next council review, which is U0576's reviewer's matter. I confirmed, in my review of U0870 above, that the edition prints the marks.

**Count for U0559:** corrections 2; readings added 1; register entries 4.

---

## Count

| Study | Corrections | Readings added | Register entries |
|---|---|---|---|
| U0196 | 3 | 1 | 3 (rv3-d01-001 to -003) |
| U0675 | 1 | 0 | 0 |
| U0274 | 2 | 2 | 0 |
| U0105 | 3 | 1 | 0 |
| U0408 | 5 | 1 | 3 (rv3-d01-004 to -006) |
| U0870 | 1 | 1 | 2 (rv3-d01-007, -008) |
| U0559 | 2 | 1 | 4 (rv3-d01-009 to -012) |
| All | 17 | 7 | 12 |

Queue lines appended in this review (phase "review 3 of the concept studies"): revelation 1 (Rev.14.6a, U0196) and john 1 (John.20.8a, U0559). Each corrects the basis of an earlier line. No existing queue line was changed or deleted.
