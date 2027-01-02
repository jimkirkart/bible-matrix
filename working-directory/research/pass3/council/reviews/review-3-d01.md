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

**Count for U0196:** corrections 2; readings added 1; register entries 3.
