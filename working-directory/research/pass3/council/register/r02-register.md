# Dispute register of council member r02

The register of the matters handed on to the concept council by the analysts of Jeremiah, Ezekiel, Lamentations, 1 Kings, 2 Kings, 1 Chronicles, 2 Chronicles, Haggai, Zechariah, Esther, Malachi, Ezra, Nehemiah, James, Luke, 1 Peter, 1 John, 2 John, 3 John, Jude, Galatians and Hebrews (the books in the order of writing of the reference of facts).

## How to read this register

- Each entry is one matter. For each it gives the books and records concerned, each position with its support as the records state it, and what would settle it. A matter that a source would settle names the source and is marked "citation needed".
- Nothing is decided here. The standing council decides each matter once the list of concepts is approved.
- Record identifiers are those of each book's `pass3/handed-on.jsonl`. Where a book's identifiers carry no book prefix (2 Kings, 2 John, 3 John, and Matthew, John, Philemon and 2 Thessalonians outside this set), the book is named before the identifier.
- Where one matter is handed on by several books, the entry names every book and record. Records of books outside this set (those of members r01 and r03) are named where their own matter, read in their records, is the same; their positions are given only as far as their records state them, and the same matter may also stand in r01's or r03's register.
- Part A holds the matters of rule that many books share. Part B holds the matters of particular passages, under the first book of this set (in the order of writing) that hands each on. An entry in Part B whose question is also a rule of Part A names that entry.
- No change to a book's records follows yet from the list of concepts, which is not yet approved, so no change is queued by this register. Where a record says that a change is already queued in another book's queue, the entry says so.
- The accounting of every handed-on record of these books, with the entry it is gathered into, is in `r02-accounting.jsonl`.

---

# Part A. Matters of rule shared by many books

### R02-001. Signatures on the reference of facts

- **Books and records.** In this set: Jeremiah Jer.P3.H-15; Ezekiel Ezek.ho.1; Lamentations Lam.P3.H03; 1 Kings 1Kgs.P3.H-02; 2 Kings H-05; 1 Chronicles 1Chr.handon.1; 2 Chronicles 2Chr.P3.handed.01; Haggai Hag.ho.1; Zechariah H-Zech-01; Esther H-Esth-06; Malachi Mal.ho.1; Ezra Ezra.ho.2; Nehemiah Neh.ho.3; James H-Jas-01; Luke Luke.P3.H-12 (the entry for Luke and the canon fact, order.canon_fact); 1 Peter H-1Pet-02; 1 John H-1Jn-16; 2 John H-08; 3 John H-06 (with a correction of a quoted rendering, below); Jude H-Jude-04; Galatians Gal.P3.H017; Hebrews Heb.P3.H.002 (with a challenge to the upper bound, entry R02-243). Outside this set, the same matter is handed on by: Genesis Gen.P3.H.016; Exodus Exod.P3.H03; Job H-Job-01; Psalms Ps.P3.H02; Leviticus H-Lev-01; Numbers Num.P3.H.001; Deuteronomy Deut.ho.1; Joshua Josh.P3.handed.4; 1 Samuel 1Sam.ho.2; 2 Samuel 2Sam.ho.1; Ruth H-Ruth-01; Ecclesiastes H-Eccl-01; Song of Songs H-Song-01; Proverbs H-Prov-01; Obadiah Obad.P3.H09; Jonah Jonah.P3.H-14; Amos H-Amos-01; Hosea H-Hos-01; Micah H-Mic-01; Isaiah Isa.P3.H01; Joel H-Joel-01; Habakkuk H-Hab-01; Zephaniah H-Zeph-01; Daniel H-Dan-21; 1 Thessalonians 1Thess.P3.handed.9; 2 Thessalonians H-02; 2 Peter H-2Pet-11; 1 Corinthians 1Cor.P3.H01; 2 Corinthians 2Cor.HO15; Romans Rom.P3.handed.18; Ephesians Eph.P3.HO001; Philippians Phil.P3.H.001; Philemon H-11; Titus Titus.handon.7.
- **The matter.** Every analyst of this set verified the date of the book against the text (and several the dates of the books they overlap) and did not sign the reference of facts. Each records the same reason: the Pass 3 instructions direct an analyst who uses a fact with fewer than ten signatures to verify it and append a signature, and the book analyst's brief limited writing to the book's folder and the queues and running logs of other books. The two instructions conflicted, and each analyst followed the narrower.
- **Positions.**
  1. The verification stands recorded in the book's notes or links, and the signature waits for whoever may write in `facts/` (Jer.P3.H-15; Ezek.ho.1; 2Chr.P3.handed.01; Hag.ho.1, which gives the signature it would write: "Haggai 520 BC, Scripture basis, verified 2026-12-29 by haggai-analyst"; H-Esth-06, which gives "verified 2026-12-29, esther-analyst"; 3 John H-06, which gives "3-john-analyst, 2026-12-28").
  2. The coordinator or the project director should either sign on the analyst's behalf or say which instruction governs (Jer.P3.H-15; 2 Kings H-05; Luke.P3.H-12; Gal.P3.H017; Mal.ho.1; Ezra.ho.2; Neh.ho.3).
  3. A signature is appended only by an analyst who has verified the fact (Heb.P3.H.002, which could not verify the range of Hebrews from the text and asks for its upper bound to be reviewed).
- **Support.** Each record cites its own verification: for example Jer 36:1 and 52:31 (Jer.P3.H-15); Ezek 1:2 and 29:17 (Ezek.ho.1); 2 Kgs 25:27 (2 Kings H-05); Neh 5:14, 13:6 (Neh.ho.3); Esth 1:3, 2:16, 3:7, 9:20 (H-Esth-06); Zech 1:1, 1:7, 7:1 (H-Zech-01); Acts 1:1 and Luke 24:44 (Luke.P3.H-12).
- **What has changed since the records were written.** The Pass 3 instructions, section "Reference of facts", were amended on 2026-12-29 (commit 161da6c). They now say that the analyst writes each signature and each correction in the reference, "notwithstanding any limit that the brief sets on where else to write", and that each signature is a record with the fields date, time (UTC) and analyst, kept in the fact's own list `signatures`. The conflict that every record names is therefore resolved by the instructions as they now stand. On 2026-12-29 no fact in `order-of-writing.json` carries a signature.
- **What would settle it.** The question of rule is settled by the amended instructions. What remains is who appends the signatures that these analysts verified: the instructions give the signature to the analyst who verified, with the time of the verification, and do not provide for one agent to sign for another. The standing council (or the agent that assigns the work) should say whether each book analyst is to be recalled to sign, or whether the verification is repeated in the first round of the recursive re-reading by the analyst who reopens the book. The 3 John record also asks that the quoted English of 3 John 9 in the reference read "does not receive us" (3 John H-06, corrections 3John.P3.corr.07); that is a correction for an analyst who verifies the 3 John entry.

### R02-002. The direction of links between Old Testament books whose order of writing overlaps

- **Books and records.** In this set: Jeremiah Jer.P3.H-01 (with R02-020); Ezekiel Ezek.ho.18; 1 Kings 1Kgs.P3.H-01 (with R02-064), 1Kgs.P3.H-18; 1 Chronicles 1Chr.handon.7 (with R02-090); Haggai Hag.ho.2 (with R02-089); Malachi Mal.ho.3 (with R02-090). Outside this set, the same question of rule is handed on by: Exodus Exod.P3.H01; Job H-Job-07; Leviticus H-Lev-04; Joshua Josh.P3.handed.9; Judges Judg.P3.H06, Judg.P3.H13; 1 Samuel 1Sam.ho.1, 1Sam.ho.10; 2 Samuel 2Sam.ho.2; Ruth H-Ruth-03; Song of Songs H-Song-02; Ecclesiastes H-Eccl-05; Proverbs H-Prov-04; Obadiah Obad.P3.H01, Obad.P3.H03; Hosea H-Hos-09; Micah H-Mic-08; Isaiah Isa.P3.H02; Joel H-Joel-02, H-Joel-03, H-Joel-04; Habakkuk H-Hab-07, H-Hab-08; Nahum Nah.P3.handed.2; Psalms Ps.P3.H05, Ps.P3.H20-H22 (see R02-018).
- **The matter.** The reference of facts gives many Old Testament books ranges that overlap. Its rule leaves the direction of a link between overlapping books to the analyst, "from the texts themselves (for example where one names or quotes the other) and recorded with its basis" (order-of-writing.md, "The rule"). Where the texts do not show which takes up the other, the analysts did not agree on what to record.
- **Positions.**
  1. Remove the link and keep the shared wording as an observation, claiming no direction (Jer.P3.H-01: "I removed the links from Jeremiah to them and kept the shared wording as observations"; Ezek.ho.18; 1Kgs.P3.H-18, Proverbs and 1 Kgs 5:12).
  2. Keep the relation as a link or parallel held "without direction", with the wording at both ends (1Chr.handon.7; Ezra.ho.1; Neh.ho.1; Mal.ho.2; Isa.P3.H02; Ps.P3.H20). 1Chr.handon.6 asks for "a link kind for related texts whose order is not decided".
  3. Follow the order of writing in every case, by the date of the book's writing and not of the events it narrates; where the far book is earlier in writing, the link may stand even though its events come later (1Kgs.P3.H-01).
  4. Fix a direction where the text shows one, even within an overlap: Chronicles ends in the middle of the decree that Ezra completes (2Chr.P3.handed.04, R02-097); Zech 1:1 dates Zechariah after Hag 1:1 (Hag.ho.11, R02-112); 1 Chr 3:19-24 runs Zerubbabel's line past 520 BC (Hag.ho.2, R02-089).
- **Support.** The rule of the reference; Jer 2:5 / 2 Kgs 17:15 and Jer 33:17 / 1 Kgs 2:4 (Jer.P3.H-01); the sour-grapes proverb quoted by both Ezek 18:2 and Jer 31:29 as a common saying (Ezek.ho.18); Jonah 4:8 / 1 Kgs 19:4 and Mic 1:2 / 1 Kgs 22:28 (1Kgs.P3.H-01).
- **What would settle it.** A ruling of the standing council (or of the link families, to whom several records address it) on how a relation between overlapping books is recorded when the texts do not show its direction: as a removed link and an observation, as a link of a stated kind "without direction", or otherwise; and whether the time of writing governs where the events narrated are earlier (see also R02-004). A narrower date in the reference of facts would settle particular pairs (Jer.P3.H-01, for the completion of Kings).

### R02-003. The direction of links between New Testament books whose order of writing overlaps

- **Books and records.** In this set: James H-Jas-02, H-Jas-04, H-Jas-12; Luke Luke.P3.H-01 (Luke 21:34-36 and 1 Thess 5:1-3; the Gospel parallels are R02-019); 1 Peter H-1Pet-03; Galatians Gal.P3.H010; Hebrews Heb.P3.H.018. Outside this set, the same matter is handed on by: 1 Thessalonians 1Thess.P3.handed.10; 2 Corinthians 2Cor.HO1; Romans Rom.P3.handed.10; Ephesians Eph.P3.HO002; Philippians Phil.P3.H.003, Phil.P3.H.004; Colossians Col.ho.1; Philemon H-02; Acts Acts.P3.H-14; 1 Timothy 1Tim.ho.1; 2 Timothy 2Tim.P3.H03, 2Tim.P3.H09; Titus Titus.handon.1; 1 Corinthians 1Cor.P3.H02 (with R02-169).
- **The matter.** The reference of facts makes almost every New Testament letter overlap the others (James AD 30-62; 1 Peter AD 30-68; Galatians AD 49-57; Hebrews AD 49-68, and so on). Several pairs share wording that is "more than either letter takes from the Old Testament" (H-Jas-02), and none names or quotes the other.
- **Positions.**
  1. Record each place as a shared sequence and link each letter to the Old Testament text it takes up, not to each other (H-Jas-02; H-Jas-04, links "held, not listed as holding").
  2. Hold the relation without direction, or as a shared source such as common apostolic instruction (H-1Pet-03).
  3. Hold the relations as observations, not links, and leave the incoming records to their own analysts (Heb.P3.H.018, for Col 2:17 / Heb 10:1 and Jas 2:25 / Heb 11:31; H-Jas-12, for 2 Tim 4:8 / Jas 1:12, which is judged not a link on its wording).
  4. Do not use direction as the ground of any removal where the reference gives no order; remove only where the relation is held at the other end, is queued there, or is the one author's expression (Gal.P3.H010).
- **Support.** The shared change of κύριος to ὁ θεός in Prov 3:34 at Jas 4:6 and 1 Pet 5:5, followed in both by humbling and resisting the devil (H-Jas-02; H-1Pet-03); Jas 5:20 and 1 Pet 4:8 καλύψει / καλύπτει πλῆθος ἁμαρτιῶν (Prov 10:12); Rom 9:33 and 1 Pet 2:6-8 with the same joined stone texts (H-1Pet-03); Rom 5:3-4 / Jas 1:3-4 and Rom 2:13 / Jas 1:22-25 (H-Jas-04). H-1Pet-03 notes: "A shared change is evidence of a relation but not of its direction."
- **What would settle it.** A ruling of the standing council on how links between texts of overlapping date are recorded (a relation without direction, or a shared source), and on which kind of relation it names (H-Jas-02; H-1Pet-03); or a narrower order of writing in the reference of facts, which Gal.P3.H010 asks for the letters of Paul "with its sources" (see also R02-236).

### R02-004. Whether a link points by the time the words were spoken or by the time the book was written

- **Books and records.** In this set: Lamentations Lam.P3.H09; 2 Chronicles 2Chr.P3.handed.02; Haggai Hag.ho.2 (with R02-089); 1 Kings 1Kgs.P3.H-01 (in part); James H-Jas-05; 1 Peter H-1Pet-04; 1 John H-1Jn-01; 2 John H-02. Outside this set: 1 Thessalonians 1Thess.P3.handed.6; 2 Thessalonians H-01; Mark Mark.P3.H-03; Matthew H-18 (and H-02, which it names).
- **The matter.** A later book may report words as spoken earlier: an oracle (2 Kgs 21:10-13, spoken under Manasseh), a speech set in an earlier reign (Azariah, Jehoshaphat and Hezekiah in Chronicles), or a saying of Jesus that a Gospel records and a letter, possibly written before that Gospel, takes up. Whether a link follows the time of writing of each book or the time of the words is not settled.
- **Positions.**
  1. The date of writing of the book governs every link from it, including speeches it sets in an earlier time: the speeches in Chronicles are the author's, written after the prophets whose words they share, and the speakers are not said to quote them (2Chr.P3.handed.02); one book has one date of writing, so a link from 1 Chr 28:20 points to Hag 2:4 (Hag.ho.2); the order of writing, not the order of events, governs (1Kgs.P3.H-01).
  2. A link may stand to an oracle that an overlapping later book reports as spoken earlier: Lam 2:8 is linked to 2 Kgs 21:13 because Lamentations presents the line stretched over Jerusalem as the word YHWH purposed (Lam.P3.H09).
  3. A letter that takes up words of Jesus as heard "from the beginning" points to the Gospel's record of those words, with the direction resting on the time of the spoken word; this does not fix the order of writing of the books (H-1Jn-01; 2 John H-02, with the John analyst's reading John.P3.reading.26).
  4. The relation of a letter to a saying of Jesus may be to the saying, not from one writing to the other, and is held without direction (H-1Pet-04, 1 Pet 3:14; 4:13-14 / Matt 5:10-12); only where the wording is close enough to show one saying is there a relation at all (H-Jas-05, Jas 5:12 / Matt 5:34-37 alone).
- **Support.** 2 Chr 15:7 / Jer 31:16; 2 Chr 20:20 / Isa 7:9; 2 Chr 29:8 / Jer 29:18 (2Chr.P3.handed.02); 2 Kgs 21:10-13 «וְנָטִיתִי עַל־יְרוּשָׁלִַם אֵת קָו שֹׁמְרוֹן» and Lam 2:8 «נָטָה קָו» (Lam.P3.H09); 1 John 2:7, 2:24, 3:11, 4:21 and 2 John 4-6 «ἠκούσατε ἀπ’ ἀρχῆς», «οὐχ ὡς ἐντολὴν καινήν» beside John 13:34 «ἐντολὴν καινὴν δίδωμι ὑμῖν» (H-1Jn-01; 2 John H-02).
- **What would settle it.** A ruling of the standing council: whether a link points by the date of writing of each book in every case, or may rest on the time of words that the later book itself presents as spoken earlier; and, for the New Testament, whether a letter is linked to the passage of a Gospel that records a saying, to the saying as an event, or not at all (H-Jas-05). 2Chr.P3.handed.02 adds: citation needed, a study of the speeches in Chronicles, not in the library.

### R02-005. Links held at an earlier book that point to a later book

- **Books and records.** In this set: 2 Kings H-03; 1 Chronicles 1Chr.handon.13; Zechariah H-Zech-14; Esther H-Esth-03; Nehemiah Neh.ho.2; 1 Kings 1Kgs.P3.H-01 (inbound links from Jonah, Micah and Isaiah, not queued). Outside this set: Ruth H-Ruth-06; Joshua Josh.P3.handed.17; 2 Timothy 2Tim.P3.H08; Titus Titus.handon.6.
- **The matter.** Some books read earlier hold links that point from the earlier text to a later book, against the rule that a link points from the later text to the earlier: Isaiah, Amos, Deuteronomy, Ezekiel, Hosea, Jonah, Leviticus and Joel into 2 Kings (2 Kings H-03); Job 2:1 into 1 Chr 21:1 (1Chr.handon.13); Isa 62:10-11 into Zech 9:9, recorded as "repetition" (H-Zech-14); Dan 6:6 and 6:15 into Esther (H-Esth-03); Lev 25:39, Deut 28:45, 29:1, Dan 9:3, 9:11, 9:15 into Nehemiah, and a false link from Obad 1:19 (Neh.ho.2). The later book's analyst may not write in the earlier book's folder, and the queue is written only on later books.
- **Positions.**
  1. Where the relation holds, make it at the later book as an outbound link; the inbound records are the earlier analysts' to remove (2 Kings H-03; Neh.ho.2; H-Zech-14).
  2. Remove the links and record an observation of a shared custom, or, if kept, reverse them with an argument from the wording (H-Esth-03, for the unalterable law of Media and Persia, Dan 6:9, 13, 16 and Esth 1:19; 8:8).
  3. Make no link at the later end where the shared words stand in different roles, and hand the earlier link on (1Chr.handon.13: «וַתְּסִיתֵנִי בוֹ» Job 2:3 / «וַיָּסֶת אֶת־דָּוִיד» 1 Chr 21:1).
  4. Do not queue the inbound links at all, because they run against the order of writing (1Kgs.P3.H-01).
- **Support.** The rule of the Pass 3 instructions ("A link points in the order of writing, from the later text to the earlier") and of the reference of facts.
- **What would settle it.** The analysts of the earlier books removing or reversing their records, or a ruling that inbound links against the order of writing are kept only as the earlier book's notes (2 Kings H-03); the standing council may direct the change to be queued for the recursive re-reading, in which any agent may write to the queue of any book (Pass 3 instructions, phase 7).

### R02-006. Restatement by the same author, a refrain or a fixed formula: textual link or expression

- **Books and records.** In this set: 2 Kings H-08; Galatians Gal.P3.H011; 2 John H-03; 3 John H-01; Jude H-Jude-09 (with R02-222). Outside this set: Philemon H-01; Philippians Phil.P3.H.006; Romans Rom.P3.handed.11; 1 Corinthians 1Cor.P3.H03, 1Cor.P3.H04; 2 Corinthians 2Cor.HO2; 1 Thessalonians 1Thess.P3.handed.11; 2 Thessalonians H-03, H-08; Colossians Col.ho.7.
- **The matter.** The same author uses the same wording in two letters (Gal 5:9 / 1 Cor 5:6; Gal 6:15 / 2 Cor 5:17; Gal 2:16 / Rom 3:20; the elder's prescript, report of joy and close in 2 and 3 John); a narrator repeats a refrain (the high places in 2 Kings); a prophetic formula recurs («הִנְנִי מֵבִיא רָעָה»); a doxology shares a formula (2 Pet 3:18 / Jude 24-25). Whether such wording makes a textual link or is recorded only as an expression, joined by the lexicon's "same expression", is not settled.
- **Positions.**
  1. Not a textual link: neither text takes up the other, and the readers of one letter had not read the other; the wording is recorded as an expression with all its places (Gal.P3.H011; 2 John H-03; 3 John H-01; 2 Kings H-08, "unless the later text takes up a particular earlier instance").
  2. A teaching restated, as distinct from a formula, is kept as a link (3 John H-01, for 3 John 11 / 1 John 3:6-10).
  3. Distinctive restatements by the same author are kept as links of the kind "restatement by the same author" (the Romans analyst, Rom.3.19a>L1, Rom.4.1a>L1, Rom.6.5a>L0, Rom.10.4a>L1, recorded beside Gal.P3.H011).
- **Support.** The specification of meaning: "Sharing a sense does not make a textual link between two passages"; the Pass 3 instructions: a link's justification "states what the later author means by taking up the earlier words", and no link is typed "formula".
- **What would settle it.** A ruling of the link families or the standing council for the whole matrix, so that the letters of John and of Paul are treated alike (3 John H-01), on the kind "restatement by the same author" (Gal.P3.H011).

### R02-007. The names of the kinds of link

- **Books and records.** In this set: Zechariah H-Zech-13; Malachi Mal.ho.11. Outside this set: Ruth H-Ruth-08; Acts Acts.P3.H-16; Obadiah Obad.P3.H13 (and the particular disputes of kind in R02-142 and R02-192).
- **The matter.** The instructions ask each link to name its kind "in the plainest words" and leave the reconciling of names to the link families and the standing council. The matrix uses names such as "callback", "allusion", "repetition", "quotation", "parallel account" and "structural", which the analysts used differently.
- **Positions.**
  1. Use "repetition" only within one book; between books call wording taken word for word without a formula an "unmarked quotation", a taken-up phrase or scene an "allusion", and use "back-reference" where the text names the former prophets or a known event; "parallel account" only where two texts report one event (H-Zech-13).
  2. Name each kind in a short description of what is taken up and how ("the law of the hired man's wage taken up"), without a fixed list (Mal.ho.11).
- **Support.** Pass 3 instructions, "Links": "Each link names its kind in the plainest words for what the later text does with the earlier. The link family analysts reconcile those names across the matrix, so that one kind of relation carries one name, and hand any name they cannot agree to the standing council."
- **What would settle it.** The link families' reconciled list of kinds, and the standing council's decision on any name they cannot agree.

### R02-008. Two later texts that take up the same earlier text, or share one form of it

- **Books and records.** Hebrews Heb.P3.H.019, Heb.P3.H.011.
- **The matter.** Rev 3:19 and Heb 12:5-6 both take up Prov 3:11-12 (Heb.P3.H.019). Heb 10:30 and Rom 12:19 both cite Deut 32:35 in the same form, «Ἐμοὶ ἐκδίκησις, ἐγὼ ἀνταποδώσω», which is not the form of Rahlfs and is nearer the Hebrew (Heb.P3.H.011).
- **Positions.**
  1. Each later text is linked to its source and not to the other, unless the wording shows that one takes up the other (Heb.P3.H.019).
  2. A shared form of the cited text shows a shared form of the text, not that one letter takes up the other; no link is made between Hebrews and Romans (Heb.P3.H.011).
- **Support.** Rev 3:19; Heb 12:5-6; Prov 3:11-12 LXX; Heb 10:30; Rom 12:19; Deut 32:35 LXX and MT.
- **What would settle it.** The link families' convention for "parallel use of a common source" (Heb.P3.H.019); for the form of Deut 32:35, evidence of Greek revisions of Deuteronomy or of the Targum: citation needed (Heb.P3.H.011).

### R02-009. The base text where the Greek, Qumran or other witnesses differ from the Masoretic Text

- **Books and records.** Jeremiah Jer.P3.H-08, Jer.P3.H-09 (R02-028), Jer.P3.H-12 (R02-029); 1 Kings 1Kgs.P3.H-07 (R02-066); 1 Chronicles 1Chr.handon.8 (R02-091); 2 Chronicles 2Chr.P3.handed.07 (R02-099); Haggai Hag.ho.7 (R02-108). The particular readings are entered in Part B; this entry holds the question of rule they share.
- **The matter.** The fixed edition of the Old Testament is the Westminster Leningrad Codex. Where the Greek of Rahlfs or a Qumran text has a shorter or different text, the analysts read the Hebrew and recorded the Greek, but three questions of rule are handed on: whether a link may rest on words that the Greek lacks; how a difference is weighed where the New Testament agrees with the Greek; and what base text is read where the Masoretic Text conflicts with itself.
- **Positions.**
  1. The Hebrew is read, as the instructions direct, and the Greek is recorded, with no claim on which represents the earlier edition (Jer.P3.H-08; Hag.ho.7; 1Kgs.P3.H-07).
  2. A link from words the Greek lacks should be marked as resting on the Hebrew alone (Hag.ho.7, for Hag 2:5a).
  3. The Hebrew governs as tier 1; where the Greek agrees with Ezra, Haggai and Matthew against it (Zerubbabel's father, 1 Chr 3:19), the difference is recorded, not harmonised (1Chr.handon.8).
  4. Where the Masoretic Text conflicts with itself (2 Chr 22:2 against 21:20), the project must decide the base text (2Chr.P3.handed.07).
- **Support.** The specification of meaning (the fixed edition); the source hierarchy, tier 1 (the Hebrew, Aramaic and Greek text "as established by textual criticism (Masoretic Text, Dead Sea Scrolls, Septuagint ...)"), which itself names more than one witness.
- **What would settle it.** A rule of the council for editions (Jer.P3.H-08, H-09, H-12), with the material evidence: the Qumran fragments of Jeremiah 4QJer b and d (citation needed: DJD 15); the apparatus of BHS or BHQ (citation needed); for Kings and Chronicles a critical apparatus (citation needed). None is in the library.

### R02-010. New Testament readings where the edition's text is disputed

- **Books and records.** Hebrews Heb.P3.H.004 (R02-245); Luke Luke.P3.H-11 (R02-177); Jude H-Jude-01, H-Jude-08, H-Jude-12 (R02-221, R02-226, R02-227); 1 John H-1Jn-19 (R02-209); Galatians Gal.P3.H015 (R02-239). The particular readings are entered in Part B; this entry holds the question of rule.
- **The matter.** The fixed edition of the New Testament is the SBLGNT. Where it marks a variant, brackets words or prints a reading that other editions do not (Jude 5 «Ἰησοῦς»; Heb 2:9 «χωρὶς θεοῦ»; Luke 22:19b-20, 22:43-44, 23:34a, 24:12, 24:51b, 24:52a), the analysts read the edition and marked the findings that rest on the disputed words. The SBLGNT apparatus is not in the library.
- **Positions.**
  1. Read the edition and mark every finding that rests on disputed words; do not decide the Greek of the brackets (Luke.P3.H-11; H-Jude-01; H-Jude-08).
  2. Quote only the undisputed words, and leave the verse out of a concept that would rest on the disputed word (Heb.P3.H.004, which left Heb 2:9 out of the concept "the grace of God").
  3. State the claim and synopsis conditionally where they rest on a disputed reading (H-Jude-01 asks for this decision).
- **Support.** The specification of meaning (the fixed edition); the variant marks of the SBLGNT as printed in the prepared texts.
- **What would settle it.** The project's policy on readings where the fixed edition is disputed (Heb.P3.H.004), and a reading of the apparatus (SBLGNT, NA28 and the early witnesses) by whoever is responsible for the text of the matrix: citation needed, not in the library.

### R02-011. Citations whose source no extant text gives

- **Books and records.** 1 Kings 1Kgs.P3.H-17, 1Kgs.P3.H-04; Luke Luke.P3.H-13; James H-Jas-07 (in part; R02-155), H-Jas-21. Related matters outside this set, each with its own source: Leviticus H-Lev-02 (10:3); Deuteronomy Deut.ho.20 (17:16); 1 Samuel 1Sam.ho.8 (2:30); Ephesians Eph.P3.HO010 (5:14); 1 Corinthians 1Cor.P3.H14 (2:9); John H-03 (7:38); 1 Timothy 1Tim.ho.17 (4:1).
- **The matter.** A text introduces words as spoken by God or as written, and no extant text of Scripture has them in that form: "YHWH said that he would dwell in thick darkness" (1 Kgs 8:12); "you did well that it was in your heart" cited as YHWH's word to David (1 Kgs 8:18, repeated at 2 Chr 6:8), which 2 Sam 7 does not record; "the Wisdom of God said" (Luke 11:49); "the scripture says" (Jas 4:5); "and he was called the friend of God" after the citation of Gen 15:6 (Jas 2:23).
- **Positions.**
  1. Record the citation formula and leave the source open (1Kgs.P3.H-17: no passage of the Torah has YHWH saying these words; עֲרָפֶל is where God is at Sinai, Exod 20:21; Deut 4:11; 5:22; the Greek places the words after 8:53 and ends them "is it not written in the book of the song?", a book not extant).
  2. Treat the word as known otherwise and not as a correction of the earlier account (1Kgs.P3.H-04, 1 Kgs 8:18).
  3. Remove the link to the nearest text and supply no source (Luke.P3.H-13, which removed the link to 2 Chr 36:15-16).
  4. Leave undecided whether the words after the formula are part of what "the scripture" says (H-Jas-21: Isa 41:8 and 2 Chr 20:7 give Abraham the title in Hebrew, אַבְרָהָם אֹהֲבִי, and the Greek of both lacks φίλος).
- **Support.** 1 Kgs 8:12 «יְהוָה אָמַר לִשְׁכֹּן בָּעֲרָפֶל»; 1 Kgs 8:18 «הֱטִיבֹתָ כִּי הָיָה עִם־לְבָבֶךָ»; Luke 11:49 «ἡ σοφία τοῦ θεοῦ εἶπεν»; Jas 4:5 «ἡ γραφὴ λέγει»; Jas 2:23 «καὶ φίλος θεοῦ ἐκλήθη».
- **What would settle it.** A ruling of the council on how the matrix records a citation formula that cites no extant text (1Kgs.P3.H-17); the 2 Samuel and 2 Chronicles analysts on whether the formula of 1 Kgs 8:18 cites 2 Sam 7 (1Kgs.P3.H-04); the concept study of wisdom and the usage of writings of the period (Luke.P3.H-13); for Jas 2:23 a study of the title in the Greek and Hebrew texts and writings of the period: citation needed (H-Jas-21).

### R02-012. Labels for speakers, unnamed authors, authorial plurals and the form of a book

- **Books and records.** In this set: 3 John H-07; Hebrews Heb.P3.H.001, Heb.P3.H.017, Heb.P3.H.024. Outside this set: Philippians Phil.P3.H.012; Numbers Num.P3.H.015.
- **The matter.** The matrix assigns each passage a speaker class and each book a form. The analysts found labels that say more than the text: the class "apostle" for the author of Hebrews, who is unnamed and received the message "from those who heard" (Heb 2:3); the same for "the elder" of 3 John, whom the text does not name; "his companions" supplied for the plural of Heb 13:18; and a form field for Hebrews, which calls itself "the word of exhortation" (13:22) and has a letter's close but no opening address.
- **Positions.**
  1. The speaker should be "the author of Hebrews"; the class label for such an author is a question of the project's labels (Heb.P3.H.001).
  2. The speaker type should not assert apostleship for the elder; tradition names John, and the identification was disputed in antiquity (3 John H-07).
  3. The authorial plural may be epistolary or include companions; 13:19 moves to the singular (Heb.P3.H.024).
  4. The form field should state what the text says of itself and no more (Heb.P3.H.017).
- **Support.** Heb 2:3; 13:18-25; 3 John 1; 2 John 1.
- **What would settle it.** A convention of the standing council for speaker classes of unnamed writers and non-Israelite seers (with Phil.P3.H.012 and Num.P3.H.015), for authorial plurals, and for the form field.

### R02-013. Defects in the prepared texts and in the word index

- **Books and records.** Esther H-Esth-07; Jude H-Jude-10. Outside this set: Ecclesiastes H-Eccl-02.
- **The matter.** The compact texts made by `tools/pass3_prep.py` add English with no original under it: at Esth 3:7 the English ends "and it fell the lot on thirteen day of month two ten that is month of Adar", which the Hebrew lacks, and the Pass 2 synopsis may have taken "the lot fell" from it (H-Esth-07); at Eccl 9:2 the English supplies "and to the evil", which the WLC lacks (H-Eccl-02). In the word index, εἰδότας (Jude 5) is filed under ὁράω, splitting one word (οἶδα) and producing the gloss "have seen" at Jude 10 (H-Jude-10).
- **Positions.** One position in each record: the prepared data is in error at these places and may be in error wherever a gloss source has words that the edition lacks.
- **Support.** The comparison of the Hebrew and English lines at Esth 3:7 and Eccl 9:2; the forms and context of Jude 5 and 10.
- **What would settle it.** Whoever maintains `tools/pass3_prep.py`: check the gloss source at these places and wherever the gloss count exceeds the word count, and rerun; whoever keeps the word index: check the lemma data (H-Jude-10). Any record that rests on the defective gloss is then reread (Esth.P3.corr.1, corr.2).

### R02-014. Sources named but not held in the library

- **Books and records.** 1 Kings 1Kgs.P3.H-25; Esther H-Esth-11. (Every other "citation needed" of these books is entered with its own matter.)
- **The matter.** The analysts name sources that would bear on their records and that the library does not hold: the Ugaritic Baal cycle (KTU 1.1-1.6) and the divine council in the Ugaritic texts beside 1 Kgs 22:19; נִיר as "dominion" rather than "lamp" (11:36; 15:4); the derivation of גִּלּוּלִים; the meaning of קָדֵשׁ (14:24; 15:12; 22:47); the proposed emendation of עֶלְיוֹן in 9:8; Josephus and rabbinic traditions on 1 Kings 13 and 17 (1Kgs.P3.H-25); the Babylonian Talmud, Megillah 7a (H-Esth-11).
- **Positions.** No claim is made either way at these places (1Kgs.P3.H-25); the reading of Megillah in Esth.P3.reading.10 is marked "citation needed" and not relied on (H-Esth-11). The library holds Whiston's English Josephus, which was not used for a claim.
- **What would settle it.** Adding the named sources to the library and reading them (citation needed for each), under the rule on web sources.

### R02-015. How the matrix records a New Testament quotation of a non-canonical writing

- **Books and records.** Jude H-Jude-11 (and, for Jude 9, R02-120 and R02-223).
- **The matter.** Jude 14-15 quotes words found in 1 Enoch 1:9 and calls them Enoch's prophecy; Jude 9 tells of Michael and the body of Moses, a tradition the early writers connect with the Assumption of Moses. The rules forbid linking a pseudepigraphon as Scripture, so the analyst recorded the quotation only in outside_reading fields and linked the words to Deut 33:2, which lies behind them. The matrix has no field that says plainly that a New Testament text quotes a non-canonical writing.
- **Positions.** One position: a field for quotations of non-canonical writings is needed, kept separate from links, so that a reader does not miss "the plainest fact about verses 14-15" (H-Jude-11).
- **Support.** Charles 1912 (the Greek of 1 En 1:9, App. I, pp. 274-275); Charles 1897 for the fragments of the Assumption of Moses (Origen, De Principiis 3.2.1; Clement, Adumbrationes; Didymus), as the record cites them.
- **What would settle it.** A decision of the project on such a field. The brief's section "Writings of the same cultures and periods" says that where one of these writings retells or explains Scripture it is an outside reading, and that a passage of them "is never linked to Scripture as a passage of Scripture is"; it does not provide for the reverse case, where Scripture quotes them.

### R02-016. Matthew 27:9 names Jeremiah for words nearest to Zechariah 11:12-13

- **Books and records.** Jeremiah Jer.P3.H-16; Zechariah H-Zech-06; Matthew H-09.
- **The matter.** Matt 27:9-10 introduces the thirty pieces of silver and the potter's field with «τότε ἐπληρώθη τὸ ῥηθὲν διὰ Ἰερεμίου τοῦ προφήτου». The thirty silver, the price set and the casting to the potter are Zech 11:12-13; the potter, the buying of a field and the valley that becomes a burial place are Jeremiah's (18-19; 32:6-15; 19:6, 11).
- **Positions.**
  1. Matthew may join the two under the name of the greater prophet; both are recorded and neither chosen (Jer.P3.H-16; Matthew H-09).
  2. Matthew's attribution is recorded and not harmonised (H-Zech-06).
- **Support.** Zech 11:13 «הַשְׁלִיכֵהוּ אֶל־הַיּוֹצֵר», «שְׁלֹשִׁים הַכֶּסֶף»; Jer 32:9 «וָאֶקְנֶה אֶת־הַשָּׂדֶה»; Jer 19:11 «וּבְתֹפֶת יִקְבְּרוּ»; Matt 27:9.
- **What would settle it.** The Matthew analyst's reading of the composite citation; a decision of the council on how a link records a citation that joins two books under one name (H-Zech-06), or the link family of composite citations across the New Testament, compare Mark 1:2-3 (Matthew H-09; Mark Mark.P3.H-15 is the same question at Mark 1:2-3).

### R02-017. "Zechariah son of Barachiah" (Matthew 23:35)

- **Books and records.** 2 Chronicles 2Chr.P3.handed.06; Zechariah H-Zech-07; Matthew H-10.
- **The matter.** Matt 23:35 names the last man killed «Ζαχαρίου υἱοῦ Βαραχίου», "between the sanctuary and the altar". 2 Chr 24:20-22 tells of Zechariah son of Jehoiada, stoned in the court of the house of YHWH, whose blood is to be required. Zech 1:1 names the prophet Zechariah son of Berechiah. Luke 11:51 has no patronymic.
- **Positions.**
  1. The place, the killing in the house and the requiring of blood point to Zechariah son of Jehoiada; Matthew's patronymic is that of the prophet; not settled (2Chr.P3.handed.06; Matthew H-10, which adds that 2 Chronicles is the last murder in the order of the Hebrew canon).
  2. The difference is recorded and the two men are not identified (H-Zech-07).
- **Support.** 2 Chr 24:20 «זְכַרְיָה בֶּן־יְהוֹיָדָע הַכֹּהֵן»; Zech 1:1 «זְכַרְיָה בֶּן־בֶּרֶכְיָה»; Matt 23:35; Luke 11:51.
- **What would settle it.** The textual evidence of Matthew and its early readers: citation needed (2Chr.P3.handed.06); the referent study of the persons named Zechariah, with the order of the Hebrew canon (Matthew H-10); the council's handling of a conflict between two books, recorded and not harmonised (H-Zech-07).

### R02-018. The order of writing of individual psalms

- **Books and records.** In this set: Jeremiah Jer.P3.H-14; Ezekiel Ezek.ho.18 (Ps 106:23, 26-27; Ps 1:3); Lamentations Lam.P3.H02; 1 Chronicles 1Chr.handon.5; 2 Chronicles 2Chr.P3.handed.13; Zechariah H-Zech-04, H-Zech-05; Malachi Mal.ho.2; Ezra Ezra.ho.1 (Pss 106, 107). Outside this set: Psalms Ps.P3.H19, Ps.P3.H20, Ps.P3.H21, Ps.P3.H22 (and Ps.P3.H03 on the Asaph headings); Isaiah Isa.P3.H02; Amos H-Amos-02, H-Amos-03; Jonah Jonah.P3.H-02.
- **The matter.** The reference of facts gives Psalms "1446 BC to open", overlapping every later Old Testament book. Many psalms that share wording with the books of this set have no heading, or a heading that does not fix a date. Every analyst kept these relations as observations or as links without direction.
- **Positions.**
  1. A psalm headed "of David" is earlier, and the link to it stands (Jer.P3.H-14, Jer 20:10 / Ps 31:14; Isa.P3.H02, psalms headed for David or Solomon).
  2. A psalm that speaks of the fall or the exile cannot be dated before it: Ps 79:1 (Jer.P3.H-14; Ps.P3.H21); Ps 89:39-52, Ps 102 and Ps 106 (Lam.P3.H02); Ps 106:47 and 107:2-3 (Ezra.ho.1); 106:47 "is a prayer of the scattered" (Ps.P3.H19).
  3. For 1 Chr 16:8-36, 1 Chronicles is later (16:35-36), and for Ps 132 it is later on the evidence of 2 Chr 6:41-42; for Ps 89:34 and the heading of Ps 60 no direction is asserted (1Chr.handon.5). The Chronicler's setting of the song at the bringing of the ark is a witness to the date of the psalms but does not prove they were composed then (Ps.P3.H19).
  4. Untitled psalms (1, 33, 47, 66, 113, 115, 135) and the YHWH-reigns psalms are kept as observations or links without direction (Jer.P3.H-14; Lam.P3.H02; H-Zech-04; H-Zech-05; Mal.ho.2; Ps.P3.H20; Ps.P3.H22).
- **Support.** Jer 17:8 / Ps 1:3; Jer 10:25 / Ps 79:6; Lam 2:7 / Ps 89:40 (נאר, only here); Lam 5:19 / Ps 102:13; Zech 13:9 / Ps 66:10; Zech 14:9 / Ps 47:8; Mal 1:11 / Ps 113:3, each as the records give the wording.
- **What would settle it.** A decision in the reference of facts on the order of writing of the untitled psalms and of Ps 79 (Jer.P3.H-14), or a psalm-by-psalm dating (Ps.P3.H22); a council rule for the Psalms, whose span overlaps every later Old Testament book (1Chr.handon.5); the Psalms analyst's reading of each psalm named.

### R02-019. Parallel accounts among the Gospels

- **Books and records.** Luke Luke.P3.H-01 (the Gospel parallels). Outside this set: Matthew H-01; Mark Mark.P3.H-01, Mark.P3.H-02; John H-16; Acts Acts.P3.H-16 (the kind "parallel account"); 2 Corinthians 2Cor.HO3.
- **The matter.** Luke holds 323 links to Matthew, Mark and John recorded as parallel accounts (Matthew holds 354). The reference of facts makes the four Gospels overlap, and the wording of the parallels does not show which takes up the other. Whether a parallel account of the same event is a link at all, and in which direction, is not settled.
- **Positions.** Hold each as a parallel account with the wording at both ends and no direction (Luke.P3.H-01). (The positions of the Matthew, Mark and John analysts are in their own records and in r03's register.)
- **Support.** The texts at both ends, checked in SBLGNT; the reference of facts.
- **What would settle it.** A ruling of the standing council or the link families on how parallel accounts between overlapping books are directed and whether they are links; or a narrower dating in the reference of facts (Luke.P3.H-01).

---

# Part B. Matters of particular passages

## Jeremiah

### R02-020. Jeremiah 2:5 and 2 Kings 17:15, which share «וַיֵּלְכוּ אַחֲרֵי הַהֶבֶל וַיֶּהְבָּלוּ»

- **Books and records.** Jeremiah Jer.P3.H-01; 2 Kings H-01. Rule: R02-002.
- **The matter.** The two verses share a clause word for word, and Jer 33:17 shares the promise of 1 Kgs 2:4 («לֹא־יִכָּרֵת לְדָוִד אִישׁ יֹשֵׁב עַל־כִּסֵּא» / «לֹא־יִכָּרֵת לְךָ אִישׁ מֵעַל כִּסֵּא יִשְׂרָאֵל»). The reference of facts gives Jeremiah "605 BC to open" and 1-2 Kings 561-538 BC, so the books overlap. A Pass 2 note called Jer 2:5 the later text.
- **Positions.**
  1. No claim of which draws on which; the links were removed and the wording kept as observations. The shared wording may come from a common Deuteronomic idiom (Jer.P3.H-01).
  2. No link made: Jer 2 is undated, and 2 Kgs 17:13 attributes the warnings to all YHWH's prophets, so neither text shows which is earlier (2 Kings H-01).
- **Support.** Jer 2:5; 2 Kgs 17:15; Jer 33:17; 1 Kgs 2:4 (WLC, checked against the compact texts).
- **What would settle it.** A ruling on the order of Jer 2 and 2 Kgs 17 from the reference of facts, a firmer date for the completion of Kings, or a reading by either analyst that finds ground in the text (Jer.P3.H-01; 2 Kings H-01).

### R02-021. Jeremiah 52 and 39:1-10 beside 2 Kings 24:18-25:30

- **Books and records.** Jeremiah Jer.P3.H-11; 2 Kings H-02. Rule: R02-002.
- **The matter.** The two accounts of the fall of Jerusalem are nearly identical in wording and differ in places: the day of the burning, the tenth of the fifth month (Jer 52:12) against the seventh (2 Kgs 25:8); the day of Jehoiachin's release, the twenty-fifth (Jer 52:31) against the twenty-seventh (2 Kgs 25:27); the three deportations counted only in Jer 52:28-30; Gedaliah only in 2 Kgs 25:22-26, where Jeremiah has the full account in chapters 40-41. Both run past 561 BC.
- **Positions.**
  1. The differences are recorded and not harmonised; both books were written in the same years, so no claim is made of which draws on which (Jer.P3.H-11).
  2. No link made. Jer 51:64 marks Jer 52 as outside Jeremiah's words («עַד־הֵנָּה דִּבְרֵי יִרְמְיָהוּ»); the differences are recorded (2 Kings H-02).
- **Support.** Jer 52:12 «בֶּעָשׂוֹר לַחֹדֶשׁ» / 2 Kgs 25:8 «בְּשִׁבְעָה לַחֹדֶשׁ»; Jer 52:31 «בְּעֶשְׂרִים וַחֲמִשָּׁה לַחֹדֶשׁ» / 2 Kgs 25:27 «בְּעֶשְׂרִים וְשִׁבְעָה לַחֹדֶשׁ».
- **What would settle it.** A decision for the matrix on how two parallel accounts of the same events in overlapping books are linked when neither text shows dependence (2 Kings H-02; Jer.P3.H-11).

### R02-022. Coniah "childless" (Jeremiah 22:30), his sons, his release, and the line of David

- **Books and records.** Jeremiah Jer.P3.H-02 (word-senses ws.06, עֲרִירִי); 2 Kings H-09 (2Kgs.25.27a; readings, the ending).
- **The matter.** Jer 22:30 orders Coniah written «עֲרִירִי», "for no man of his seed will prosper sitting on David's throne". 1 Chr 3:17-18 lists his sons, Matt 1:12 traces the line through Jechoniah to Salathiel, and 2 Kgs 25:27-30 (with Jer 52:31-34) ends with him released and honoured above the kings with him.
- **Positions.**
  1. In 22:30 עֲרִירִי is defined by the clause that follows: he is childless as to the throne, not without sons. Matthew traces the line through him, and Jeremiah does not deny that line. The book does not say how the curse bears on a son of David who reigns (Jer.P3.H-02).
  2. 2 Kings says nothing of his sons. Whether the release is a sign of hope for David's line (2 Kgs 8:19; 2 Sam 7) is not said in the text; recorded, not harmonised (2 Kings H-09).
- **Support.** Jer 22:30 «כִּתְבוּ אֶת־הָאִישׁ הַזֶּה עֲרִירִי», «כִּי לֹא יִצְלַח מִזַּרְעוֹ אִישׁ יֹשֵׁב עַל־כִּסֵּא דָוִד»; Matt 1:12 «Ἰεχονίας ἐγέννησεν τὸν Σαλαθιήλ»; 2 Kgs 25:27-30.
- **What would settle it.** The council's judgement on the concept "the house of David", with Matthew's analyst, and whether the genealogy of Luke 3:31 through Nathan bears on it (Jer.P3.H-02); the concept council reading the ending of Kings with later Scripture kept apart from what the first hearers could see (2 Kings H-09). See also R02-110 (Hag 2:23 and Jer 22:24).

### R02-023. The burial of Jehoiakim

- **Books and records.** Jeremiah Jer.P3.H-03 (Jer.22.18a, Jer.36.30a).
- **The matter.** Jeremiah says that Jehoiakim will be buried with the burial of a donkey (22:19) and that his corpse will be cast out (36:30); 2 Kgs 24:6 says that he "slept with his fathers".
- **Positions.** The two accounts are set side by side and not harmonised. "Slept with his fathers" need not include a burial; unlike 2 Kgs 21:18 and 23:30, 2 Kgs 24:6 records no burial; Jeremiah's word records what YHWH said would happen (Jer.P3.H-03).
- **Support.** Jer 22:19 «קְבוּרַת חֲמוֹר יִקָּבֵר»; Jer 36:30 «וְנִבְלָתוֹ תִּהְיֶה מֻשְׁלֶכֶת לַחֹרֶב בַּיּוֹם»; 2 Kgs 24:6 «וַיִּשְׁכַּב יְהוֹיָקִים עִם־אֲבֹתָיו».
- **What would settle it.** The 2 Kings analyst's reading of the formula; the Greek of 2 Chr 36:8, to be read from the library (citation needed: Rahlfs, 2 Paralipomenon 36:8; the CCAT text is in the library and the reading has not been made).

### R02-024. Zedekiah "you shall die in peace" (Jeremiah 34:5)

- **Books and records.** Jeremiah Jer.P3.H-04 (Jer.34.4a, Jer.52.8a).
- **The matter.** Jer 34:4-5 promises Zedekiah that he will not die by the sword and will be mourned with burnings like the kings before him; Jer 52:11 records that he was blinded and imprisoned until the day of his death.
- **Positions.** Two readings, neither chosen (Jer.P3.H-04): (1) "in peace" means a death not by the sword, with honours at burial; (2) it is a conditional promise, tied to surrender (38:17-18), that was forfeited; 34:4 opens with "only hear the word of YHWH", which may mark a condition.
- **Support.** Jer 34:4 «לֹא תָמוּת בֶּחָרֶב»; 34:5 «בְּשָׁלוֹם תָּמוּת»; 52:11 «וַיִּתְּנֵהוּ בבית־הַפְּקֻדֹּת עַד־יוֹם מוֹתוֹ».
- **What would settle it.** The council's judgement on whether a prophetic promise to a king is conditional, compared with Jer 38:17-18 and 18:7-10.

### R02-025. "A female shall surround a man" (Jeremiah 31:22)

- **Books and records.** Jeremiah Jer.P3.H-05 (readings; Jer.31.21a).
- **The matter.** The sense of «נְקֵבָה תְּסוֹבֵב גָּבֶר», which the verse calls a new thing YHWH creates in the land.
- **Positions.** No sense is chosen (Jer.P3.H-05): (1) a reversal, Israel, the "virgin" of 31:21, embraces or returns to YHWH; (2) a protective encircling. The Christian reading of a virgin conceiving is an outside reading that goes beyond what the words state. The Greek reads differently (38:22 LXX, «ἐν σωτηρίᾳ περιελεύσονται ἄνθρωποι»).
- **Support.** Jer 31:22 «כִּי־בָרָא יְהוָה חֲדָשָׁה בָּאָרֶץ נְקֵבָה תְּסוֹבֵב גָּבֶר».
- **What would settle it.** A word study of סבב with a personal object, and the judgement of the council.

### R02-026. "I did not speak to your fathers ... concerning burnt offering and sacrifice" (Jeremiah 7:22)

- **Books and records.** Jeremiah Jer.P3.H-06 (readings; Exodus, Leviticus).
- **The matter.** Jer 7:22-23 says that on the day of the exodus YHWH did not command burnt offering and sacrifice, "but this word I commanded them: obey my voice", beside the sacrificial law of Exodus and Leviticus.
- **Positions.** The text ranks the two with "not ... but" (כִּי אִם); it may mean "not first" or "not at all"; both readings are recorded and the statement is not smoothed over (Jer.P3.H-06).
- **Support.** Jer 7:22 «כִּי לֹא־דִבַּרְתִּי אֶת־אֲבוֹתֵיכֶם וְלֹא צִוִּיתִים בְּיוֹם הוציא אוֹתָם»; 7:23 «כִּי אִם־אֶת־הַדָּבָר הַזֶּה צִוִּיתִי אוֹתָם לֵאמֹר שִׁמְעוּ בְקוֹלִי»; 1 Sam 15:22 sets the same priority.
- **What would settle it.** The council's concept of sacrifice and obedience, read with Exod 19:5-6, Exod 20-24 and 1 Sam 15:22.

### R02-027. The Levitical priests who will never lack a man (Jeremiah 33:18) and the change of priesthood (Hebrews 7:12)

- **Books and records.** Jeremiah Jer.P3.H-07 (Jer.33.17a; Hebrews). Related: the text of Jer 33:14-26, which the Greek lacks (R02-028).
- **The matter.** Jeremiah states the promise to the Levitical priests in the same form as the promise to David and joins the two covenants (33:21). Hebrews applies Jer 31:31-34 to the new covenant and says the priesthood is changed.
- **Positions.** Both are recorded; Jeremiah does not show how the Levitical promise is kept (Jer.P3.H-07).
- **Support.** Jer 33:18 «וְלַכֹּהֲנִים הַלְוִיִּם לֹא־יִכָּרֵת אִישׁ מִלְּפָנָי»; 33:21 «גַּם־בְּרִיתִי תֻפַר אֶת־דָּוִד עַבְדִּי»; Heb 7:12 «μετατιθεμένης γὰρ τῆς ἱερωσύνης».
- **What would settle it.** The council's judgement across Jeremiah, Hebrews and Ezekiel 44, on the concept of the covenant with David and with the Levites.

### R02-028. The two forms of the book of Jeremiah: the passages the Greek lacks, and the place of the oracles against the nations

- **Books and records.** Jeremiah Jer.P3.H-08, Jer.P3.H-09 (readings; structure; library: CCAT Rahlfs lxxmorph 52.Jer1.mlxx, 53.Jer2.mlxx). Rule: R02-009.
- **The matter.** The Greek lacks Jer 33:14-26 and other passages (29:16-20 among them): the Rahlfs text passes from 33:13 to 34:1 (Hebrew numbering) with nothing between. The oracles against the nations stand in chapters 46-51 in the Masoretic Text and after 25:13 in the Greek, in another order.
- **Positions.** The Hebrew is read and its order followed, and the Greek's lack is recorded, with no claim on which represents the earlier edition (Jer.P3.H-08). Jer 25:13 ("all that is written in this book, which Jeremiah prophesied against all the nations") is read in the Hebrew as pointing ahead to 46-51; in the Greek it is the heading of the oracles that follow it (Jer.P3.H-09).
- **Support.** Jer 33:14 «הִנֵּה יָמִים בָּאִים נְאֻם־יְהוָה וַהֲקִמֹתִי אֶת־הַדָּבָר הַטּוֹב»; Jer 25:13 «אֵת כָּל־הַכָּתוּב בַּסֵּפֶר הַזֶּה אֲשֶׁר־נִבָּא יִרְמְיָהוּ עַל־כָּל־הַגּוֹיִם».
- **What would settle it.** Material evidence from the Qumran fragments of Jeremiah (4QJer b, d; citation needed: DJD 15, not in the library), and the council's rule for editions (R02-009).

### R02-029. The heading of Jeremiah 27:1, "at the beginning of the reign of Jehoiakim"

- **Books and records.** Jeremiah Jer.P3.H-12 (readings; Jer.27.1a). Rule: R02-009.
- **The matter.** The heading names Jehoiakim, while the chapter is addressed to Zedekiah (27:3, 12, 20) and 28:1 dates "that year" to the beginning of Zedekiah's reign. The Greek lacks 27:1, and 26:1 has the same heading word for word.
- **Positions.** The plain sense of the text is given and the discrepancy recorded; no emendation is made (Jer.P3.H-12).
- **Support.** Jer 27:1 «בְּרֵאשִׁית מַמְלֶכֶת יְהוֹיָקִם»; 27:3 «... אֶל־צִדְקִיָּהוּ»; 28:1 «וַיְהִי בַּשָּׁנָה הַהִיא בְּרֵאשִׁית מַמְלֶכֶת צִדְקִיָּה». The Syriac and some manuscripts read Zedekiah (citation needed: BHS apparatus).
- **What would settle it.** The council's rule for editions, with the apparatus of BHS or BHQ (citation needed; not in the library).

### R02-030. The source of "let him who boasts boast in the Lord" (1 Corinthians 1:31; 2 Corinthians 10:17)

- **Books and records.** Jeremiah Jer.P3.H-10 (links, Jer.9.22a; 1 and 2 Corinthians; 1 Sam 2:10 in the Greek).
- **The matter.** Paul's "as it is written" may point to Jer 9:22-23 or to the Greek of 1 Sam 2:10, which carries an expanded text from Jeremiah (the wise man, the mighty man and the rich man, and the boast in knowing the Lord).
- **Positions.** Either way the words are Jeremiah's, so the link to Jer 9:23 holds (Jer.P3.H-10).
- **Support.** Jer 9:23 «כִּי אִם־בְּזֹאת יִתְהַלֵּל הַמִּתְהַלֵּל הַשְׂכֵּל וְיָדֹעַ אוֹתִי»; 1 Cor 1:31 «Ὁ καυχώμενος ἐν κυρίῳ καυχάσθω».
- **What would settle it.** The 1 Corinthians analyst's judgement, after reading the Greek of 1 Sam 2:10 from the library (the CCAT text is held).

### R02-031. Jeremiah's release: from the court of the guard (39:14) and from among the captives at Ramah (40:1-6)

- **Books and records.** Jeremiah Jer.P3.H-13 (Jer.39.11a, Jer.40.1a, Jer.40.4a).
- **The matter.** 39:14 has Jeremiah taken from the court of the guard and committed to Gedaliah; 40:1 has him released at Ramah, "bound in chains" among the exiles.
- **Positions.** Both are recorded; they may be two stages, released in Jerusalem, then caught up in the march and freed again at Ramah; the text does not say how they fit (Jer.P3.H-13).
- **Support.** Jer 39:14 «וַיִּקְחוּ אֶת־יִרְמְיָהוּ מֵחֲצַר הַמַּטָּרָה»; 40:1 «בְּקַחְתּוֹ אֹתוֹ וְהוּא־אָסוּר בָּאזִקִּים».
- **What would settle it.** Council judgement; no evidence outside the text is known to the analyst.

### R02-032. The speaker of Jeremiah 4:19-21 ("my bowels, my bowels")

- **Books and records.** Jeremiah Jer.P3.H-17 (Jer.4.19a; structure, the prophet's laments).
- **The matter.** Whether the anguish of 4:19-21 is the prophet's or the personified city's.
- **Positions.** (1) The prophet's own, speaking with the city's voice in 4:20, "my tents" (the Pass 3 analyst); (2) left open between the prophet and the city (the Pass 2 analyst). Both are kept (Jer.P3.H-17).
- **Support.** Jer 4:19 «מֵעַי מֵעַי», "I hear the sound of the trumpet"; 4:20 «פִּתְאֹם שֻׁדְּדוּ אֹהָלַי».
- **What would settle it.** The council's concept of the prophet's laments (4:19-21; 8:18-23; 10:19-21).

### R02-033. Who drink the cup "whose judgement was not to drink" (Jeremiah 49:12), and the addressees of Obadiah 16

- **Books and records.** Jeremiah Jer.P3.H-18 (Jer.49.12a, Jer.25.27a); Obadiah Obad.P3.H02.
- **The matter.** Obad 1:16 «שְׁתִיתֶם» may be addressed to Edom with the invaders or to Judah. Jer 49:12 says that those whose judgement was not to drink the cup shall surely drink it, and asks Edom whether it will go unpunished.
- **Positions.**
  1. By Jer 25:29 the first to drink are Jerusalem and Judah, the city called by YHWH's name; 49:12 applies the same reasoning to Edom, so in Jeremiah the ones who drank first are Judah. This supports reading Obad 1:16 of Judah but does not settle Obadiah's wording (Jer.P3.H-18).
  2. Undecided. Reading Judah has the better support from later Scripture (Jer 49:12; Lam 4:21-22; compare Isa 51:17-23) and from the figurative drinking of the nations in the same verse; reading Edom keeps the addressee of 1:2-15 and has the Targum (Obad.P3.H02).
- **Support.** Jer 49:12 «הִנֵּה אֲשֶׁר־אֵין מִשְׁפָּטָם לִשְׁתּוֹת הַכּוֹס שָׁתוֹ יִשְׁתּוּ»; Jer 25:29 «כִּי הִנֵּה בָעִיר אֲשֶׁר נִקְרָא־שְׁמִי עָלֶיהָ אָנֹכִי מֵחֵל לְהָרַע».
- **What would settle it.** The Obadiah analyst's reading and the council's judgement; the concept study of the cup (Obad.P3.H02).

## Ezekiel

### R02-034. "The thirtieth year" (Ezekiel 1:1)

- **Books and records.** Ezekiel Ezek.ho.2 (notes on 1:1; structure Ezek.str.6).
- **The matter.** The book's other dates count from Jehoiachin's exile, and 1:2 equates the thirtieth year with the fifth of that exile. The text does not say what the thirty years count from.
- **Positions.** Undecided: the prophet's age, or another era; no claim is made (Ezek.ho.2).
- **Support.** Ezek 1:1 «בִּשְׁלֹשִׁים שָׁנָה»; 1:2 «הִיא הַשָּׁנָה הַחֲמִישִׁית לְגָלוּת הַמֶּלֶךְ יוֹיָכִין».
- **What would settle it.** Evidence of an era counted from 623/622 BC, or a decision that the number is the priest's age (citation needed: a study of the date).

### R02-035. Ezekiel 5:7 against 11:12: did Jerusalem act by the judgements of the nations?

- **Books and records.** Ezekiel Ezek.ho.3 (links Ezek.11.5b>L1).
- **The matter.** The two verses say the opposite in the same words, with and without «לֹא».
- **Positions.** Both are recorded and not harmonised. A possible reading, which the text does not state: 5:7 says Israel did not even keep the standard of the nations, and 11:12 that it took the nations' ways instead of YHWH's (Ezek.ho.3).
- **Support.** 5:7 «וּכְמִשְׁפְּטֵי הַגּוֹיִם אֲשֶׁר סְבִיבוֹתֵיכֶם לֹא עֲשִׂיתֶם»; 11:12 «וּכְמִשְׁפְּטֵי הַגּוֹיִם אֲשֶׁר סְבִיבוֹתֵיכֶם עֲשִׂיתֶם». Some Hebrew manuscripts and the Syriac lack «לֹא» at 5:7 (citation needed).
- **What would settle it.** An apparatus of 5:7 (citation needed), and the council's reading.

### R02-036. The identity of «דנאל» (Ezekiel 14:14, 20; 28:3)

- **Books and records.** Ezekiel Ezek.ho.4 (referents Ezek.ref.5; word-senses Ezek.ws.5); Daniel H-Dan-17.
- **The matter.** Ezekiel names Daniel with Noah and Job, in the spelling without yod, and calls the king of Tyre "wiser than Daniel".
- **Positions.**
  1. Undecided. He is named with figures of the ancient world; Jub 4:20 knows an antediluvian Danel (English only in the library); the book of Daniel spells its hero «דָּנִיֵּאל», a younger contemporary of Ezekiel. The sense of 14:14 does not depend on the identity (Ezek.ho.4).
  2. Not decided. Ezek 28:3, "no hidden thing is hidden from you", fits Daniel's book, but the words differ from Dan 4:6 (H-Dan-17).
- **Support.** Ezek 14:14, 20; 28:3; Dan 1:6; Jub 4:20; the Ugaritic Aqhat text (citation needed).
- **What would settle it.** An edition of the Ugaritic text in the library (citation needed), the authorship record's handling of the spelling, and the council's judgement.

### R02-037. "Statutes that were not good" (Ezekiel 20:25-26)

- **Books and records.** Ezekiel Ezek.ho.5 (synopses Ezek.20.25a; links Ezek.20.25a>L0).
- **The matter.** YHWH says he gave Israel statutes that were not good and judgements by which they could not live, and defiled them in their gifts when they made every firstborn pass through.
- **Positions.** Read as judicial: YHWH gave over a people who rejected his life-giving statutes (20:11, 13, 21) to statutes by which they could not live. This is a reading; the text does not say whether these statutes are the nations' customs, a misreading of Exod 13:12 / 22:28, or something else (Ezek.ho.5).
- **Support.** 20:11 «אֲשֶׁר יַעֲשֶׂה אוֹתָם הָאָדָם וָחַי בָּהֶם» against 20:25 «וּמִשְׁפָּטִים לֹא יִחְיוּ בָּהֶם»; 20:26 «בְּהַעֲבִיר כָּל־פֶּטֶר רָחַם»; Exod 13:12 «וְהַעֲבַרְתָּ כָל־פֶּטֶר־רֶחֶם לַיהוָה».
- **What would settle it.** The council's study of the concept of judicial hardening (Ps 81:13; Rom 1:24-28).

### R02-038. The righteous and the wicked cut off (Ezekiel 21:8-9), beside chapters 9 and 18

- **Books and records.** Ezekiel Ezek.ho.6 (synopses Ezek.21.6a; concept "each one's own way").
- **The matter.** 21:8-9 says YHWH will cut off from the land the righteous and the wicked; chapter 9 marks those who grieve and spares them; chapter 18 judges each by his own way.
- **Positions.** The three are recorded without harmonising: 21:8-9 speaks of the sword on the land as a whole, chapter 18 of who lives and who dies before YHWH, chapter 9 of those marked. Rahlfs 21:8 reads «ἄδικον καὶ ἄνομον», which removes the tension (Ezek.ho.6).
- **Support.** 21:8 «וְהִכְרַתִּי מִמֵּךְ צַדִּיק וְרָשָׁע»; 9:4-6; 18:20.
- **What would settle it.** The council's study of the concept of corporate and individual judgement.

### R02-039. Ezekiel 21:32 «עַד־בֹּא אֲשֶׁר־לוֹ הַמִּשְׁפָּט» and Genesis 49:10 «עַד כִּי־יָבֹא שִׁילֹה»

- **Books and records.** Ezekiel Ezek.ho.7 (readings, Gen 49:10 with 21:32); Genesis Gen.P3.H.005.
- **The matter.** Whether Ezek 21:32 takes up Gen 49:10, and so whether it bears on the sense of «שִׁילֹה».
- **Positions.**
  1. 21:32 takes up Gen 49:10, reading שילה as «שֶׁלּוֹ» ("whose it is"), with «לוֹ ... וּנְתַתִּיו». The link is probable, not clear, because the sense of «שִׁילֹה» is itself disputed (Ezek.ho.7).
  2. Undecided among a name or title, "he to whom it belongs", the place Shiloh, and "tribute to him"; the Greek and Ezek 21:32 support "he to whom it belongs"; every reading but the place gives a person who receives the obedience of the peoples (Gen.P3.H.005).
- **Support.** Gen 49:10 (WLC «שִׁילוֹ»); Ezek 21:32; Rahlfs Gen 49:10 «ἕως ἂν ἔλθῃ τὰ ἀποκείμενα αὐτῷ».
- **What would settle it.** The word study of שילה; the council's decision whether Ezek 21:32 is a link (it would be queued on Ezekiel) and how far the reading may be carried into the concept of the coming king (Gen.P3.H.005).

### R02-040. Ezekiel 28:12-19: who is addressed, the readings of 28:14 and 28:16, and the stones of 28:13

- **Books and records.** Ezekiel Ezek.ho.8 (titles Ezek.tit.12; word-senses Ezek.ws.4; links Ezek.L.new.21; readings). Related, a different text: Isaiah Isa.P3.H08 (the later reading of הֵילֵל in Isa 14:12 as Satan).
- **The matter.** In the Masoretic Text the king of Tyre is the cherub («אַתְּ־כְּרוּב»); in Rahlfs he is set with the cherub, and in 28:16 the cherub drives him out. The Greek of 28:13 lists twelve stones, as on the breastpiece (Exod 28:17-20); the Masoretic Text lists nine.
- **Positions.** The text and the readings are recorded and none adopted. The reading that the passage describes Satan is an outside reading (later writers and apologetics); Heiser reads it of a divine being in the council (citation needed: not in the library) (Ezek.ho.8).
- **Support.** 28:14 «אַתְּ־כְּרוּב מִמְשַׁח הַסּוֹכֵךְ»; 28:16 «וָאַבֶּדְךָ כְּרוּב הַסֹּכֵךְ»; Rahlfs 28:13-16 «μετὰ τοῦ χερουβ», «ἤγαγέν σε τὸ χερουβ».
- **What would settle it.** The council's study of the concept of the fall in pride, with the Christian writers to AD 300 on 28:12-19 (citation needed).

### R02-041. Tyre never rebuilt (Ezekiel 26:14) and no wages from Tyre (29:18)

- **Books and records.** Ezekiel Ezek.ho.9 (synopses Ezek.26.7a, Ezek.29.17a).
- **The matter.** 26:12-14 foretells the plunder of Tyre and that it will not be rebuilt; 29:17-20, the latest date in the book, records that Nebuchadrezzar's army received no wages from Tyre.
- **Positions.** Recorded, not harmonised: the prophet records that the siege did not yield what 26:12 foretold, and the text itself joins the two oracles. The many nations of 26:3, like waves of the sea, are the agent of the final ruin beyond Nebuchadrezzar (26:7-11) (Ezek.ho.9).
- **Support.** 26:3-5, 12, 14; 29:18 «וְשָׂכָר לֹא־הָיָה לוֹ וּלְחֵילוֹ מִצֹּר».
- **What would settle it.** The council's study of the concept of prophecy and its fulfilment; the history of Tyre (citation needed).

### R02-042. «רֹאשׁ» in Ezekiel 38:2-3; 39:1: chief, or the people Rosh

- **Books and records.** Ezekiel Ezek.ho.10 (word-senses Ezek.ws.6; corrections Ezek.corr.2).
- **Positions.** Read "chief", because the text names Meshech and Tubal elsewhere (27:13; 32:26) and never Rosh, and the Hebrew uses «רֹאשׁ» for a chief; Rahlfs reads a name (Ezek.ho.10). The question stays open.
- **Support.** 38:2 «נְשִׂיא רֹאשׁ מֶשֶׁךְ וְתֻבָל»; Rahlfs «ἄρχοντα Ρως».
- **What would settle it.** A study of the Masoretic accentuation of 38:2 (citation needed).

### R02-043. The prophets of Ezekiel 38:17

- **Books and records.** Ezekiel Ezek.ho.11 (synopses Ezek.38.17a). Related: Numbers Num.P3.H.016 (Rahlfs Num 24:7, "Gog" for "Agag"); Joel H-Joel-06 (the northerner of Joel 2:20).
- **The matter.** YHWH asks whether Gog is the one of whom he spoke by his servants the prophets of Israel, who prophesied in those days for years. No earlier prophet names Gog.
- **Positions.** Undecided. Possible texts are the foe from the north (Jer 4-6), Joel 2:20 «הַצְּפוֹנִי», Isa 66, and Num 24:7 in Rahlfs («Γωγ»); no link is made (Ezek.ho.11).
- **Support.** 38:17 «בְּיַד עֲבָדַי נְבִיאֵי יִשְׂרָאֵל הַנִּבְּאִים בַּיָּמִים הָהֵם שָׁנִים».
- **What would settle it.** The link family analysts' study of the foe from the north.

### R02-044. «פִּגְרֵי מַלְכֵיהֶם» (Ezekiel 43:7, 9): corpses or memorial stones

- **Books and records.** Ezekiel Ezek.ho.12 (synopses Ezek.43.6a).
- **Positions.** Undecided. «פֶּגֶר» is a corpse in Ezekiel (6:5) and Lev 26:30; a sense of memorial offering or stela has been proposed (citation needed). The text joins the word to «בָּמוֹתָם» (43:7), which some read «בְּמוֹתָם», "in their death" (Ezek.ho.12).
- **Support.** 43:7 «וּבְפִגְרֵי מַלְכֵיהֶם בָּמוֹתָם»; 43:9; Lev 26:30.
- **What would settle it.** A lexicon (citation needed), and the word study.

### R02-045. The house of Ezekiel 40-48: a plan to be built, or a vision of YHWH's dwelling

- **Books and records.** Ezekiel Ezek.ho.13 (synopses Ezek.S5, Ezek.43.10a; structure Ezek.str.13).
- **The matter.** The text calls it a vision («בְּמַרְאוֹת אֱלֹהִים», 40:2); it commands that the plan be shown so that Israel be ashamed and keep its statutes (43:10-11); it gives no command to build the house.
- **Positions.** Both features are recorded. Its relation to the second temple, to Rev 21-22 and to John 2:21 is left to the council (Ezek.ho.13).
- **Support.** 40:2; 43:10-11 «וְיִשְׁמְרוּ אֶת־כָּל־צוּרָתוֹ ... וְעָשׂוּ אוֹתָם»; Rev 21:22.
- **What would settle it.** The council's study of the concept of YHWH's dwelling.

### R02-046. The prince of Ezekiel 44-46 and David of 34:23-24 and 37:24-25

- **Books and records.** Ezekiel Ezek.ho.14 (word-senses Ezek.ws.15; titles Ezek.tit.6, Ezek.tit.8).
- **Positions.** Undecided. The prince of 44-46 offers a sin offering for himself (45:22), has sons (46:16) and is warned against oppression (45:8-9; 46:18); the text does not name him David. David is called «נָשִׂיא» and «מֶלֶךְ» in 37:24-25 (Ezek.ho.14).
- **Support.** 34:24; 37:24-25; 44:3; 45:22; 46:16-18.
- **What would settle it.** The council's study of the concept of the Davidic ruler.

### R02-047. The differences between Ezekiel 40-48 and the Torah

- **Books and records.** Ezekiel Ezek.ho.15 (links Ezek.46.4a>L*, Ezek.46.13a>L0, L1, Ezek.44.22a>*; synopses Ezek.S5.2).
- **The matter.** The new-moon offering differs from Num 28:11; the daily offering is one lamb in the morning only, against two in Exod 29:38 and Num 28:3-4; priests may marry only virgins or a priest's widow (44:22), a rule Lev 21:7, 14 gives only for the high priest; the altar has steps (43:17), against Exod 20:26; there is no high priest, no ark and no Day of Atonement, and the sanctuary is purified in the first and seventh months (45:18-20).
- **Positions.** Recorded, not harmonised (Ezek.ho.15).
- **Support.** 43:17 «וּמַעֲלֹתֵהוּ פְּנוֹת קָדִים»; Exod 20:26 «וְלֹא־תַעֲלֶה בְמַעֲלֹת עַל־מִזְבְּחִי»; 46:6; Num 28:11; 46:13; Num 28:4; 44:22; Lev 21:14.
- **What would settle it.** The council's study of the law of the house; the rabbinic discussion (b. Shabbat 13b, citation needed) is a later reading.

### R02-048. The land without Transjordan (Ezekiel 47:15-20) and the new order of the tribes (48)

- **Books and records.** Ezekiel Ezek.ho.16 (links Ezek.47.15a>L0).
- **The matter.** The eastern border is the Jordan, so Reuben, Gad and half Manasseh receive land west of it; the tribes lie in equal strips; Judah is north of the holy portion and Benjamin south; the sons of the handmaids lie at the extremes. The text gives no reasons.
- **Positions.** Recorded (Ezek.ho.16).
- **Support.** 47:18 «וְאֵת הַיַּרְדֵּן ... מִגְּבוּל עַל־הַיָּם הַקַּדְמוֹנִי»; 47:14 «אִישׁ כְּאָחִיו»; 48:1-29.
- **What would settle it.** The council.

### R02-049. Ezekiel 43:5 and 44:4 word for word with 1 Kings 8:10-11, and the other relations with Kings

- **Books and records.** Ezekiel Ezek.ho.17 (links Ezek.10.1a>L1, Ezek.44.4a>L2, Ezek.43.1a>L6, Ezek.41.1a>L0-L1, Ezek.14.9a>L0). Related: R02-082 (1 Kgs 22:19-23 and Ezek 14:9).
- **The matter.** The reference of facts places Kings (561-538 BC) after Ezekiel (593-571 BC), so no link to Kings stands on Ezekiel; yet Ezek 44:4 agrees word for word with 1 Kgs 8:11.
- **Positions.** Kings may be quoting a temple source that Ezekiel also knew; the texts do not show the direction. The 1 Kgs 6 dimensions and the enticing spirit of 1 Kgs 22 are observations; the 2 Kgs 25 relations were queued on 2 Kings (Ezek.ho.17).
- **Support.** Ezek 44:4 «וְהִנֵּה מָלֵא כְבוֹד־יְהוָה אֶת־בֵּית יְהוָה»; 1 Kgs 8:11 «כִּי־מָלֵא כְבוֹד־יְהוָה אֶת־בֵּית יְהוָה»; Ezek 14:9 «פִּתֵּיתִי»; 1 Kgs 22:20-22.
- **What would settle it.** The link family analysts' judgement on sources shared by an earlier and a later book.

### R02-050. Ezekiel 16:50 «כַּאֲשֶׁר רָאִיתִי» and 39:26 «וְנָשׂוּ אֶת־כְּלִמָּתָם»

- **Books and records.** Ezekiel Ezek.ho.19 (notes on 16:50; 39:26).
- **Positions.** At 16:50 WLC and Rahlfs read "as I saw" («καθὼς εἶδον»); a reading "as you saw" is reported in some manuscripts (citation needed). At 39:26 «וְנָשׂוּ» is read as "they will bear" (נשא) or "they will forget" (נשה); the analyst reads "bear", with 16:54 and 36:7 (Ezek.ho.19).
- **Support.** 16:50; 39:26; 16:54 «לְמַעַן תִּשְׂאִי כְלִמָּתֵךְ».
- **What would settle it.** An apparatus of both verses (citation needed).

### R02-051. "The face of the cherub" (Ezekiel 10:14) where 1:10 has the face of the ox

- **Books and records.** Ezekiel Ezek.ho.20 (links Ezek.10.9a>L1).
- **Positions.** Recorded, not resolved: 10:15, 20 identify the cherubim with the living creatures; 10:14 names the first face "the face of the cherub", where 1:10 has «פְּנֵי־שׁוֹר»; Rahlfs lacks 10:14 (Ezek.ho.20).
- **Support.** 10:14; 1:10; 10:22 «וּדְמוּת פְּנֵיהֶם הֵמָּה הַפָּנִים אֲשֶׁר רָאִיתִי עַל־נְהַר־כְּבָר».
- **What would settle it.** The council.

### R02-052. The opened mouth of Ezekiel 29:21 (571 BC) against 24:27 and 33:22 (585 BC)

- **Books and records.** Ezekiel Ezek.ho.21 (word-senses Ezek.ws.9; structure Ezek.str.4).
- **Positions.** Recorded. The dumbness ended when the fugitive came (33:22); 29:21 promises «פִּתְחוֹן־פֶּה» again when Israel's horn sprouts. The phrase may mean boldness to speak, vindicated by the fulfilment, rather than an end of dumbness; the text does not say (Ezek.ho.21).
- **Support.** 24:27; 29:21; 33:22.
- **What would settle it.** The council.

### R02-053. Whose sword is addressed in Ezekiel 21:33-37

- **Books and records.** Ezekiel Ezek.ho.22 (corrections Ezek.corr.5).
- **Positions.** Undecided: the sword of Babylon, told to return to its sheath and be judged in its own land, or the sword of Ammon, told it will not prevail (Ezek.ho.22).
- **Support.** 21:35 «הָשַׁב אֶל־תַּעְרָהּ בִּמְקוֹם אֲשֶׁר־נִבְרֵאת».
- **What would settle it.** The council.

## Lamentations

### R02-054. The direction of the links between Lamentations and Isaiah, above all Isaiah 40-66

- **Books and records.** Lamentations Lam.P3.H01 (links Lam.1.1a>L0, Lam.1.8a>L0, Lam.3.25b>L0, Lam.3.46b>L1, Lam.4.13a>L1, L2, Lam.5.19a>L1, Lam.5.21a>L2, Lam.P3.L.a04, Lam.P3.L.a09; readings Lam.P3.RD08, RD13, RD14, RD15). The same question of the dates resting on Isaiah 40-66, from another book: Zephaniah H-Zeph-02.
- **The matter.** The reference of facts sets Isaiah at 740-681 BC, on the testimony of Isa 1:1, and the links are recorded from Lamentations to Isaiah. Several shared phrases are asked in Lamentations and answered in Isaiah.
- **Positions.**
  1. The links follow the reference. The wording does not by itself show which text takes up the other: Zion forgotten and forsaken, the cup taken from Zion, "who will comfort you?", the widow who sits, fit Isaiah answering Lamentations as well as Lamentations echoing Isaiah (Lam.P3.H01).
  2. Following the reference, Isaiah precedes Zephaniah; the reference itself records that critical scholarship dates Isa 40-55 and 56-66 after the exile, under which five links would reverse; the wording does not decide direction (Zeph 2:15 and Isa 47:8 are identical) (H-Zeph-02).
- **Support.** Isa 49:14 / Lam 5:20; Isa 51:19, 22 / Lam 2:13; 4:21-22; Isa 47:7-8 / Lam 1:1, 9; Isa 52:11 / Lam 4:15.
- **What would settle it.** The project's decision on the testimony of Isa 1:1 for the whole book (Lam.P3.H01); the standing council, if a challenge to the reference is raised (H-Zeph-02).

### R02-055. «כִּי אִם» in Lamentations 5:22, the last verse of the book

- **Books and records.** Lamentations Lam.P3.H04 (word-senses Lam.P3.WS16; structure Lam.P3.S11; readings Lam.P3.RD10).
- **Positions.** Undecided among "unless", "but", "even if" and a question. After the positive petition of 5:21, "unless" or the concessive is more likely; the Greek reads "for you have utterly rejected us" (Lam.P3.H04).
- **Support.** Lam 5:21-22; Gen 32:27; Rahlfs «ὅτι ἀπωθούμενος ἀπώσω ἡμᾶς»; Lam 3:31; Lev 26:44.
- **What would settle it.** A grammatical study of כִּי אִם after a positive clause (citation needed: a Hebrew grammar or lexicon such as BDB or HALOT, not in the library).

### R02-056. The sense of «לְנִידָה» (Lamentations 1:8)

- **Books and records.** Lamentations Lam.P3.H05 (word-senses Lam.P3.WS01; corrections Lam.P3.C02).
- **Positions.** Undecided between "object of head-shaking" (נוד) and "impurity" (נִדָּה) (Lam.P3.H05).
- **Support.** The spelling with yod at 1:8; 1:9 «טֻמְאָתָהּ»; 1:17 «לְנִדָּה»; 2:15 «וַיָּנִעוּ רֹאשָׁם»; Rahlfs «εἰς σάλον».
- **What would settle it.** A lexicon entry and the Qumran reading of the verse, if any (citation needed).

### R02-057. The text of Lamentations 3:22 («תָמְנוּ») and the absence of 3:22-24 and 3:29 from the Greek of Rahlfs

- **Books and records.** Lamentations Lam.P3.H06 (word-senses Lam.P3.WS08; structure Lam.P3.S05). Rule: R02-009.
- **Positions.** Both readings of «תָמְנוּ» are recorded; the confession of YHWH's mercy stands in both. The verses missing in the Greek are present in the Hebrew edition and stand in the text read (Lam.P3.H06).
- **Support.** CCAT Rahlfs 56.Lam.mlxx has no lines for 3:22-24 and 3:29.
- **What would settle it.** Editions of the Targum and the Peshitta of Lamentations, and the Göttingen edition of the Greek (Ziegler), which may give the hexaplaric text of these verses (citation needed; none in the library).

### R02-058. The order of the letters ע and פ in poem 1 against poems 2-4

- **Books and records.** Lamentations Lam.P3.H07 (structure Lam.P3.S03).
- **Positions.** Recorded as the text shows it, with no cause asserted (Lam.P3.H07).
- **Support.** 1:16-17 ע before פ; 2:16-17, 3:46-51, 4:16-17 פ before ע.
- **What would settle it.** The reading of 4QLam (4Q111) at Lam 1:16-17 (citation needed: DJD edition, not in the library).

### R02-059. Two links from Lamentations that belong at the 2 Chronicles end

- **Books and records.** Lamentations Lam.P3.H08 (links Lam.1.10a>L1, Lam.2.20a>L2, removed; readings Lam.P3.RD19); 2 Chronicles queue.jsonl, the entry for 2Chr.36.17a.
- **The matter.** 2 Chr 36:17 and 36:19 share wording with Lam 1:10 and 2:21. 2 Chronicles is later in writing, so the links were removed at Lamentations and queued at 2 Chronicles; the 2 Chronicles analyst had already finished its book.
- **Positions.** The relation belongs at the later end and waits there (Lam.P3.H08).
- **Support.** 2 Chr 36:17 «וְלֹא חָמַל עַל־בָּחוּר וּבְתוּלָה זָקֵן»; 36:19 «כְּלֵי מַחֲמַדֶּיהָ»; Lam 1:10; 2:21.
- **What would settle it.** The 2 Chronicles end judging the queued entry, in the recursive re-reading.

### R02-060. Ezekiel 37:11 and Lamentations 3:18, 3:54

- **Books and records.** Lamentations Lam.P3.H10 (links Lam.3.14a>L3, removed; readings Lam.P3.RD20).
- **The matter.** The shared words (hope lost, cut off, bones) are clear; the direction is not. Ezek 37 is after the fall (33:21) and quotes a saying of the house of Israel.
- **Positions.** Held as an observation (Lam.P3.H10).
- **Support.** Ezek 37:11 «וְאָבְדָה תִקְוָתֵנוּ נִגְזַרְנוּ לָנוּ»; Lam 3:18 «אָבַד ... וְתוֹחַלְתִּי»; 3:54 «נִגְזָרְתִּי».
- **What would settle it.** The Ezekiel end judging whether 37:11 quotes Lam 3, and queuing an entry there if it judges so.

### R02-061. The man (הַגֶּבֶר) of Lamentations 3, and the authorship of the book

- **Books and records.** Lamentations Lam.P3.H11 (referents Lam.P3.R13; titles Lam.P3.T08).
- **Positions.** The text does not name him. His words echo Jeremiah's (3:14 / Jer 20:7; 3:48 / Jer 14:17; 3:53-55, the pit / Jer 38:6), and 3:48 uses the narrator's phrase of 2:11, but none of this names him. The attribution to Jeremiah is tradition (the Greek preface; Baba Bathra 15a) and is recorded as such (Lam.P3.H11; Lam.P3.H03).
- **Support.** Lam 3:1; 3:14; 3:48; 3:53; Jer 20:7; 38:6; 2 Chr 35:25 (Jeremiah's laments for Josiah, a different event).
- **What would settle it.** Nothing in Scripture settles it; it remains a matter of tradition (Lam.P3.H11).

### R02-062. The New Testament links queued from Lamentations

- **Books and records.** Lamentations Lam.P3.H12 (readings Lam.P3.RD17, RD18); Matthew queue.jsonl (Matt.27.39a, Matt.23.34a); Mark queue.jsonl (Mark.15.29a).
- **The matter.** The passers-by who shake their heads at the cross (Matt 27:39; Mark 15:29) and the righteous blood (Matt 23:35) may allude to the Greek of Lam 2:15 and 4:13.
- **Positions.** The kind is proposed as an allusion through the Greek, with the certainty "probable" for Matt 27:39 / Mark 15:29 and "possible" for Matt 23:35 (Lam.P3.H12).
- **Support.** Rahlfs Lam 2:15 «πάντες οἱ παραπορευόμενοι ὁδόν ... ἐκίνησαν τὴν κεφαλὴν αὐτῶν»; Lam 4:13 «τῶν ἐκχεόντων αἷμα δίκαιον».
- **What would settle it.** The Matthew and Mark ends judging the queued entries.

### R02-063. The perfects of Lamentations 3:56-61

- **Books and records.** Lamentations Lam.P3.H13 (word-senses Lam.P3.WS11).
- **Positions.** Read as past: YHWH heard, drew near, pleaded the cause and redeemed. The precative reading ("hear", "draw near") is recorded (Lam.P3.H13).
- **Support.** 3:55 «קָרָאתִי»; 3:56 «שָׁמָעְתָּ»; 3:57 «קָרַבְתָּ ... אָמַרְתָּ»; 3:58 «רַבְתָּ ... גָּאַלְתָּ»; 3:59 «שָׁפְטָה» (imperative).
- **What would settle it.** A study of the precative perfect in Hebrew poetry (citation needed).

## 1 Kings

### R02-064. When Jonah was written, and the direction of its links with 1 and 2 Kings (Jonah 4:8 and 1 Kings 19:4)

- **Books and records.** 1 Kings 1Kgs.P3.H-01 (links 19.4a>Jonah 4.8; inbound links from Jonah, Micah and Isaiah); Jonah Jonah.P3.H-01. Rule: R02-002, R02-005.
- **The matter.** Jonah 4:8 repeats Elijah's wish («טוֹב מוֹתִי מֵחַיָּי»; 1 Kgs 19:4 «טוֹב אָנֹכִי מֵאֲבֹתָי»). The reference of facts gives Jonah 793-753 BC on the basis "Scripture", earlier than 1 Kings (561-538 BC), and its own note says that 2 Kgs 14:25 dates the prophet, not the writing of the book. The events of 1 Kings come first.
- **Positions.**
  1. Follow the order of writing, not of events: a link from 1 Kings to an earlier-written book (Jonah, Micah, Isaiah) may stand though the events of 1 Kings come first; inbound links from those books to 1 Kings (Jonah 4:8 to 1 Kgs 19:4; Mic 1:2 to 1 Kgs 22:28; Isa 6:1 to 1 Kgs 22:19) run against the order of writing and were not queued (1Kgs.P3.H-01).
  2. Follow the reference: Jonah is earlier than 1 Kings, 2 Kings and Joel, and the links run from those books to Jonah; but the book is a third-person narrative with no superscription, so whether its entry should stand as "Scripture" is a question (Jonah.P3.H-01).
- **Support.** The reference of facts, "Books where the testimony is unclear": "Jonah. 2 Kings 14:25 dates the prophet Jonah, not the writing of the book."
- **What would settle it.** A council ruling on whether a narrative book that names no writer is dated by the time of the prophet it narrates, and so whether the reference's entry for Jonah should stand as "Scripture" or be marked otherwise (Jonah.P3.H-01); a ruling on whether a link runs by the order of writing in every case (1Kgs.P3.H-01).

### R02-065. The condition in the promise to David

- **Books and records.** 1 Kings 1Kgs.P3.H-03 (links 2.1b, 8.25a, 9.4a); 1 Chronicles 1Chr.handon.2 (17:13-14; 22:13; 28:7, 9; links 1Chr.17.10a; concepts; reading 1Chr.read.1). Related: R02-092 (the omission of 2 Sam 7:14b).
- **The matter.** 1 Kgs 2:4, 8:25 and 9:4-5 state the promise with "if", on the throne "of Israel"; 2 Sam 7:14-16 states the lasting kindness without condition; 1 Chr 17:13-14 has no condition and omits 2 Sam 7:14b, while 1 Chr 28:7 adds "if he is strong to do my commandments".
- **Positions.**
  1. Both statements are recorded and not harmonised; the book itself shows both, for the ten tribes are torn away and a lamp remains in Jerusalem for David's sake (11:36; 15:4) (1Kgs.P3.H-03).
  2. The text of Chronicles sets both side by side and does not reconcile them (1Chr.handon.2).
- **Support.** 1 Kgs 2:4 «אִם־יִשְׁמְרוּ בָנֶיךָ אֶת־דַּרְכָּם»; Ps 132:12 «אִם־יִשְׁמְרוּ בָנֶיךָ בְּרִיתִי»; Ps 89:31-38 joins chastening to an oath that does not fail; 2 Chr 6:16; 7:17-22.
- **What would settle it.** The concept council, comparing 2 Sam 7, 1 Kgs 2:4, 8:25, 9:4-5, 1 Chr 17, 22, 28, 2 Chr 6-7, Ps 89 and Ps 132 together.

### R02-066. "Hear, all peoples" (1 Kings 22:28; 2 Chronicles 18:27) and Micah 1:2

- **Books and records.** 1 Kings 1Kgs.P3.H-07 (links 22.24a); 2 Chronicles 2Chr.P3.handed.11 (links 2Chr.18.23a>L0, removed); Micah H-Mic-05. Rule: R02-009.
- **The matter.** «שִׁמְעוּ עַמִּים כֻּלָּם» stands word for word in 1 Kgs 22:28 (and 2 Chr 18:27), spoken by Micaiah son of Imlah, and in Mic 1:2, the opening of Micah of Moresheth. The Greek of 3 Kingdoms 22:28 lacks the clause.
- **Positions.**
  1. Keep the Masoretic text, which is the edition; leave open whether the clause belongs to the book or was added from Micah, which is earlier in writing (1Kgs.P3.H-07).
  2. A question for Kings: whether the Kings narrator gives Micaiah the opening words of Micah (2Chr.P3.handed.11).
  3. The words are the same and 1 Kings is later in writing, so a link points from 1 Kings to Micah, as the 1 Kings analyst made it; whether the clause was added to Kings from Micah is a matter of the text of Kings (H-Mic-05).
- **Support.** Rahlfs, CCAT 14.1Kings.mlxx, which ends the verse at «οὐκ ἐλάλησεν κύριος ἐν ἐμοί».
- **What would settle it.** A text-critical ruling on 1 Kgs 22:28, and a council ruling on whether a clause missing from the Greek may carry a link (1Kgs.P3.H-07; R02-009).

### R02-067. The count of the tribes (1 Kings 11:31-36; 12:20-21)

- **Books and records.** 1 Kings 1Kgs.P3.H-05 (links 12.18a/12.21a; structure; 2 Chr 11:1, 12).
- **The matter.** Twelve pieces; ten given to Jeroboam and "one tribe" left (11:31-32, 36); "none followed the house of David but the tribe of Judah alone" (12:20); Rehoboam musters "all the house of Judah and the tribe of Benjamin" (12:21).
- **Positions.** The counts are given as they stand: ten and one make eleven of twelve, and Benjamin appears beside Judah only at 12:21. "One tribe" may name the tribe kept for David's sake, beside Judah, but the text does not say so (1Kgs.P3.H-05).
- **Support.** 11:32; 12:20 «זוּלָתִי שֵׁבֶט־יְהוּדָה לְבַדּוֹ»; 12:21 «וְאֶת־שֵׁבֶט בִּנְיָמִן».
- **What would settle it.** The concept council on "the tribe for David's sake", with the Chronicles analysts.

### R02-068. The agent of judgement who is himself judged: Baasha (1 Kings 16:7) and Jehu (2 Kings 10:30; Hosea 1:4)

- **Books and records.** 1 Kings 1Kgs.P3.H-06 (links 16.5a); 2 Kings H-04 (matrix inbound from Hos.1.4a to 2Kgs.10.1a; 2Kgs.10.28a); Hosea H-Hos-02.
- **The matter.** Baasha is judged both for being like the house of Jeroboam and "because he struck it", though his striking fulfilled YHWH's word (15:29; 16:7). 2 Kgs 10:30 has YHWH say that Jehu did well in doing to Ahab's house all that was in his heart; Hos 1:4 has YHWH visit the blood of Jezreel on the house of Jehu.
- **Positions.**
  1. The text holds both: YHWH's word comes to pass by Baasha, and Baasha answers for the blood; neither is softened (1Kgs.P3.H-06).
  2. Recorded, not harmonised; 2 Kings itself also says Jehu did not keep YHWH's law with all his heart (10:31) (2 Kings H-04; H-Hos-02).
  3. The agent of judgement who goes beyond his commission, or acts for himself, is himself judged (H-Hos-02, comparing 1 Kgs 16:7).
- **Support.** 1 Kgs 15:29 «כִּדְבַר יְהוָה»; 16:7 «וְעַל אֲשֶׁר־הִכָּה אֹתוֹ»; 2 Kgs 10:30-31; Hos 1:4 «וּפָקַדְתִּי אֶת־דְּמֵי יִזְרְעֶאל עַל־בֵּית יֵהוּא».
- **What would settle it.** The concept council, comparing Isa 10:5-15, Hos 1:4, 1 Kgs 16:7 and 2 Kgs 10:30-31; the Hosea analyst's reading of Hos 1:4 (2 Kings H-04).

### R02-069. The place of the dogs (1 Kings 21:19; 22:38; 2 Kings 9:25-26)

- **Books and records.** 1 Kings 1Kgs.P3.H-08 (links 22.37a; queue 2Kgs.9.30b).
- **The matter.** 21:19 says "in the place where the dogs licked the blood of Naboth" (Jezreel); 22:38 has the dogs lick Ahab's blood at the pool of Samaria "according to the word of YHWH"; 21:29 defers the evil to his son's days; 2 Kgs 9:25-26 casts Joram's body on Naboth's plot.
- **Positions.** Not decided whether 22:38 fulfils 21:19 in part, in a looser sense of "place", or whether the full word falls on Joram in Jezreel; the narrator calls 22:38 a fulfilment (1Kgs.P3.H-08).
- **Support.** 21:19 «בִּמְקוֹם אֲשֶׁר לָקְקוּ הַכְּלָבִים»; 22:38 «עַל בְּרֵכַת שֹׁמְרוֹן»; 21:29 «בִּימֵי בְנוֹ אָבִיא הָרָעָה עַל־בֵּיתוֹ».
- **What would settle it.** The 2 Kings analyst on 2 Kgs 9:25-26, and the council on the fulfilment of prophetic words.

### R02-070. "You have turned their heart back" (1 Kings 18:37)

- **Books and records.** 1 Kings 1Kgs.P3.H-09 (word-senses 1Kgs.P3.ws.20; concept "the heart turned").
- **Positions.** Left open. אֲחֹרַנִּית elsewhere means "backward" (Gen 9:23; 1 Sam 4:18; 2 Kgs 20:10), which favours YHWH's hand in their straying; the context of the prayer, that the people may know, favours "back" to YHWH. The Greek «ἔστρεψας τὴν καρδίαν τοῦ λαοῦ τούτου ὀπίσω» is as open as the Hebrew (1Kgs.P3.H-09).
- **Support.** 18:37 «וְאַתָּה הֲסִבֹּתָ אֶת־לִבָּם אֲחֹרַנִּית»; Rahlfs, CCAT 14.1Kings.mlxx.
- **What would settle it.** The word study of אֲחֹרַנִּית and of סבב in the hiphil with לֵב.

### R02-071. The length of the drought: "in the third year" (1 Kings 18:1) and "three years and six months" (Luke 4:25; James 5:17)

- **Books and records.** 1 Kings 1Kgs.P3.H-10 (readings); James H-Jas-06 (links Jas.P3.link.h6, Jas.5.13b>L1; readings Jas.P3.reading.14); Luke Luke.P3.H-19 (Luke.4.25a).
- **Positions.**
  1. Recorded, not harmonised: 18:1 counts the third year from a point the text does not fix (after the stay at the brook, or from the oath of 17:1); Luke and James give the whole length; the text does not say they conflict (1Kgs.P3.H-10; Luke.P3.H-19).
  2. The shared number of James and Luke is a fact about the tradition of the event, not a sign that one text takes up the other (H-Jas-06).
- **Support.** 1 Kgs 17:1 "these years"; 18:1 «בַּשָּׁנָה הַשְּׁלִישִׁית» (Rahlfs «ἐν τῷ ἐνιαυτῷ τῷ τρίτῳ»); Luke 4:25 «ἐπὶ ἔτη τρία καὶ μῆνας ἕξ»; Jas 5:17 «ἐνιαυτοὺς τρεῖς καὶ μῆνας ἕξ».
- **What would settle it.** A reading of the Kings narrative for when the third year is counted from; any first-century witness to the span (citation needed: none found in the library) (H-Jas-06; Luke.P3.H-19); the Luke and James analysts and the council (1Kgs.P3.H-10).

### R02-072. Abiathar listed as priest (1 Kings 4:4) after his removal (2:27)

- **Books and records.** 1 Kings 1Kgs.P3.H-11 (structure 4.1a; 2 Sam 8:17; 20:25).
- **Positions.** The list may record the officials of the whole reign, or be an older list; the text does not say (1Kgs.P3.H-11).
- **Support.** 2:27 «וַיְגָרֶשׁ שְׁלֹמֹה אֶת־אֶבְיָתָר»; 4:4 «וְצָדוֹק וְאֶבְיָתָר כֹּהֲנִים».
- **What would settle it.** A study of the official lists (2 Sam 8:16-18; 20:23-26; 1 Kgs 4:1-6).

### R02-073. The levy "from all Israel" (1 Kings 5:27) and "of the sons of Israel Solomon made no slave" (9:22)

- **Books and records.** 1 Kings 1Kgs.P3.H-12 (expressions; structure; 2 Chr 8:9; concept "the yoke", 12:4).
- **Positions.** The text distinguishes מַס (levy, 5:27) from מַס־עֹבֵד (slave levy, 9:21) and עֶבֶד; but 12:4, 18 show that Israel felt the levy as a hard yoke, and the man over the מַס is the one they stone. Recorded, not resolved (1Kgs.P3.H-12).
- **Support.** 5:27 «וַיַּעַל הַמֶּלֶךְ שְׁלֹמֹה מַס מִכָּל־יִשְׂרָאֵל»; 9:21 «לְמַס־עֹבֵד»; 9:22 «וּמִבְּנֵי יִשְׂרָאֵל לֹא־נָתַן שְׁלֹמֹה עָבֶד»; 11:28 «לְכָל־סֵבֶל בֵּית יוֹסֵף».
- **What would settle it.** The word study of מַס and סֵבֶל.

### R02-074. Maacah, mother of Abijam and of Asa (1 Kings 15:2, 10) and Micaiah (2 Chronicles 13:2)

- **Books and records.** 1 Kings 1Kgs.P3.H-13 (referents; 2 Chr 11:20-22; 13:2; 15:16).
- **Positions.** Recorded. 15:13 shows Maacah as queen mother (גְּבִירָה) in Asa's reign, which may explain the name in 15:10 as grandmother; the text does not say (1Kgs.P3.H-13).
- **Support.** 15:2 and 15:10 «וְשֵׁם אִמּוֹ מַעֲכָה בַּת־אֲבִישָׁלוֹם»; 2 Chr 13:2 «וְשֵׁם אִמּוֹ מִיכָיָהוּ בַת־אוּרִיאֵל».
- **What would settle it.** The 2 Chronicles analyst.

### R02-075. The war of Rehoboam and Jeroboam repeated in Abijam's notice (1 Kings 15:6)

- **Books and records.** 1 Kings 1Kgs.P3.H-14 (structure, the refrain of war).
- **Positions.** Recorded as it stands; it may mark that the war of the fathers continued through Abijam's days; the text does not explain it (1Kgs.P3.H-14).
- **Support.** 14:30 «כָּל־הַיָּמִים»; 15:6 «וּמִלְחָמָה הָיְתָה בֵין־רְחַבְעָם וּבֵין יָרָבְעָם», «כָּל־יְמֵי חַיָּיו»; 15:7 names Abijam and Jeroboam.
- **What would settle it.** A text-critical ruling (citation needed: a critical apparatus of 1 Kgs 15:6, not in the library).

### R02-076. The commission to anoint Hazael, Jehu and Elisha (1 Kings 19:15-17)

- **Books and records.** 1 Kings 1Kgs.P3.H-15 (links 19.19a; 2 Kgs 8:7-15; 9:1-10).
- **Positions.** The commission is fulfilled through Elijah's successor; 1 Kings leaves the anointings undone; Elijah calls Elisha by casting his mantle (19:19), and Hazael and Jehu are taken up by Elisha and his disciple (1Kgs.P3.H-15).
- **Support.** 19:16 «וְאֶת־אֱלִישָׁע בֶּן־שָׁפָט מֵאָבֵל מְחוֹלָה תִּמְשַׁח לְנָבִיא תַּחְתֶּיךָ»; 19:19 «וַיַּשְׁלֵךְ אַדַּרְתּוֹ אֵלָיו».
- **What would settle it.** The 2 Kings analyst on whether 2 Kgs 8-9 marks the fulfilment of 19:15-17.

### R02-077. Nothing in the ark but the two tablets (1 Kings 8:9), and Hebrews 9:4

- **Books and records.** 1 Kings 1Kgs.P3.H-16 (links 8.9a; Exod 16:33-34; Num 17:25; Hebrews). Related, the same verse of Hebrews: R02-247.
- **Positions.** Recorded, not harmonised. 8:9 describes the ark at Solomon's dedication; Exod 16:34 and Num 17:25 place the jar and the rod "before the testimony"; Heb 9:4 describes the furnishing of the first tabernacle (1Kgs.P3.H-16).
- **Support.** 8:9 «אֵין בָּאָרוֹן רַק שְׁנֵי לֻחוֹת הָאֲבָנִים»; Heb 9:4 «ἐν ᾗ στάμνος χρυσῆ ἔχουσα τὸ μάννα».
- **What would settle it.** The Hebrews analyst and the council.

### R02-078. "To this day" in 1 Kings and the date of its writing

- **Books and records.** 1 Kings 1Kgs.P3.H-19 (reference of facts; the authorship record; 2 Kgs 25).
- **The matter.** The notes "to this day" (8:8; 9:13, 21; 10:12; 12:19) speak of things standing while the book, dated 561-538 BC, was written after the destruction of the house (586 BC): the poles of the ark "are there to this day" (8:8).
- **Positions.** The note shows that the author took up an earlier written source and kept its words, as the book says of its sources (11:41; 14:19, 29). This does not set aside the date of the book; it bears on how the reference describes the book's writing (1Kgs.P3.H-19).
- **Support.** 8:8 «וַיִּהְיוּ שָׁם עַד הַיּוֹם הַזֶּה»; 11:41 «סֵפֶר דִּבְרֵי שְׁלֹמֹה»; 14:19 «סֵפֶר דִּבְרֵי הַיָּמִים לְמַלְכֵי יִשְׂרָאֵל».
- **What would settle it.** The authorship record and whoever keeps the reference of facts (under the amended rule, an analyst who verifies the entry may correct its description).

### R02-079. Solomon's stalls of horses: 40,000 (1 Kings 5:6) and 4,000 (2 Chronicles 9:25)

- **Books and records.** 1 Kings 1Kgs.P3.H-20 (referents, readings 5.6a). Related: R02-088 (numbers of the parallel accounts).
- **Positions.** Recorded as the edition gives them; neither is corrected (1Kgs.P3.H-20).
- **Support.** 1 Kgs 5:6 «אַרְבָּעִים אֶלֶף אֻרְוֺת סוּסִים»; 2 Chr 9:25 «אַרְבַּעַת אֲלָפִים אֻרְיוֹת סוּסִים»; 1 Kgs 10:26 has 1,400 chariots and 12,000 horsemen, and 2 Chr 9:25 has 12,000 horsemen.
- **What would settle it.** A text-critical ruling and the 2 Chronicles analyst.

### R02-080. Jeroboam in the assembly at Shechem (1 Kings 12:2-3) and called to the assembly (12:20)

- **Books and records.** 1 Kings 1Kgs.P3.H-21 (structure 12.1a, 12.18a). Rule: R02-009.
- **Positions.** Recorded within the account, not harmonised. In Rahlfs 12:2 is absent and 12:3 reads "the people spoke to King Rehoboam", with no Jeroboam; the Greek tells of Jeroboam's return in its added section 12:24a-z, which the analyst did not read in full. The Greek sits more easily with 12:20 than the Hebrew of 12:2-3 does (1Kgs.P3.H-21).
- **Support.** 12:3 «ויבאו (ketiv) יָרָבְעָם וְכָל־קְהַל יִשְׂרָאֵל»; 12:20 «כִּי־שָׁב יָרָבְעָם»; Rahlfs, CCAT 14.1Kings.mlxx.
- **What would settle it.** A text-critical ruling; a full reading of 3 Kingdoms 12:24a-z from the library copy.

### R02-081. "This day; and what? even now" (1 Kings 14:14)

- **Books and records.** 1 Kings 1Kgs.P3.H-22 (word-senses).
- **Positions.** Read as Ahijah pressing the time: the king YHWH raises is near, already at hand; the sense is uncertain (1Kgs.P3.H-22).
- **Support.** «זֶה הַיּוֹם וּמֶה גַּם־עָתָּה» stands at the end of the sentence with no verb.
- **What would settle it.** A study of the syntax (citation needed: a grammar or commentary, not in the library).

### R02-082. YHWH sends a lying spirit into the mouth of Ahab's prophets (1 Kings 22:19-23)

- **Books and records.** 1 Kings 1Kgs.P3.H-23 (referents, the spirit; readings 22.19a; concept "the true and the false prophet"). Related: R02-049 (Ezek 14:9, held as an observation at Ezekiel).
- **Positions.** The text says it plainly and it is not softened: YHWH decrees Ahab's fall, and Micaiah discloses the decree to Ahab, so that the king hears the truth and goes up anyway. Which spirit (הָרוּחַ, with the article) stands before YHWH is left open (1Kgs.P3.H-23).
- **Support.** 22:22 «וְהָיִיתִי רוּחַ שֶׁקֶר בְּפִי כָּל־נְבִיאָיו»; 22:23 «וַיהוָה דִּבֶּר עָלֶיךָ רָעָה».
- **What would settle it.** The concept council, with Ezek 14:9, Job 1-2 and 2 Thess 2:11. See also R02-086 (the adversary of 1 Chr 21:1).

### R02-083. "And he saw" or "and he feared" (1 Kings 19:3)

- **Books and records.** 1 Kings 1Kgs.P3.H-24 (word-senses 1Kgs.P3.ws.21).
- **Positions.** The Masoretic vowels read «וַיַּרְא», "he saw"; the Greek of 3 Kingdoms 19:3 reads «ἐφοβήθη», "he feared", as וַיִּרָא; the consonants allow both. The edition's reading is kept and the other recorded (1Kgs.P3.H-24).
- **Support.** 19:3 «וַיַּרְא וַיָּקָם וַיֵּלֶךְ אֶל־נַפְשׁוֹ»; Rahlfs, CCAT 14.1Kings.mlxx.
- **What would settle it.** The word study and a text-critical ruling.

## 2 Kings

The other matters of 2 Kings are gathered into R02-001 (H-05), R02-005 (H-03), R02-006 (H-08), R02-020 (H-01), R02-021 (H-02), R02-022 (H-09) and R02-068 (H-04).

### R02-084. The feeding accounts of the Gospels and 2 Kings 4:42-44

- **Books and records.** 2 Kings H-06; John John.6.5a>L1 (holds in John's matrix); Matthew Matt.14.15b>L2 (completed by Matthew's analyst); Luke Luke.9.12b>L3 and >L8 (removed by Luke's analyst).
- **The matter.** The analysts of the later books disagree on whether the Gospel feedings take up 2 Kgs 4:42-44, where a hundred men are fed from twenty loaves by YHWH's word, with food left over.
- **Positions.**
  1. The John and Matthew analysts hold or complete their links; the Luke analyst removed his (as the 2 Kings record reports them).
  2. 2 Kgs 4:42-44 is a feeding by YHWH's word with food left over, and John 6:9 alone shares the barley loaves (κριθίνους); the judgement belongs to the later books (2 Kings H-06).
- **Support.** 2 Kgs 4:44 «וַיֹּאכְלוּ וַיּוֹתִרוּ כִּדְבַר יְהוָה»; 2 Kgs 4:42 «לֶחֶם בִּכּוּרִים עֶשְׂרִים־לֶחֶם שְׂעֹרִים»; John 6:9.
- **What would settle it.** A common ruling by the link families for the Gospels.

### R02-085. Egypt as a broken reed: 2 Kings 18:21 (and Isaiah 36:6) and Ezekiel 29:6-7

- **Books and records.** 2 Kings H-07 (matrix inbound from Ezek.29.6a; 2Kgs.18.19a; Isa 36:6, added parallel).
- **The matter.** Ezekiel is earlier than 2 Kings by the reference, but the image of the reed stands in the Rabshakeh's speech, which 2 Kings and Isaiah 36 tell in the same words.
- **Positions.** If a link is made, it runs from 2 Kgs 18:21 to Ezek 29:6-7; it was not made, because the image is the Assyrian's and Ezekiel does not quote him (2 Kings H-07).
- **Support.** 2 Kgs 18:21 «מִשְׁעֶנֶת הַקָּנֶה הָרָצוּץ»; Ezek 29:6 «מִשְׁעֶנֶת קָנֶה»; Isa 36:6.
- **What would settle it.** The Ezekiel analyst's judgement, and a ruling whether a shared image spoken by a different speaker is a link or an image record.

## 1 Chronicles

The other matters of 1 Chronicles are gathered into R02-001 (1Chr.handon.1), R02-005 (1Chr.handon.13), R02-018 (1Chr.handon.5) and R02-065 (1Chr.handon.2).

### R02-086. «שָׂטָן» in 1 Chronicles 21:1 and YHWH's anger in 2 Samuel 24:1

- **Books and records.** 1 Chronicles 1Chr.handon.3 (link 1Chr.21.1a>L0; word-senses; title 1Chr.title.11; reading 1Chr.read.10); 2 Samuel 2Sam.ho.3. Related: R02-082 (1 Kgs 22:19-23).
- **The matter.** 2 Sam 24:1 says that YHWH's anger incited David to number the people; 1 Chr 21:1 says that «שָׂטָן» stood against Israel and incited David.
- **Positions.**
  1. Undecided whether «שָׂטָן» is a proper name or "an adversary", human or heavenly. The two accounts name two agents of one incitement; neither is denied (1Chr.handon.3).
  2. Both statements are recorded and not harmonised; both hold David guilty (2Sam.ho.3).
- **Support.** No article in 1 Chr 21:1, against «הַשָּׂטָן» in Job and Zechariah; the angel of YHWH as destroyer in 21:12-15; Job 1-2; Zech 3:1-2; Num 22:22, 32; 1 Kgs 11:14.
- **What would settle it.** The word studies of שָׂטָן across the Old Testament, and the council's rule for parallel accounts that name different agents (1Chr.handon.3); a concept study of YHWH's sovereignty over the adversary's acts, with 1 Kgs 22:19-23 and Job 1-2 (2Sam.ho.3).

### R02-087. Saul "did not seek YHWH" (1 Chronicles 10:14) and "Saul inquired of YHWH" (1 Samuel 28:6)

- **Books and records.** 1 Chronicles 1Chr.handon.4 (10:13-14; word-senses דָּרַשׁ); 1 Samuel 1Sam.ho.4.
- **Positions.**
  1. The verbs differ (שָׁאַל / דָּרַשׁ); the book does not contradict Samuel, for one inquiry in distress is not "seeking" in the book's sense; this is the analyst's judgement, not the text's statement (1Chr.handon.4).
  2. The two use different verbs and may judge different things: Chronicles weighs the whole of Saul's life and his seeking the medium; not settled (1Sam.ho.4).
- **Support.** The uses of דָּרַשׁ in 1 Chr 13:3; 15:13; 16:11; 22:19; 28:9.
- **What would settle it.** The word study of דָּרַשׁ and שָׁאַל.

### R02-088. Differences of names and numbers between 1 Chronicles and its parallels

- **Books and records.** 1 Chronicles 1Chr.handon.9; 2 Samuel 2Sam.ho.5 (2 Sam 21:19); 1 Samuel 1Sam.ho.7 (1 Sam 17 and 2 Sam 21:19); Psalms Ps.P3.H23 (the heading of Ps 60). Related: R02-079 (1 Kgs 5:6 / 2 Chr 9:25).
- **The matter.** 1 Chr 11:11 (three hundred) / 2 Sam 23:8 (eight hundred); 18:4 (a thousand chariots and seven thousand horsemen) / 2 Sam 8:4 (seventeen hundred horsemen); 18:12 (Abishai, eighteen thousand of Edom) / 2 Sam 8:13 (David, eighteen thousand of Aram) / the heading of Ps 60 (Joab, twelve thousand of Edom); 19:18 / 2 Sam 10:18; 20:5 (Elhanan killed Lahmi the brother of Goliath) / 2 Sam 21:19 (Elhanan struck Goliath the Gittite) / 1 Sam 17 (David killed the Philistine); 21:5 / 2 Sam 24:9; 21:12 (three years of famine) / 2 Sam 24:13 (seven years); 21:25 (six hundred shekels of gold for the site) / 2 Sam 24:24 (fifty shekels of silver for the floor and oxen); 7:6 and 8:1 / Gen 46:21 and Num 26:38-41 (the sons of Benjamin).
- **Positions.**
  1. Recorded, not harmonised; no difference is used to find meaning except where the text's own wording shows the author's purpose, as at 21:25, where the whole site is bought, and 20:5 (1Chr.handon.9).
  2. Recorded as written, with no harmonisation (2Sam.ho.5); not settled within 1 Samuel (1Sam.ho.7); recorded, not harmonised, with the reading ד for ר at 2 Sam 8:13 noted (Ps.P3.H23).
- **Support.** The prepared texts of both books.
- **What would settle it.** The council's rule for recording differences in parallel accounts (1Chr.handon.9); a text-critical ruling (2Sam.ho.5); the text of 2 Sam 8:13 (Ps.P3.H23).

### R02-089. 1 Chronicles 28:20 and Haggai 2:4

- **Books and records.** 1 Chronicles 1Chr.handon.6 (1Chr.28.20a>L3, corrected); Haggai Hag.ho.2 (Hag.L.r4; Hag.L.a1; the 1 Chronicles queue entry of 2026-12-29). Rule: R02-002, R02-004.
- **The matter.** David's charge to Solomon (1 Chr 28:20) and Haggai's to Zerubbabel and Joshua (Hag 2:4) both take up the charge to Joshua ("be strong ... do not fear"). Haggai (520 BC) lies within the open span of 1 Chronicles (538 BC to open).
- **Positions.**
  1. Undecided; no direction asserted; a link kind is needed for related texts whose order is not decided (1Chr.handon.6).
  2. 1 Chronicles is later in writing, and a link, if any, points from 1 Chr 28:20 to Hag 2:4: 1 Chr 3:19-24 runs Zerubbabel's line for generations past 520 BC (which the 1 Chronicles analyst judged "clear" for 1Chr.3.17a>L1), and one book has one date of writing (Hag.ho.2).
- **Support.** 1 Chr 3:19-24; 28:20; Hag 2:4.
- **What would settle it.** The council's ruling on whether the date of writing of a book governs every link from it, including speeches set in an earlier time (Hag.ho.2; R02-004).

### R02-090. The relations among 1-2 Chronicles, Ezra, Nehemiah and Malachi

- **Books and records.** 1 Chronicles 1Chr.handon.7 (1Chr.9.2a>L0, 9.10a>L0, 9.14a>L0, 9.17a>L1; 1Chr.5.30a>L0; 1Chr.3.17a>L0; Ezra's inbound links to 1 Chr 6:35, 16:34, 23:1, 23:6, 23:24, 25:1, 28:9); Ezra Ezra.ho.1 (Ezra.L.pending, 18 ids; Ezra.L.a6); Nehemiah Neh.ho.1 (Neh.L.pending, 27 ids; Neh.L.incoming); Malachi Mal.ho.3 (readings Mal.rd.6, Mal.rd.10; Neh.13.29a held without direction; the removal of Esth.2.21a > Mal 3:16, agreed). Rule: R02-002. The one pair whose direction is argued from the text, 2 Chr 36:22-23 and Ezra 1:1-3, is R02-097.
- **The matter.** The reference of facts gives 1-2 Chronicles 538 BC to open, Ezra 458 BC to open, Nehemiah 433 BC to open, Malachi 458-430 BC (tradition) and Esther 473 BC to open, all overlapping. The books share lists (1 Chr 9 / Neh 11; 1 Chr 6 / Ezra 7:1-5; the register of Neh 7:6-72 / Ezra 2), accounts (the temple building, the Levites, David's order of singers, the Passovers of Hezekiah and Josiah, the seventh month of Ezra 3:1 / Neh 7:72-8:1) and practices (marriage to foreign women, Mal 2:11 / Ezra 9:1-2 / Neh 13:23-27; neglected tithes, Mal 3:8-10 / Neh 10:38-40; 13:10-13; the covenant of Levi, Mal 2:4-8 / Neh 13:29).
- **Positions.**
  1. No direction asserted; the texts do not show which list is the source (1Chr.handon.7; Ezra.ho.1; Neh.ho.1).
  2. The register of Neh 7 is introduced as a document found (7:5), so both books may reproduce one source; Ezra 3:4 has the feast of booths kept and Neh 8:17 says Israel had not done so since Joshua (word sense Neh.ws.16) (Neh.ho.1).
  3. No link from Malachi to Ezra or Nehemiah; the same practices are recorded as readings of the same history; Neh 13:29 «וּבְרִית הַכְּהֻנָּה וְהַלְוִיִּם» and «גָּאֳלֵי הַכְּהֻנָּה» share words with Mal 2:4-8 and 1:7, 12, but Neh 13:27 uses מעל where Malachi uses בגד (Mal.ho.3).
- **Support.** Each record's links give the wording at both ends.
- **What would settle it.** A marker in either text that cites or names the other, or a decision on the order of writing in the reference of facts that closes the ranges (Ezra.ho.1; Mal.ho.3, "a closer order of writing within 458-430 BC"); a council judgement whether shared history with shared terms makes a link between overlapping books (Mal.ho.3); the link families' judgement on Ezra, Nehemiah and Chronicles, taking account of their traditional unity (Ezra-Nehemiah one book in the Hebrew canon and in 2 Esdras of the Greek) (Neh.ho.1).

### R02-091. The father of Zerubbabel (1 Chronicles 3:19) and the Greek of 17:14 and 29:23

- **Books and records.** 1 Chronicles 1Chr.handon.8 (readings 1Chr.read.2, 1Chr.read.7; Rahlfs, CCAT 16.1Chron.mlxx). Rule: R02-009.
- **The matter.** The Hebrew of 1 Chr 3:19 makes Zerubbabel a son of Pedaiah; Rahlfs reads Salathiel, agreeing with Ezra 3:2, Hag 1:1, Matt 1:12 and Luke 3:27. At 17:14 the Hebrew reads «בְּמַלְכוּתִי» (Rahlfs «ἐν βασιλείᾳ αὐτοῦ») and at 29:23 «כִּסֵּא יְהוָה» (Rahlfs «θρόνου Δαυιδ τοῦ πατρὸς αὐτοῦ»); at 28:5 both have the kingdom of YHWH.
- **Positions.** Recorded, not harmonised. The Hebrew governs (tier 1). The Greek agrees with Ezra, Haggai and Matthew on Zerubbabel's father, and softens two of the three statements that the throne is YHWH's (1Chr.handon.8).
- **What would settle it.** The council's treatment of tier 1 and tier 2 differences where the New Testament agrees with the Greek (R02-009).

### R02-092. The omission of 2 Samuel 7:14b in 1 Chronicles 17:13

- **Books and records.** 1 Chronicles 1Chr.handon.10 (1Chr.17.10a>L2; reading 1Chr.read.1); 2 Samuel 2Sam.ho.9. Related: R02-065.
- **The matter.** 1 Chr 17:13 omits the clause on the son's iniquity ("when he commits iniquity, I will chasten him"); Heb 1:5 cites 2 Sam 7:14a of the Son.
- **Positions.**
  1. The text does not say why the clause is left out: because Solomon is presented without his sin (Chronicles also omits Solomon's apostasy of 1 Kgs 11), or because the promise looks to a son of whom it is not said. 1 Chronicles does not decide (1Chr.handon.10).
  2. Not decided; Hebrews cites only 7:14a, and Chronicles omits the clause (2Sam.ho.9).
- **What would settle it.** The concept council, with Heb 1:5 and the 2 Chronicles analyst's reading of Solomon (1Chr.handon.10); a concept study of the promise to David through to the New Testament (2Sam.ho.9).

### R02-093. Undecided senses in 1 Chronicles

- **Books and records.** 1 Chronicles 1Chr.handon.11 (word-senses).
- **The matter.** רוּחַ in 28:12; מַשָּׂא in 15:22, 27; בַּיִת in 17:14; the antecedent in 13:3; וַיָּשַׂר in 20:3.
- **Positions.** Each is left undecided, with its options set out in word-senses.jsonl; the synopses do not settle them (1Chr.handon.11).
- **What would settle it.** The word studies.

### R02-094. The identity of persons, and the genealogical names of 1 Chronicles

- **Books and records.** 1 Chronicles 1Chr.handon.12 (referents, 27 records).
- **The matter.** Ethan, Heman, Calcol and Darda (2:6; 1 Kgs 5:11; 6:18, 29; 15:17; Ps 88:1; 89:1); Ethan (6:29; 15:17) and Jeduthun (16:41; 25:1); Obed-edom the Gittite (13:13) and Obed-edom the Levite (15:18; 16:38; 26:4); Samuel as a Levite (6:13, 18) and 1 Sam 1:1 (אֶפְרָתִי); Sibbecai (11:29; 20:4; 27:11); Ira (11:28; 27:9).
- **Positions.** Recorded as uncertain where the text does not state the identity. The book names well over a thousand persons and places; no record was made for each genealogical name (1Chr.handon.12).
- **What would settle it.** The gathering of referents across Scripture in the word studies (phase 5).

### R02-095. The division of the numbers at the parbar (1 Chronicles 26:18)

- **Books and records.** 1 Chronicles 1Chr.handon.14 (corrections, the 1Chr.26.17a claim).
- **Positions.** Probable: four at the road, two at the parbar (1Chr.handon.14).
- **Support.** The order of the words.
- **What would settle it.** The accentuation, from an accented WLC text (citation needed).

## 2 Chronicles

The other matters of 2 Chronicles are gathered into R02-001 (2Chr.P3.handed.01), R02-004 (handed.02), R02-017 (handed.06), R02-018 (handed.13) and R02-066 (handed.11).

### R02-096. 2 Chronicles 16:9 and Zechariah 4:10: the eyes of YHWH that run to and fro in all the earth

- **Books and records.** 2 Chronicles 2Chr.P3.handed.03 (links 2Chr.16.7a>L0, held as written; image 2Chr.P3.image.02); Zechariah H-Zech-02 (Zech.4.8a; running log, step 2, entry 4). Rule: R02-002, R02-004.
- **The matter.** The wording is the same (עֵינֵי יְהוָה / עֵינָיו with שוט and בְּכָל־הָאָרֶץ). 2 Chronicles (538 BC to open) overlaps Zechariah (520-518 BC). The words stand in Hanani's speech, set in Asa's reign.
- **Positions.**
  1. Open; the link is held as written (2Chr.P3.handed.03).
  2. The wording is close enough for a link, but neither text marks the other; the speech belongs to Asa's reign, but the Chronicler's wording is his own and the book was composed after the return; no link from either end (H-Zech-02).
- **Support.** Zech 4:10 «עֵינֵי יְהוָה הֵמָּה מְשׁוֹטְטִים בְּכָל־הָאָרֶץ»; 2 Chr 16:9 «כִּי יְהוָה עֵינָיו מְשֹׁטְטוֹת בְּכָל־הָאָרֶץ».
- **What would settle it.** The Chronicles analysts and the link family on whether the Chronicler draws on Zechariah or on a source older than both (H-Zech-02); a decision on the dates (2Chr.P3.handed.03).

### R02-097. 2 Chronicles 36:22-23 and Ezra 1:1-3

- **Books and records.** 2 Chronicles 2Chr.P3.handed.04 (links 2Chr.36.22a>L0, L1, held; structure 2Chr.P3.struct.01; reading 2Chr.P3.reading.08); Ezra Ezra.ho.1 (in part).
- **The matter.** Chronicles ends in the middle of Cyrus's decree, on «וְיָעַל», and Ezra continues it; Chronicles has «יְהוָה» where Ezra has «יְהִי», matching its own first verse.
- **Positions.**
  1. Open: either Chronicles took the decree from Ezra and shaped its last word, or Ezra continues Chronicles (2Chr.P3.handed.04).
  2. Decided for this pair alone: 2 Chr 36:23 breaks off at «וְיָעַל», while Ezra 1:3 completes the sentence, so Chronicles closes on the opening of the account Ezra carries on; the link runs 2 Chr 36:22-23 → Ezra 1:1-3 (Ezra.ho.1).
- **What would settle it.** The Ezra analyst's reading (2Chr.P3.handed.04); a decision on the authorship of the two books, which authorship/2Chr.json lists as unresolved.

### R02-098. 2 Chronicles 36:6-7, 21 and Daniel 1:1-2; 9:2

- **Books and records.** 2 Chronicles 2Chr.P3.handed.05 (links 2Chr.36.5a>L1, held; inbound Dan.9.1a; reading 2Chr.P3.reading.07). Related: Daniel H-Dan-01 (the third year of Jehoiakim in Dan 1:1).
- **The matter.** Both report the vessels taken in Jehoiakim's reign, and both read Jeremiah's seventy years with «לְמַלֹּאות». Daniel (605-530 BC) overlaps 2 Chronicles.
- **Positions.** Open (2Chr.P3.handed.05).
- **What would settle it.** The Daniel analyst's reading and the dates.

### R02-099. The numbers of 2 Chronicles 22:2 and 36:9

- **Books and records.** 2 Chronicles 2Chr.P3.handed.07 (corrections 2Chr.P3.corr.07, 08; 2 Kgs 8:26; 24:8). Rule: R02-009.
- **The matter.** The Masoretic Text of 22:2 makes Ahaziah forty-two years old at his accession, which conflicts with 21:20 within the book and with 2 Kgs 8:26 (twenty-two); 36:9 gives Jehoiachin eight years where 2 Kgs 24:8 has eighteen.
- **Positions.** Read on the Masoretic Text, which at 22:2 is in conflict with itself (2Chr.P3.handed.07).
- **What would settle it.** A textual apparatus (citation needed), and the project's decision on the base text where the Masoretic Text is in conflict with itself.

### R02-100. The time of Elijah's letter (2 Chronicles 21:12)

- **Books and records.** 2 Chronicles 2Chr.P3.handed.08 (referent 2Chr.P3.ref.13; 2 Kgs 2-3).
- **Positions.** The book presents the letter in Jehoram's reign; 2 Kgs 3:11 names Elisha, not Elijah, in Jehoshaphat's days. Whether Elijah wrote before his departure or the letter came later is not stated (2Chr.P3.handed.08).
- **What would settle it.** The Kings analyst's reading of 2 Kgs 2-3 and 8:16.

### R02-101. High places removed and not removed (2 Chronicles 14:4 / 15:17; 17:6 / 20:33)

- **Books and records.** 2 Chronicles 2Chr.P3.handed.09.
- **Positions.** In each reign the text says both. 14:4 and 17:6 are read of Judah's cities, and 15:17 of Israel («מִיִּשְׂרָאֵל»); 20:33 is not resolved by the text (2Chr.P3.handed.09).
- **What would settle it.** A reading of the whole sequence of reform notices in Kings and Chronicles.

### R02-102. "A ruler in Israel" (2 Chronicles 7:18) and Micah 5:1

- **Books and records.** 2 Chronicles 2Chr.P3.handed.10 (links 2Chr.7.17a>L2, removed).
- **The matter.** Where 1 Kgs 9:5 has «לֹא־יִכָּרֵת לְךָ אִישׁ מֵעַל כִּסֵּא יִשְׂרָאֵל», 2 Chr 7:18 has «לֹא־יִכָּרֵת לְךָ אִישׁ מוֹשֵׁל בְּיִשְׂרָאֵל», with the phrase of Micah's promise (Mic 5:1).
- **Positions.** Observation: Chronicles changes the wording of Kings to the phrase of Micah; whether the change is an echo is not shown (2Chr.P3.handed.10).
- **What would settle it.** The Micah analyst's view and the use of the phrase elsewhere.

### R02-103. Why the ark had to be set in the house (2 Chronicles 35:3)

- **Books and records.** 2 Chronicles 2Chr.P3.handed.12 (referent 2Chr.P3.ref.07).
- **Positions.** The ark was set in its place under Solomon (5:7); 35:3 orders it put in the house; the text does not say where it had been (2Chr.P3.handed.12).
- **What would settle it.** Not settled by the text; any account from outside it is lower in the source hierarchy and may only illuminate.

## Haggai

The other matters of Haggai are gathered into R02-001 (Hag.ho.1) and R02-089 (Hag.ho.2).

### R02-104. The founding of the house: Haggai 2:18 (with Zechariah 4:9; 8:9) and Ezra 3:10; 5:16

- **Books and records.** Haggai Hag.ho.3 (Hag.2.15b; word sense Hag.ws.16); Ezra Ezra.ho.3 (referents; links).
- **The matter.** Haggai sets "the day the temple was founded" beside the twenty-fourth of the ninth month of Darius' second year (2:18); Zech 4:9 says Zerubbabel's hands founded the house; Ezra 3:8-10 narrates a founding under Cyrus, by Zerubbabel and Jeshua; Ezra 5:16 says Sheshbazzar laid the foundations. Ezra does not say that Sheshbazzar and Zerubbabel are one man.
- **Positions.**
  1. Undecided. If יסד can mean restarting the building on the earlier foundation, the accounts agree; if it means only the first laying, they are two accounts in tension. Haggai's own text (1:4 "this house lies desolate"; 2:15 "before stone was laid on stone") speaks as though no building stood in 520 (Hag.ho.3).
  2. Open. Both men are leaders at the return (Ezra 1:8, 11; 2:2); the vessels are given to Sheshbazzar (1:8; 5:14); the elders of 5:16 speak to a Persian official and may name the man named in Cyrus' decree. Nothing in the text settles it, and it should be recorded as the text gives it (Ezra.ho.3).
- **What would settle it.** A word study of יסד across its occurrences, especially in Ezra, Chronicles and Zechariah, and the Ezra analyst's reading of Ezra 3:10-4:5 (Hag.ho.3).

### R02-105. «כָּבוֹד» in Haggai 2:3, 7, 9: splendour, or the glory of YHWH's presence

- **Books and records.** Haggai Hag.ho.4 (Hag.ws.5; Hag.2.6b>L0 to 1 Kgs 8:11; Hag.concept.10).
- **Positions.** Undecided; both are supported, and both may be meant (Hag.ho.4).
- **Support.** For splendour, 2:8 (silver and gold) and Isa 60:13; for presence, 2:7 "I will fill", with YHWH as subject, and 1 Kgs 8:11 / Exod 40:34.
- **What would settle it.** The word study of כָּבוֹד and the concept study of the glory of YHWH in his house.

### R02-106. «חֶמְדַּת כָּל־הַגּוֹיִם» (Haggai 2:7): things or a person

- **Books and records.** Haggai Hag.ho.5 (Hag.exp.12; Hag.ws.7).
- **Positions.** Things, the nations' treasures. The personal reading is an outside reading (the Vulgate, «desideratus») and is not adopted (Hag.ho.5).
- **Support.** The plural verb «וּבָאוּ»; 2:8; the use of חֶמְדָּה for treasured vessels.
- **What would settle it.** The council may keep the outside reading on record as tested and not adopted.

### R02-107. The referent of "this people ... this nation" (Haggai 2:14)

- **Books and records.** Haggai Hag.ho.6 (Hag.ref.8; Hag.str.8; Hag.img.5).
- **Positions.** The returned Judeans themselves. A reading of them as another people (the Samaritans) exists in scholarship; it has not been read (citation needed), and the wording does not support it (Hag.ho.6).
- **Support.** 1:2 uses «הָעָם הַזֶּה» of the Judeans; «מַעֲשֵׂה יְדֵיהֶם» (2:14) is taken up in 2:17 as «מַעֲשֵׂה יְדֵיכֶם», addressed to the hearers.
- **What would settle it.** Reading the scholarly argument for the other reading from a source in the library (none held; citation needed).

### R02-108. Textual matters of Haggai: 1:15 with 2:1; 2:5a lacking in the Greek; the Greek pluses at 2:9 and 2:14

- **Books and records.** Haggai Hag.ho.7 (Hag.str.2; Hag.exp.10; notes, step 3; Hag.L.a2, Hag.2.1b>L3). Rule: R02-009.
- **Positions.** The Masoretic Text, the fixed edition, is followed and the Greek recorded. Rahlfs lacks 2:5a and adds pluses at 2:9 and 2:14; the plus at 2:14 has the wording of Amos 5:10 (Hag.ho.7).
- **What would settle it.** For the word studies and the link families: whether a link from 2:5a, which the Greek lacks, should be marked as resting on the Hebrew alone (R02-009).

### R02-109. Two Matthew links to Haggai

- **Books and records.** Haggai Hag.ho.8 (running log 8, 9); Matthew Matt.1.2b>L4, Matt.28.16b>P3-L1; Matthew queue.jsonl, the entries of 2026-12-29.
- **Positions.** Neither is shown by wording particular to Haggai; both should be observations, or their far ends should be moved (Hag.ho.8). The queue entries set out the case.
- **What would settle it.** The Matthew analyst's re-reading, or the council if the two analysts disagree.

### R02-110. The promise to Zerubbabel (Haggai 2:23): the person, the line, or both

- **Books and records.** Haggai Hag.ho.9 (Hag.2.20b; Hag.rd.4; Hag.concept.15). Related: R02-022 (Jer 22:24-30).
- **Positions.** Undecided. The text names Zerubbabel himself and gives no time for «בַּיּוֹם הַהוּא». The reversal of Jer 22:24 concerns a line («הוּא וְזַרְעוֹ», Jer 22:28, 30), and Ps 78:70 concerns David; the text's own addressee is the man. Later Scripture names Zerubbabel in the line of Jesus (Matt 1:12-13; Luke 3:27) but neither cites the promise nor states its fulfilment (Hag.ho.9).
- **What would settle it.** The concept study of YHWH's chosen servant of David's line, read in the order of writing, with Zech 3:8, 4:6-10 and 6:12-13.

### R02-111. Haggai 2:9 and Jeremiah 14:13: peace "in this place"

- **Books and records.** Haggai Hag.ho.10 (Hag.L.obs.7).
- **Positions.** Observation only. The wording «אֶתֵּן ... שָׁלוֹם ... בַּמָּקוֹם הַזֶּה» is shared, in the first person, but the text does not show that Haggai answers Jeremiah's report of the false prophets; the speakers differ (false prophets claiming YHWH's word, and YHWH himself) (Hag.ho.10).
- **What would settle it.** The link families: whether the phrase belongs to a family of promises of peace in "this place" (Jer 7:3, 7; 14:13; 33:6-9).

### R02-112. The direction of the links between Haggai and Zechariah

- **Books and records.** Haggai Hag.ho.11 (Hag.L.r5, Hag.L.r6; Zechariah queue.jsonl, the entries of 2026-12-29; Zech.8.9b>L0-L2). Rule: R02-002.
- **Positions.** Zechariah is later, and the links between them point from Zechariah to Haggai: Zech 1:1 dates Zechariah's first word to the eighth month of Darius' second year, after Hag 1:1 and 2:1, and Zech 8:9 looks back to the words of the prophets "on the day" of the founding (Hag.ho.11).
- **What would settle it.** The Zechariah analyst's reading (the Zechariah records hand on no contrary position).

### R02-113. «מִן־הַיּוֹם הַזֶּה וָמָעְלָה» (Haggai 2:15, 18): forward or backward

- **Books and records.** Haggai Hag.ho.12 (Hag.exp.17; Hag.ws.17).
- **Positions.** Undecided: forward, as in 1 Sam 16:13 and 30:25 and in 2:19; backward, by the context of 2:15-17 (Hag.ho.12).
- **What would settle it.** The word study of מַעְלָה with מִן and a time.

## Zechariah

The other matters of Zechariah are gathered into R02-001 (H-Zech-01), R02-005 (H-Zech-14), R02-007 (H-Zech-13), R02-016 (H-Zech-06), R02-017 (H-Zech-07), R02-018 (H-Zech-04, H-Zech-05) and R02-096 (H-Zech-02).

### R02-114. Hadad-rimmon in the plain of Megiddo (Zechariah 12:11)

- **Books and records.** Zechariah H-Zech-03 (Zech.12.10b>L3; referents Zech.P3.ref.14; 2Chr.35.20a; 2Kgs.23.29a).
- **The matter.** The mourning in Jerusalem is compared with the mourning of Hadad-rimmon in the plain of Megiddo.
- **Positions.** Two readings, the relation kept as an observation (H-Zech-03): (1) the mourning for Josiah, killed at Megiddo, which 2 Chr 35:25 says became a custom of laments; (2) the name of a god: Rimmon is the god of Damascus (2 Kgs 5:18), and Hadad a Syrian divine and royal name (1 Kgs 15:18 «בֶּן־הֲדַד»). The direction between 2 Chronicles and Zechariah is open; 2 Kings is earlier but records no mourning.
- **Support.** 2 Chr 35:24-25 «וְכָל־יְהוּדָה וִירוּשָׁלִַם מִתְאַבְּלִים עַל־יֹאשִׁיָּהוּ».
- **What would settle it.** Evidence from material remains or early writers for a place Hadad-rimmon near Megiddo, or for a rite of that name (citation needed).

### R02-115. The shepherd struck in Zechariah 13:7

- **Books and records.** Zechariah H-Zech-08 (Zech.13.7a, Zech.11.4b, Zech.11.15a; readings Zech.P3.reading.2; structure Zech.P3.struct.10).
- **The matter.** Whether the shepherd struck is the good shepherd of 11:4-14 or the worthless shepherd of 11:15-17.
- **Positions.** He is YHWH's own shepherd, the man who is YHWH's fellow, whose striking leads to the refining of a people who are YHWH's; the worthless shepherd is never called YHWH's fellow (H-Zech-08).
- **Support.** 13:7 «רֹעִי ... גֶּבֶר עֲמִיתִי»; 13:9 «עַמִּי הוּא»; Matt 26:31 and Mark 14:27 apply the verse to Jesus.
- **What would settle it.** The concept council's study of the shepherd in Zechariah, with Ezek 34 and the Gospel uses. (The record states one position; the other reading, the worthless shepherd, is named as the alternative it rejects.)

### R02-116. The pierced one of Zechariah 12:10

- **Books and records.** Zechariah H-Zech-09 (Zech.12.10b; readings Zech.P3.reading.1; John.19.31a; Rev.1.7a>L2). Related: Revelation Rev.P3.H03.
- **The matter.** The edition reads «אֵלַי» ("to me whom they pierced"), a minority reading «אֵלָיו»; the Greek of Rahlfs reads «κατωρχήσαντο» ("they danced in triumph"), where John 19:37 has «ἐξεκέντησαν».
- **Positions.** The edition's «אֵלַי» is read: YHWH speaks, the pierced one is joined to the speaker, and he is mourned in the third person. John and Revelation follow the Hebrew sense "pierced", not the Greek of Rahlfs (H-Zech-09).
- **Support.** The edition's text; Num 25:8 and Zech 13:3 for «דָּקַר».
- **What would settle it.** A reading of the textual evidence for 12:10 from a source in the library (citation needed for the minority reading «אֵלָיו»: the apparatus of BHS, not in the library), and the council's study of the pierced one.

### R02-117. The crown and the Branch (Zechariah 6:11-14)

- **Books and records.** Zechariah H-Zech-10 (Zech.6.9b; readings Zech.P3.reading.5; word-senses Zech.P3.sense.8, 9). Related: Isaiah Isa.P3.H07 (צֶמַח יְהוָה in Isa 4:2).
- **The matter.** Whether the Branch is Zerubbabel; whether «וְהָיָה כֹהֵן עַל־כִּסְאוֹ» makes one person or two; who "the two" are.
- **Positions.** Not settled. The text does not name the Branch; in 3:8 he is still to come; the crown is set on the priest; 6:13 may join king and priest in one person, and the Greek makes two (H-Zech-10).
- **Support.** Zech 3:8 «הִנְנִי מֵבִיא»; 4:9 Zerubbabel builds; 6:12-13 the Branch builds and rules; Rahlfs 6:13 «ὁ ἱερεὺς ἐκ δεξιῶν αὐτοῦ».
- **What would settle it.** The council's study of the Branch, kingship and priesthood across Jeremiah, Zechariah and the New Testament (Heb 7).

### R02-118. The one sent in Zechariah 2:12-15, 4:9 and 6:15

- **Books and records.** Zechariah H-Zech-11 (Zech.2.10a, Zech.2.14a, Zech.4.8a, Zech.6.9b; readings Zech.P3.reading.3).
- **Positions.** Open. In 4:9 and 6:15 the prophet is the one sent. In 2:12-15 the speaker who comes and dwells in Zion and is sent by YHWH of hosts is hard to take as the prophet (H-Zech-11).
- **Support.** The same formula in four places; 2:12 «אַחַר כָּבוֹד שְׁלָחַנִי»; 2:14-15 «וְשָׁכַנְתִּי בְתוֹכֵךְ ... כִּי־יְהוָה צְבָאוֹת שְׁלָחַנִי אֵלָיִךְ».
- **What would settle it.** The concept council's study of the one sent by YHWH and of YHWH's dwelling among his people.

### R02-119. The date of Zechariah 9-14 in the reference of facts

- **Books and records.** Zechariah H-Zech-12 (reference of facts, the Zechariah entry; referents Zech.P3.ref.12).
- **The matter.** Zech 1:1, 1:7 and 7:1 date chapters 1-8 only (520-518 BC). Chapters 9-14 carry no date, and the reference itself lists Zechariah among "Books where the testimony is unclear".
- **Positions.** The book's heading (1:1) covers the whole as the word to Zechariah, so 9-14 is treated as part of the book with the book's range; the mention of «יָוָן» (9:13) does not date the passage (H-Zech-12).
- **What would settle it.** A decision by whoever keeps the reference of facts on whether an undated part of a dated book is given the book's range.

### R02-120. Zechariah 3:2 and Jude 9: "the LORD rebuke you"

- **Books and records.** Zechariah H-Zech-15 (Zech.3.1b; readings Zech.P3.reading.4; Jude.1.9a). Related: R02-015 (the tradition of Michael and the body of Moses), R02-223 (κύριος in Jude 9).
- **The matter.** The edition names YHWH as the speaker of «יִגְעַר יְהוָה בְּךָ» (3:2), in a scene where the angel of YHWH presides. Jude 9 gives the same words to Michael in a different dispute.
- **Positions.** No ground at the Zechariah end to change the Jude link (H-Zech-15).
- **Support.** Rahlfs «ἐπιτιμήσαι κύριος ἐν σοί»; Jude 9 «Ἐπιτιμήσαι σοι κύριος».
- **What would settle it.** The Jude analyst's reading of Jude 9 and its source.

## Esther

The other matters of Esther are gathered into R02-001 (H-Esth-06), R02-005 (H-Esth-03), R02-013 (H-Esth-07) and R02-014 (H-Esth-11).

### R02-121. Whether "from another place" (Esther 4:14) and the turning about of the book (9:1, 22) speak of God, in a book whose Hebrew does not name God

- **Books and records.** Esther H-Esth-01 (Esth 4:14, 6:1, 9:1, 9:22; Esth.P3.sense.3, sense.18; Esth.P3.struct.16; Esth.P3.reading.2; synopses Esth.4.13a, Esth.6.1a, Esth). Comparable question in another book: Song of Songs H-Song-04.
- **Positions.** Only what the Hebrew says is written: relief would come from another place, the king's sleep fled, the matter was turned about, and no agent is named. The silence is recorded as a fact of the Hebrew text, and the reading that God is meant as a reading. The Greek book names God (6:13 «ὅτι θεὸς ζῶν μετ᾽ αὐτοῦ»; Additions C and D), and Josephus reads the story as God's providence; these are lower tiers and may illuminate but not overrule the Hebrew (H-Esth-01).
- **Support.** The Hebrew text; the CCAT Greek text and Josephus, Antiquities 11.6 (Whiston's English, library copy).
- **What would settle it.** The concept council's judgement on whether a concept of God's unseen governance can be named from Esther; it would have to rest on other books (Gen 45:5-8; 50:20; Prov 16:33; 21:1) joined to Esther by demonstrated links, not by the reading alone.

### R02-122. What the wording contacts with the Joseph narrative mean

- **Books and records.** Esther H-Esth-02 (Esth.P3.struct.15; Esth.2.1a>L0, Esth.3.3a>L0, Esth.3.10a>L0, Esth.6.10a>L1, Esth.8.1a>L1, Esth.8.3a>L0; Esth.P3.reading.3).
- **Positions.** The set is demonstrated: six wording contacts, each found only in Esther and the Joseph narrative, so the book's design sets Mordecai and Esther beside Joseph in a foreign court. What the author means by it is not stated. In Genesis God is named as the one who sent Joseph ahead to keep a people alive (Gen 45:5-8; 50:20); the set may invite the hearer to read Esther in that light, but Esther does not make it (H-Esth-02).
- **Support.** The links held in links.jsonl; the uniqueness of each sequence checked by a search of the edition.
- **What would settle it.** The council's decision whether the concept "favour at a foreign court" should include the Genesis statement of God's purpose, or only the pattern.

### R02-123. Those who "made themselves Jews" (Esther 8:17) and "joined themselves" to them (9:27)

- **Books and records.** Esther H-Esth-04 (Esth.P3.sense.6; Esth.P3.expr.26, expr.27; Esth.P3.reading.6; Esth.P3.obs.zech8; Esth.P3.corr.4).
- **Positions.** The text says that many of the peoples made themselves Jews for fear, and that the Jews bound on themselves, their seed and all who joined them the keeping of Purim; it does not say whether these were converts or what joining meant. The cluster of Zech 8:19-23 (fasts turned to feasts, truth and peace, the nations taking hold of "a Jewish man") is notable, but each element is common, so it is an observation and not a link (H-Esth-04).
- **Support.** The Hebrew; the Greek «περιετέμοντο καὶ ιουδάιζον» (a reading); Isa 14:1 and 56:3-6 for the verb לוה in the niphal.
- **What would settle it.** The council's decision whether "those who joined themselves to the Jews" is one concept with Isa 56:3-6 and Zech 2:15, which use the same verb, by links that the readers of those books demonstrate.

### R02-124. Which fasts "the matters of the fasts and their cry" (Esther 9:31) refers to

- **Books and records.** Esther H-Esth-05 (Esth.P3.sense.9; Esth.P3.corr.5; Esth.9.29a>L1, removed).
- **Positions.** The referent is not stated: the fasts of 4:1-3 and 4:16, or standing fasts the Jews had already established (compare Zech 7:3-5; 8:19) (H-Esth-05).
- **What would settle it.** A reading of the earliest Jewish reception of 9:31 (Megillah, the Targums) and of the Greek, as readings, not proofs (citation needed for Megillah and the Targums: not in the library).

### R02-125. Whether Mordecai or Kish was exiled with Jeconiah (Esther 2:6)

- **Books and records.** Esther H-Esth-08 (Esth.P3.sense.1; Esth.P3.corr.3).
- **Positions.** The grammar does not decide it. Chronology makes Mordecai unlikely (he would be more than 118 years from the exile by 2:16), but the text does not give his age (H-Esth-08).
- **Support.** The Hebrew of 2:5-6; 2 Kgs 24:15; the reference of facts.
- **What would settle it.** Nothing in Scripture settles it; the records should state the ambiguity and decide nothing.

### R02-126. «כִּי אֵין הַצָּר שֹׁוֶה בְּנֵזֶק הַמֶּלֶךְ» (Esther 7:4b)

- **Books and records.** Esther H-Esth-09 (Esth.P3.sense.5; synopsis Esth.7.3a).
- **Positions.** Two readings, both recorded: "the adversary could not make good the king's loss", or "the distress would not have been worth the king's trouble". The Greek takes צָר as a person («ὁ διάβολος») (H-Esth-09).
- **Support.** The Hebrew of 3:8, 5:13, 7:4, 7:6; the Aramaic נזק in Ezra 4 and Dan 6; the CCAT Greek.
- **What would settle it.** Not settled by the text; a lexical study of נֵזֶק (citation needed: critical lexical sources).

### R02-127. Whether "children and women" in Esther 8:11 are of the attackers or of the Jews

- **Books and records.** Esther H-Esth-10 (Esth.P3.sense.8; synopsis Esth.8.9b; Esth 3:13).
- **Positions.** The syntax allows both. The account of the fighting names only men killed and says the Jews took no plunder; the text does not show that the permission concerning children and women was used (H-Esth-10).
- **Support.** The Hebrew of 8:11, 3:13, 9:6-16.
- **What would settle it.** Not settled by the text; the synopsis and claim should not decide it.

## Malachi

The other matters of Malachi are gathered into R02-001 (Mal.ho.1), R02-007 (Mal.ho.11), R02-018 (Mal.ho.2) and R02-090 (Mal.ho.3).

### R02-128. "My messenger", "the Lord", "the messenger of the covenant" (Malachi 3:1) and Elijah (3:23), with John 1:21 and Matthew 11:14; 17:12

- **Books and records.** Malachi Mal.ho.4 (titles; word-senses Mal.ws.8; structure Mal.str.5; readings Mal.rd.17; the incoming links of the Matthew, Mark, Luke and John analysts on Mal.3.1a, Mal.3.23a).
- **The matter.** Within Malachi, the identity of the figures of 3:1 and 3:23 and their relation; in the Gospels, John the Baptist is identified with the messenger and with Elijah (Mark 1:2; Matt 11:10, 14; 17:12-13; Luke 1:17, 76; 7:27), while John 1:21 has John deny that he is Elijah.
- **Positions.** Within Malachi: the messenger who clears the way is sent before YHWH; the Lord who comes to his temple is YHWH («הָאָדוֹן», "his temple", "before me"); whether the messenger of the covenant is the Lord himself or another figure is undecided; 3:23 names the forerunner Elijah with the same sending formula but does not say that he is the messenger of 3:1. The analyst's position on the Gospels: John is not Elijah in person (John 1:21) but the one who comes in Elijah's spirit and power (Luke 1:17), and so fulfils Mal 3:23 (Matt 11:14); the council should weigh it with the Gospel analysts (Mal.ho.4).
- **Support.** Mal 3:1 «הִנְנִי שֹׁלֵחַ מַלְאָכִי»; 3:23 «הִנֵּה אָנֹכִי שֹׁלֵחַ לָכֶם אֵת אֵלִיָּה הַנָּבִיא»; Matt 11:14 «εἰ θέλετε δέξασθαι»; Luke 1:17 «ἐν πνεύματι καὶ δυνάμει Ἠλίου»; John 1:21 «Οὐκ εἰμί».
- **What would settle it.** A council judgement on the concept "the messenger sent before YHWH", with the analysts of the Gospels.

### R02-129. The text and sense of Malachi 2:15-16

- **Books and records.** Malachi Mal.ho.5 (word-senses Mal.ws.7, Mal.ws.21; expressions; pass1/audit/findings/Mal-01.json, 4QXIIa; Deut 24:1-4, Mal.L.a11). Rule: R02-009.
- **Positions.** Undecided between the Masoretic reading (YHWH hates sending away) and the Greek (if one hates and sends away); both condemn the sending away of the wife of youth. 2:15 «וְלֹא־אֶחָד עָשָׂה וּשְׁאָר רוּחַ לוֹ» is obscure, and no claim is made on its sense beyond the command that follows (Mal.ho.5).
- **Support.** MT «כִּי־שָׂנֵא שַׁלַּח»; Rahlfs «ἀλλὰ ἐὰν μισήσας ἐξαποστείλῃς»; Deut 24:3 «וּשְׂנֵאָהּ ... וְשִׁלְּחָהּ».
- **What would settle it.** Reading the edition of 4QXIIa, which the Pass 1 audit names (citation needed: DJD XV, not in the library index); a word study of שׂנא with שׁלח.

### R02-130. Are the God-fearers of Malachi 3:16 the speakers of 3:13-15?

- **Books and records.** Malachi Mal.ho.6 (referents; expressions Mal.exp.34).
- **Positions.** The Hebrew «אָז נִדְבְּרוּ יִרְאֵי יְהוָה» more naturally marks a new and different speaking, and YHWH's answer in 3:16-18 treats the God-fearers as distinct from those who said that serving God is futile; the Greek «ταῦτα κατελάλησαν οἱ φοβούμενοι τὸν κύριον» makes them the speakers of 3:14-15. The Hebrew sense is held more probable but left open (Mal.ho.6).
- **Support.** «אָז» with a new subject; 3:18 «בֵּין עֹבֵד אֱלֹהִים לַאֲשֶׁר לֹא עֲבָדוֹ».
- **What would settle it.** A word study of נִדְבַּר and of אָז introducing speech; the Greek translator's reading weighed by a text critic.

### R02-131. The time and meaning of Malachi 1:11, and its outside readings

- **Books and records.** Malachi Mal.ho.7 (word-senses Mal.ws.5; readings Mal.rd.19; corrections Mal.corr.2).
- **Positions.** Undecided between present and future. The verse states that YHWH's name is great among the nations and that his worship is not bound to the priests who despise it. The early Christian reading of 1:11 as the church's offering is an outside reading (Mal.ho.7).
- **Support.** Hophal participles in nominal clauses; Rahlfs «δεδόξασται ... προσάγεται»; 1:14 «וּשְׁמִי נוֹרָא בַגּוֹיִם». The Didache 14 and Justin, Dialogue 41 (citation needed: editions not in the library index).
- **What would settle it.** A council judgement with Zeph 3:9-10, Isa 19:19-21, Zech 14:16 and John 4:21-23 taken together.

### R02-132. «מַלְאָכִי» in Malachi 1:1: the prophet's name, or the title "my messenger"

- **Books and records.** Malachi Mal.ho.8 (word-senses Mal.ws.3; titles; referents Mal.ref.1; authorship/audit/Mal.json).
- **Positions.** Undecided. The heading gives no father, place or date; the Greek renders a common noun («ἀγγέλου αὐτοῦ», Rahlfs); a name formed on מַלְאָךְ is possible (Mal.ho.8).
- **Support.** 1:1 «בְּיַד מַלְאָכִי»; 3:1 «הִנְנִי שֹׁלֵחַ מַלְאָכִי». The Targum's identification of the prophet with Ezra is reported in secondary literature (citation needed: an edition of Targum Jonathan to the Prophets; not read).
- **What would settle it.** The authorship record and a council decision; the reading of the Targum from an edition.

### R02-133. Possible New Testament uptakes of Malachi not made links: 1 Peter 2:9 and Luke 1:78

- **Books and records.** Malachi Mal.ho.9 (readings; the 1 Peter and Luke analysts).
- **Positions.** Observations only. 1 Peter draws openly on Exod 19:6 and Isa 43:20-21, and its «εἰς περιποίησιν» shares a word with Mal 3:17 (Rahlfs); Luke 1:78 «ἀνατολή» shares one root with Mal 3:20 (Rahlfs «ἀνατελεῖ»); the shared wording is too slight to show that the later text takes up Malachi (Mal.ho.9).
- **What would settle it.** The 1 Peter and Luke analysts' judgement of their own passages. (Neither analyst hands on a contrary position.)

### R02-134. YHWH's love and hatred (Malachi 1:2-3) and Paul's reading in Romans 9:13

- **Books and records.** Malachi Mal.ho.10 (word-senses Mal.ws.1; readings Mal.rd.2; the Romans analyst, Rom 9:10-13; Gen 25:23; 29:30-31).
- **Positions.** Election and rejection shown in history, with both elements: the choice of Jacob and the lasting judgement on Edom. Paul reads the choice as made before the brothers were born or had done good or evil (Mal.ho.10).
- **Support.** Mal 1:4 «וְהָעָם אֲשֶׁר־זָעַם יְהוָה עַד־עוֹלָם»; Gen 29:31 «כִּי־שְׂנוּאָה לֵאָה»; Rom 9:11 «μήπω γὰρ γεννηθέντων».
- **What would settle it.** A council judgement on the concept of election, with the Romans and Genesis analysts.

## Ezra

The other matters of Ezra are gathered into R02-001 (Ezra.ho.2), R02-090 (Ezra.ho.1, with R02-097 and R02-018) and R02-104 (Ezra.ho.3).

### R02-135. "The king of Assyria" (Ezra 6:22)

- **Books and records.** Ezra Ezra.ho.4 (referents; synopses Ezra.6.19b).
- **Positions.** The phrase stands in the text for the Persian king (Darius) and is recorded as the text has it; it may name the ruler of the lands of the former Assyrian empire, as the one who now holds what Assyria held (Ezra.ho.4).
- **Support.** Ezra 6:22 «וְהֵסֵב לֵב מֶלֶךְ־אַשּׁוּר עֲלֵיהֶם»; Neh 9:32 «מִימֵי מַלְכֵי אַשּׁוּר עַד הַיּוֹם הַזֶּה» joins the Assyrian kings to the present oppressors.
- **What would settle it.** Not to be harmonised; a later analyst of Nehemiah may compare Neh 9:32.

### R02-136. Which Artaxerxes (Ezra 4:7-23; 7:1)

- **Books and records.** Ezra Ezra.ho.5 (referents; reference of facts).
- **Positions.** The book places Ezra "after these things" (7:1) and in the seventh year of Artaxerxes (7:7-8); the reference gives 458 BC, that is Artaxerxes I, and is followed. Ezra 4:7-23 is placed under the same king by its letter, before Ezra's return or after it, which the text does not say (Ezra.ho.5).
- **Support.** Ezra 7:1, 7-8; Neh 2:1 (the twentieth year of Artaxerxes) with Neh 8 and 12:26, 36 placing Ezra in Nehemiah's time.
- **What would settle it.** The reference of facts as it stands; the record asks nothing further for this pass.

### R02-137. The pointing «אֲדֹנָי» in Ezra 10:3

- **Books and records.** Ezra Ezra.ho.6 (word-senses Ezra.ws.15; pass1 audit Ezra-01).
- **Positions.** Undecided between "the Lord" and "my lord" (Ezra) (Ezra.ho.6).
- **Support.** The pointing; the parallel "those who tremble at the command of our God".
- **What would settle it.** A judgement on the pointing by those who study the Masoretic tradition (citation needed).

### R02-138. «עָמְדוּ עַל־זֹאת» (Ezra 10:15)

- **Books and records.** Ezra Ezra.ho.7 (word-senses Ezra.ws.16).
- **Positions.** Undecided between opposition and oversight; «אַךְ» marks an exception, and עָמַד עַל can mean either (Ezra.ho.7).
- **What would settle it.** Not settled by the text.

### R02-139. The last clause of Ezra 10:44

- **Books and records.** Ezra Ezra.ho.8 (word-senses Ezra.ws.27; corrections Ezra.corr.2).
- **Positions.** Undecided; the matrix claim is corrected to say so. The verb שׂים is not used of bearing elsewhere (Ezra.ho.8).
- **What would settle it.** A study of the textual witnesses, with 1 Esdras as an outside reading, not Scripture.

### R02-140. The totals of Ezra 1:9-11 and 2:64

- **Books and records.** Ezra Ezra.ho.9 (referents; Neh 7:66).
- **Positions.** Recorded as the text has them: the vessels counted (2,499) against the total 5,400; the sum of the list against 42,360. Not resolved or harmonised (Ezra.ho.9).
- **Support.** Ezra 1:11 «כָּל־כֵּלִים ... חֲמֵשֶׁת אֲלָפִים וְאַרְבַּע מֵאוֹת»; 2:64.
- **What would settle it.** Not settled by the text; to be kept as recorded. Related: R02-088 (numbers in parallel accounts).

### R02-141. Zechariah "son of Iddo" (Ezra 5:1; 6:14) and "son of Berechiah son of Iddo" (Zechariah 1:1)

- **Books and records.** Ezra Ezra.ho.10 (referents; Zechariah).
- **Positions.** Recorded: Ezra names Zechariah by his grandfather, a common use of בַּר / בֶּן; not a contradiction to be harmonised (Ezra.ho.10).
- **Support.** Zech 1:1, 7; Neh 12:4, 16 (Iddo among the priests of the return).
- **What would settle it.** The Zechariah analyst's record of the referent. Related: R02-017.

### R02-142. The kind of the relation between Nehemiah 9:33 and Ezra 9:13, 15

- **Books and records.** Ezra Ezra.ho.11 (Nehemiah queue.jsonl, the first entry of the Ezra analyst; pass2 Ezra outbound notes). Rule: R02-007.
- **Positions.** (1) A link, an allusion from Nehemiah to Ezra: Neh 9:33 joins the two phrases of Ezra's prayer in one sentence, in a prayer of the same assembly (the Pass 3 Ezra analyst); (2) an observation (Pass 2) (Ezra.ho.11).
- **What would settle it.** The Nehemiah analyst's judgement from the later end. (The Nehemiah handed-on records do not take up this entry.)

### R02-143. The identifiers of the added links in Ezra's records

- **Books and records.** Ezra Ezra.ho.12 (readings; links).
- **Positions.** readings.jsonl (step 3) names the added links Ezra.L.new.1-10; links.jsonl gives the same links the identifiers Ezra.L.a1-a10, in the same order, and each added record says which "new" name it carries. Recorded so that a reader can map one to the other (Ezra.ho.12).
- **What would settle it.** Nothing; the record asks no decision. It is entered because every handed-on matter is gathered into the register.

## Nehemiah

The other matters of Nehemiah are gathered into R02-001 (Neh.ho.3), R02-005 (Neh.ho.2) and R02-090 (Neh.ho.1).

### R02-144. The speaker of the prayer of Nehemiah 9:6-37

- **Books and records.** Nehemiah Neh.ho.4 (running log entry on 9:6; pass1 speakers). Rule: R02-009.
- **Positions.** In the Masoretic Text the prayer follows the Levites' call (9:5) with no new speaker, so the Levites speak; the Greek of 2 Esdras 19:6 begins «καὶ εἶπεν Εσδρας», making Ezra the speaker. The Hebrew is read and the variant recorded (Neh.ho.4).
- **What would settle it.** The textual judgement of the council; it does not change the content of the prayer.

### R02-145. Nehemiah 9:17: «בְּמִרְיָם» against the Greek «ἐν Αἰγύπτῳ», and «אֱלוֹהַּ סְלִיחוֹת» against «θεὸς ἐλεήμων»

- **Books and records.** Nehemiah Neh.ho.5 (Neh.ws.18; Neh.L.new.4; Num 14:4). Rule: R02-009.
- **Positions.** The Hebrew is read. The Greek "in Egypt" agrees with Num 14:4 («נִתְּנָה רֹאשׁ וְנָשׁוּבָה מִצְרָיְמָה») and may reflect בְּמִצְרַיִם; the Hebrew "in their rebellion" fits the context of 9:16-17. Undecided which is earlier (Neh.ho.5).
- **What would settle it.** The textual judgement of the council.

### R02-146. The sense of «מְפֹרָשׁ» (Nehemiah 8:8)

- **Books and records.** Nehemiah Neh.ho.6 (Neh.ws.1; Neh.exp.31).
- **Positions.** Undecided between "distinctly" and "with translation or explanation" (Neh.ho.6).
- **What would settle it.** The word studies; the Aramaic use of Ezra 4:18, and the practice of reading with translation in later Jewish sources (citation needed: not in the library).

### R02-147. The genitive of «חֶדְוַת יְהוָה» (Nehemiah 8:10)

- **Books and records.** Nehemiah Neh.ho.7 (Neh.ws.3; Neh.exp.34).
- **Positions.** Read as joy given by YHWH (12:43, "God made them rejoice"); YHWH's own joy in his people is possible. The Greek lacks the phrase (Neh.ho.7).
- **What would settle it.** The concept council, for the concept "joy".

### R02-148. The sense of «וּבְכָל־זֹאת» (Nehemiah 10:1)

- **Books and records.** Nehemiah Neh.ho.8 (Neh.ws.5).
- **Positions.** Undecided between "because of all this" and "in spite of all this" (Neh.ho.8).
- **What would settle it.** The word studies.

### R02-149. Whose "lords" the nobles of Tekoa refused to serve (Nehemiah 3:5)

- **Books and records.** Nehemiah Neh.ho.9 (Neh.ws.8; Neh.exp.10).
- **Positions.** Undecided between God (a plural of majesty) and the human overseers (Neh.ho.9).
- **What would settle it.** The word studies.

### R02-150. «אִישׁ שִׁלְחוֹ הַמָּיִם» (Nehemiah 4:17)

- **Books and records.** Nehemiah Neh.ho.10 (Neh.exp.57; Neh.ws.9).
- **Positions.** Obscure; the Greek lacks it; no sense is adopted; the Vulgate was not read (Neh.ho.10).
- **What would settle it.** The textual judgement of the council.

### R02-151. Persons of uncertain identity in Nehemiah

- **Books and records.** Nehemiah Neh.ho.11 (Neh.ref.9, ref.26, ref.27).
- **The matter.** The king whose command governed the singers (11:23); Darius the Persian (12:22); Jonathan (12:11) and Johanan (12:22-23) in the high-priestly line; whether Eliashib the priest over the chambers (13:4) is Eliashib the high priest (3:1; 13:28).
- **Positions.** The text does not decide; recorded as undecided referents (Neh.ho.11).
- **What would settle it.** The referent studies.

### R02-152. The source of John 6:31, "bread from heaven he gave them to eat"

- **Books and records.** Nehemiah Neh.ho.12 (Neh.rd.2; John John.6.30a>L3).
- **Positions.** The citation is of mixed form, as the John analyst also judges: Neh 9:15 («לֶחֶם מִשָּׁמַיִם נָתַתָּה לָהֶם») and Ps 78:24 («וּדְגַן־שָׁמַיִם נָתַן לָמוֹ») are both near, and Exod 16:4, 15 stand behind both (Neh.ho.12).
- **What would settle it.** The link-family analysts.

### R02-153. 2 Maccabees 1:18-36 (Nehemiah and the fire of the altar)

- **Books and records.** Nehemiah Neh.ho.13 (running log).
- **Positions.** Outside Scripture; consulted as a writing of a later period only, and not used for meaning (Neh.ho.13).
- **What would settle it.** Nothing is required in this pass. Entered because every handed-on matter is gathered into the register.

## James

The other matters of James are gathered into R02-001 (H-Jas-01), R02-003 (H-Jas-02, H-Jas-04, H-Jas-12), R02-004 (H-Jas-05), R02-011 (H-Jas-21) and R02-071 (H-Jas-06).

### R02-154. James 2:14-26 beside Romans 3:27-4:25 and Galatians 2:16-3:9, and the senses of δικαιόω and πίστις

- **Books and records.** James H-Jas-03 (links Jas.P3.link.h3, Jas.2.21b>L5 to Rom 4; Jas.P3.link.h4, Jas.2.21b>L6 to Gal 3:6; word-senses Jas.P3.sense.13, sense.14; readings Jas.P3.reading.5; corrections Jas.P3.corr.5); Galatians Gal.P3.H012 (Gal.3.6a>L4, removed; Jas.2.21b, inbound). Rule: R02-003.
- **The matter.** James and Romans share the form of Gen 15:6 (δέ; Ἀβραάμ, against the Septuagint's καί and Ἀβράμ) and the words ἐξ ἔργων ἐδικαιώθη; Galatians quotes Gen 15:6 in another construction. Whether James answers Paul's use of Gen 15:6, and in what senses each uses δικαιόω, πίστις and ἔργα, is not settled.
- **Positions.**
  1. In James the verdict of 2:21-25 is God's: the scripture is fulfilled and Abraham is called God's friend. James's works are the offering of Isaac and Rahab's reception of the messengers; Romans's works are the works of the law before which Abraham was reckoned righteous; James's faith in 2:14-19 is a faith said and not done, which the demons share. Neither letter refers to the other, and their dates overlap (H-Jas-03).
  2. Undecided whether James answers Paul; both quote Gen 15:6 in the same Greek form, James names no letter, and the order of the two is not given (Gal.P3.H012).
- **Support.** The Greek of the three texts; Gen 15:6 and 22:9 checked in CCAT Rahlfs.
- **What would settle it.** A study of the concept across Genesis 15 and 22, James, Romans and Galatians by the concept council, with the senses of δικαιόω, πίστις and ἔργα decided at each place by reading (H-Jas-03); the James analyst's judgement and the concept study of faith and works (Gal.P3.H012).

### R02-155. The source, subject and sense of James 4:5

- **Books and records.** James H-Jas-07 (word-senses Jas.P3.sense.22; corrections Jas.P3.corr.4; synopses Jas.4.4a). Rule for the source: R02-011.
- **The matter.** James introduces the words as scripture («ἡ γραφὴ λέγει»), but no text of the Old Testament has them.
- **Positions.** Undecided between two readings (H-Jas-07): (a) God yearns jealously over the spirit he made to dwell in us, which fits the image of adultery in 4:4 and Exod 20:5; 34:14; (b) the spirit that dwells in us yearns enviously, which fits 4:1-2. Whether 4:5 is one sentence or two questions bears on it; 4:6 «μείζονα δὲ δίδωσιν χάριν» favours (a) slightly.
- **Support.** The Greek; Exod 20:5 and 34:14 checked in Rahlfs («θεὸς ζηλωτής»). Hermas, Mandate 3.1 bears on κατῴκισεν with πνεῦμα (citation needed: not in the library).
- **What would settle it.** A study of φθόνος and ἐπιποθέω in the Greek Old Testament and the writings of the period, and of the jealousy of God as a concept across Scripture.

### R02-156. James 5:6b «οὐκ ἀντιτάσσεται ὑμῖν»: statement or question, and its subject

- **Books and records.** James H-Jas-08 (word-senses Jas.P3.sense.29; referents Jas.P3.ref.13; titles Jas.P3.title.12; synopses Jas.5.1a).
- **Positions.** Three readings stay open (H-Jas-08): (a) a statement, the righteous one does not resist them; (b) a question with the righteous one as subject; (c) a question with God as subject, "does he not oppose you?", taking up 4:6 «ὁ θεὸς ὑπερηφάνοις ἀντιτάσσεται». SBLGNT prints a question mark, which favours (b) or (c) but is an editorial decision. Who the righteous one is (the righteous poor as a class, Jesus, or another) is not established by the text.
- **Support.** The verb occurs in James only at 4:6 and 5:6.
- **What would settle it.** A study of the verse with the use of ὁ δίκαιος in Wis 2:10-20 and Isa 57:1, and of the punctuation in the earliest editions and versions (citation needed).

### R02-157. Who "the twelve tribes in the dispersion" are (James 1:1)

- **Books and records.** James H-Jas-09 (referents Jas.P3.ref.4; synopses Jas.1.1a). Related: R02-186 (the hearers of 1 Peter).
- **Positions.** Not established by the text: believers from Israel scattered outside the land, or the whole people of God named as Israel scattered in the world. The letter calls Abraham "our father" (2:21), speaks of a "synagogue" (2:2), and never speaks of Gentiles (H-Jas-09).
- **What would settle it.** A study of the twelve tribes and the dispersion as a concept across Scripture (Deut 30:4; Isa 49:6; Ps 147:2; 1 Pet 1:1; Rev 7:4-8).

### R02-158. Whether the rich man of James 1:10 is a brother

- **Books and records.** James H-Jas-10 (referents Jas.P3.ref.5; synopses Jas.1.9a).
- **Positions.** Undecided. The grammar lets ὁ ἀδελφός carry over to ὁ πλούσιος, and the call to boast in his humiliation would then be an exhortation; elsewhere in James the rich are outside the brotherhood and oppress it (2:6-7; 5:1-6), and "his humiliation" would then be irony (H-Jas-10).
- **What would settle it.** A decision by reading 1:9-11 with 2:1-7 and 5:1-6, after the concept of the lowly and the rich is studied across the book.

### R02-159. James 2:1: question or command, and the construction of τῆς δόξης

- **Books and records.** James H-Jas-11 (corrections Jas.P3.corr.2; synopses Jas.2.1b; titles, "the Lord of glory"). Rule: R02-010.
- **Positions.** SBLGNT prints 2:1 as a question; other editions read a command; the rebuke is the same either way. τῆς δόξης may qualify the Lord ("our glorious Lord Jesus Christ"), stand in apposition ("Jesus Christ, the glory"), or qualify the faith; the analyst reads it with the Lord, as the nearest noun and as 1 Cor 2:8 «τὸν κύριον τῆς δόξης», without deciding the others (H-Jas-11).
- **What would settle it.** A decision by the council on the punctuation of the project's edition, and a study of the title "the Lord of glory".

### R02-160. Where the objector's words end (James 2:18-19)

- **Books and records.** James H-Jas-13 (structure Jas.P3.struct.10; synopses Jas.2.18a).
- **Positions.** Not marked by the text: the objector may say only «σὺ πίστιν ἔχεις, κἀγὼ ἔργα ἔχω», with James answering from «δεῖξόν μοι», or the objection may run on into 2:19. The argument stands either way: faith shows itself by works (H-Jas-13).
- **What would settle it.** A study of the form of the diatribe in James and in writings of the period.

### R02-161. The syntax of James 3:6

- **Books and records.** James H-Jas-14 (synopses Jas.3.6a; images, the tongue a fire).
- **Positions.** Undecided. «ὁ κόσμος τῆς ἀδικίας» may be predicate or subject of what follows, and «ἡ γλῶσσα καθίσταται ἐν τοῖς μέλεσιν ἡμῶν» may begin a new sentence. That the tongue is a fire set alight by Gehenna, which stains the whole body, is clear under every reading (H-Jas-14).
- **What would settle it.** A decision by reading, with the punctuation of the earliest editions and versions.

### R02-162. Whether «φονεύετε» (James 4:2) is meant literally

- **Books and records.** James H-Jas-15 (synopses Jas.4.1a).
- **Positions.** Undecided: killing in the conflicts of the time, or hatred named as murder, as the commandment is read in 2:11 and as Matt 5:21-22 and 1 John 3:15 do. The conjecture φθονεῖτε is not in the text and is not adopted; SBLGNT has no variant here (H-Jas-15).
- **What would settle it.** A reading of 4:1-3 with 2:11 and 5:6.

### R02-163. Whose soul is saved and whose sins are covered (James 5:20)

- **Books and records.** James H-Jas-16 (synopses Jas.5.19a; structure Jas.P3.struct.4).
- **Positions.** Undecided. «ψυχὴν αὐτοῦ» (SBLGNT, with the mark of a variant) may be the soul of the sinner turned back or of the one who turns him; the sins covered may be either's. The sinner's soul is the nearer reading, since αὐτοῦ in «ἐκ πλάνης ὁδοῦ αὐτοῦ» in the same sentence is the sinner (H-Jas-16).
- **Support.** Prov 10:12 (WLC and Rahlfs) and 1 Pet 4:8 bear on the covering of sins.
- **What would settle it.** A study of the covering of sins as a concept across Scripture, and of the variant in 5:20 (R02-010).

### R02-164. Who "the Lord" is in James where the text does not name him

- **Books and records.** James H-Jas-17 (referents Jas.P3.ref.3 and the referent of God; word-senses Jas.P3.sense.24).
- **Positions.** 1:1 and 2:1 name the Lord Jesus Christ; in 5:4 «κυρίου Σαβαώθ» is God; in 5:7-8 the coming of the Lord is probably the Lord Jesus Christ, but the text does not say so; in 5:10-11 the Lord who gave Job his end is God; in 5:14-15 "the name of the Lord" and "the Lord will raise him" are not decided; in 1:7, 3:9, 4:10, 4:15 the reference is God or not decided. The text joins God and the Lord Jesus Christ in one service (1:1) and does not mark the change of referent (H-Jas-17).
- **What would settle it.** A study of κύριος in James with the same use in the other letters, by the concept council. Related: R02-190 (1 Pet 2:13), R02-223 (Jude 9, 14), R02-257 (Heb 12:14).

### R02-165. "The good name called over you" (James 2:7)

- **Books and records.** James H-Jas-18 (referents Jas.P3.ref.3).
- **Positions.** Undecided: the name of the Lord Jesus Christ named in 2:1, or the name of God. The phrase is the Old Testament phrase for the name of the LORD called over his people (H-Jas-18).
- **Support.** Deut 28:10 and Amos 9:12 in Rahlfs («τὸ ὄνομα κυρίου ἐπικέκληταί σοι»; «ἐφ᾽ οὓς ἐπικέκληται τὸ ὄνομά μου»); Jer 14:9.
- **What would settle it.** The study of R02-164, and a study of the name called over a people across Scripture (Acts 15:17 cites Amos 9:12).

### R02-166. The sense of ἀπείραστος (James 1:13)

- **Books and records.** James H-Jas-19 (word-senses Jas.P3.sense.2).
- **Positions.** Undecided between "not temptable by evil" and "without part in evil"; the logic of the sentence favours the first slightly. The word occurs nowhere else in Scripture or in the Greek Old Testament (H-Jas-19).
- **What would settle it.** A lexical study of the word in Greek writings of the period (citation needed: BDAG and LSJ are not in the library).

### R02-167. The time of the coming of the Lord that "has drawn near" (James 5:8-9), and the time and scope of the discourses of Luke 17:20-37 and 21:5-36

- **Books and records.** James H-Jas-20 (word-senses Jas.P3.sense.24; synopses Jas.5.7b); Luke Luke.P3.H-06 (Luke.17.20a-17.34a; Luke.21.5b-21.34a; word-senses, ἡ γενεὰ αὕτη). The same question is handed on, for their own passages, by Matthew H-03, Mark Mark.P3.H-04 and Revelation Rev.P3.H09.
- **The matter.** James says that the coming of the Lord has drawn near and the judge stands at the doors, with no date or event. Luke 21:20-24 speaks of Jerusalem surrounded by armies and trodden by the nations, 21:25-28 of the Son of Man coming in a cloud, and 21:32 says that "this generation" will not pass away until all things take place.
- **Positions.**
  1. The wording of James states nearness and gives no date or event (H-Jas-20).
  2. In Luke "this generation" is the generation then living (7:31; 11:29-32, 50-51; 17:25); the text does not join or separate the fall of Jerusalem and the coming of the Son of Man in so many words (Luke.P3.H-06).
  3. An outside reading, recorded and neither adopted nor rejected: J. Stuart Russell, The Parousia (1878, tier 8), reads these verses of a coming in judgement within the lifetime of the hearers, fulfilled in the generation of AD 70 (H-Jas-20; Luke.P3.H-06). Russell's work is not in the library (citation needed).
- **Support.** Jas 5:8-9; Luke 21:32 «οὐ μὴ παρέλθῃ ἡ γενεὰ αὕτη ἕως ἂν πάντα γένηται».
- **What would settle it.** The concept study of the coming of the Lord and its nearness across the New Testament (H-Jas-20), and of the coming of the Son of Man, with the Matthew and Mark discourses (Luke.P3.H-06).

### R02-168. Who "us" are in James 1:18

- **Books and records.** James H-Jas-22 (concepts "the word of truth", "firstfruits of his creatures"; synopses Jas.1.13b). Related: R02-205 (the seed of 1 John 3:9).
- **Positions.** (1) The people God brought forth by the word, the writer and his hearers, made firstfruits of his creatures; the word is the same word that is implanted and saves (1:21); the context of 1:19-25 favours this (the analyst's reading). (2) The creation of man by the word (another reading) (H-Jas-22).
- **Support.** The Greek; Jer 2:3 checked in Rahlfs.
- **What would settle it.** A study of begetting by the word across Scripture (Deut 32:18; 1 Pet 1:23; John 1:13), by the concept council.

## Luke

The other matters of Luke are gathered into R02-001 (Luke.P3.H-12), R02-011 (H-13), R02-019 and R02-003 (H-01), R02-071 (H-19) and R02-167 (H-06).

### R02-169. Luke 22:19-20 and 1 Corinthians 11:23-25

- **Books and records.** Luke Luke.P3.H-02 (Luke.22.19a); 1 Corinthians 1Cor.P3.H02; Matthew H-18 (Matt 26:26 / 1 Cor 11:23-24, queued by the 1 Corinthians analyst). Rule: R02-003, R02-004.
- **The matter.** The wording is close («τοῦτο ποιεῖτε εἰς τὴν ἐμὴν ἀνάμνησιν»; the cup, "the new covenant in my blood"), and 1 Corinthians (AD 53-55) falls within Luke's span (AD 30-64). Luke 22:19b-20 stands in SBLGNT, and its attestation is a further question (R02-177).
- **Positions.**
  1. No direction is fixed; which text takes up the other, or whether both hand on one tradition, is left open (Luke.P3.H-02).
  2. Kept at the 1 Corinthians end with direction unsettled (1Cor.P3.H02).
  3. No link from Matthew: Matt 26:26 and 1 Cor 11:23-24 are independent reports of the Lord's words, and Paul names the Lord as the source (1 Cor 11:23) (Matthew H-18).
- **Support.** Luke 22:19 and 1 Cor 11:24 «τοῦτο ποιεῖτε εἰς τὴν ἐμὴν ἀνάμνησιν» (SBLGNT).
- **What would settle it.** A narrower date for Luke, and the textual evidence for 22:19b-20 (Luke.P3.H-02); a decision of the council on the date of Luke or on how links between overlapping books are directed (1Cor.P3.H02); the rule of R02-004 on an earlier letter and a later Gospel that carry the same words of Jesus (Matthew H-18).

### R02-170. 1 Timothy 5:18 quotes Luke 10:7 beside Deuteronomy 25:4 under "the scripture says"

- **Books and records.** Luke Luke.P3.H-03 (Luke.10.3a; 1Tim.5.17a>L1); 1 Timothy 1Tim.ho.3.
- **The matter.** «Ἄξιος ὁ ἐργάτης τοῦ μισθοῦ αὐτοῦ» agrees exactly with Luke 10:7. Whether «λέγει γὰρ ἡ γραφή» governs the second saying, and so whether 1 Timothy calls Luke's words Scripture and the link supports a date for Luke before 1 Timothy.
- **Positions.**
  1. The formula governs both lines; the link is held from 1 Timothy, and none is added from Luke; whether the formula covers the second line is not settled by the Luke analyst (Luke.P3.H-03).
  2. Open: the grammar allows the formula to govern both sayings joined by καί, and allows the second to be added as a further ground (1Tim.ho.3).
- **Support.** Luke 10:7 «ἄξιος γὰρ ὁ ἐργάτης τοῦ μισθοῦ αὐτοῦ»; 1 Tim 5:18 «λέγει γὰρ ἡ γραφή· Βοῦν ἀλοῶντα οὐ φιμώσεις, καί· Ἄξιος ὁ ἐργάτης τοῦ μισθοῦ αὐτοῦ».
- **What would settle it.** The 1 Timothy analyst's reading and the concept council (Luke.P3.H-03); a concept study of "Scripture" across the New Testament (compare 2 Pet 3:16) and the council's judgement, which bears on the direction of 1 Timothy and Luke (1Tim.ho.3).

### R02-171. "Seeing the kingdom of God" (Luke 9:27; Mark 9:1) and the transfiguration that follows

- **Books and records.** Luke Luke.P3.H-04 (Luke.9.27a, Luke.9.28b); Mark Mark.P3.H-20.
- **Positions.**
  1. Luke joins the saying to the transfiguration "about eight days after these sayings"; the kingdom is also seen as present in Jesus (11:20; 17:21) and as coming (21:31); not decided (Luke.P3.H-04).
  2. Mark places the saying, "until they see the kingdom of God having come with power", directly before "after six days" and the transfiguration; whether the transfiguration is the seeing promised, or a foretaste of a later coming in power, is not settled by the text (Mark.P3.H-20).
- **Support.** Luke 9:27 «εἰσίν τινες τῶν αὐτοῦ ἑστηκότων οἳ οὐ μὴ γεύσωνται θανάτου ἕως ἂν ἴδωσιν τὴν βασιλείαν τοῦ θεοῦ»; 9:28.
- **What would settle it.** The concept study of the kingdom of God, with its timeline.

### R02-172. Whether Luke 19:38 fulfils 13:35

- **Books and records.** Luke Luke.P3.H-05 (Luke.13.34a, Luke.19.28b; running log item 7).
- **Positions.** Not held as a fulfilment: the words of 19:38 are the disciples', not Jerusalem's, and Jesus then weeps over the city (19:41-44); the saying may point to a later time; kept open (Luke.P3.H-05).
- **Support.** Luke 13:35 «οὐ μὴ ἴδητέ με ἕως ἥξει ὅτε εἴπητε»; 19:37 «ἤρξαντο ἅπαν τὸ πλῆθος τῶν μαθητῶν χαίροντες αἰνεῖν τὸν θεὸν».
- **What would settle it.** The concept study of the coming of the Lord and Jerusalem.

### R02-173. "The times of the nations" (Luke 21:24)

- **Books and records.** Luke Luke.P3.H-07 (Luke.21.20b; link Luke.21.20b>L2 to Zech 12:3).
- **Positions.** The phrase sets a limit to the treading of Jerusalem; the text does not say what follows (Luke.P3.H-07).
- **Support.** Luke 21:24 «ἄχρι οὗ πληρωθῶσιν καιροὶ ἐθνῶν».
- **What would settle it.** The concept study of Jerusalem and the nations.

### R02-174. The reading at Nazareth stops before "the day of vengeance" (Isaiah 61:2b), and Luke 21:22

- **Books and records.** Luke Luke.P3.H-08 (Luke.4.16b, Luke.21.20b).
- **Positions.** The stop is in the text ("he rolled up the scroll", 4:19-20). «ἡμέραι ἐκδικήσεως» at 21:22 uses another noun than Isaiah's Greek («ἀνταποδόσεως»). Recorded as an observation; no link made (Luke.P3.H-08).
- **Support.** Luke 4:19 «κηρύξαι ἐνιαυτὸν κυρίου δεκτόν»; 21:22 «ἡμέραι ἐκδικήσεως αὗταί εἰσιν»; Isa 61:2 (Rahlfs).
- **What would settle it.** The concept study of the day of the Lord.

### R02-175. The number of those sent (Luke 10:1, 17) and the nations of Genesis 10

- **Books and records.** Luke Luke.P3.H-09 (Luke.10.1a, Luke.10.17a).
- **Positions.** SBLGNT reads seventy-two. A relation to Genesis 10 (seventy in the Hebrew, seventy-two in the Greek) is not shown by the wording; it is an observation (Luke.P3.H-09).
- **Support.** SBLGNT 10:1 «ἑτέρους ἑβδομήκοντα δύο», 10:17.
- **What would settle it.** Textual evidence for Luke 10:1, 17 (R02-010), and the Genesis analyst's count of the Greek of Genesis 10 (citation needed in the record; the CCAT Rahlfs text is in the library).

### R02-176. Who hides the passion saying (Luke 9:45; 18:34) and who opens the mind (24:45)

- **Books and records.** Luke Luke.P3.H-10 (Luke.9.44a, Luke.18.31a, Luke.24.44b, Luke.24.13b).
- **Positions.** The passives (ἦν παρακεκαλυμμένον, κεκρυμμένον, ἐκρατοῦντο) leave the agent unnamed, and 24:45 names Jesus as the one who opens the mind. The analyst takes the passives as God's act, by the pattern of 10:21 (ἀπέκρυψας ... ἀπεκάλυψας), but the text does not state it in 9:45 (Luke.P3.H-10).
- **Support.** Luke 9:45 «ἦν παρακεκαλυμμένον ἀπ’ αὐτῶν ἵνα μὴ αἴσθωνται αὐτό»; 24:45 «τότε διήνοιξεν αὐτῶν τὸν νοῦν τοῦ συνιέναι τὰς γραφάς».
- **What would settle it.** The concept study of revelation and hiding.

### R02-177. Passages of Luke whose attestation is in question

- **Books and records.** Luke Luke.P3.H-11 (Luke.22.19a, Luke.22.39b, Luke.23.34a, Luke.24.12a, Luke.24.50a). Rule: R02-010.
- **The matter.** 22:19b-20; 22:43-44 (bracketed); 23:34a (bracketed); 24:12; 24:51b (bracketed); 24:52a (bracketed).
- **Positions.** The SBLGNT text is read and every finding that rests on these words is marked; the Greek of the brackets is not decided (Luke.P3.H-11).
- **Support.** SBLGNT and its apparatus (not in the library).
- **What would settle it.** A textual analyst with the apparatus (citation needed).

### R02-178. The plural "days of the Son of Man" (Luke 17:22, 26) and the singular "his day" (17:24, 30)

- **Books and records.** Luke Luke.P3.H-14 (Luke.17.22a, Luke.17.26b).
- **Positions.** The text uses both; not decided whether the plural means the time of his ministry, the time before his day, or the day itself (Luke.P3.H-14).
- **Support.** Luke 17:22 «μίαν τῶν ἡμερῶν τοῦ υἱοῦ τοῦ ἀνθρώπου»; 17:24, 26, 30.
- **What would settle it.** The concept study of the day of the Son of Man (see also R02-167).

### R02-179. The torn curtain of the temple (Luke 23:45)

- **Books and records.** Luke Luke.P3.H-15 (Luke.23.44a).
- **Positions.** Luke tells it before the death (23:45-46) without comment. Later Scripture speaks of the way through the curtain (Heb 10:20), but whether Luke means that, the text does not say (Luke.P3.H-15).
- **Support.** Luke 23:45 «ἐσχίσθη δὲ τὸ καταπέτασμα τοῦ ναοῦ μέσον»; Heb 10:19-20.
- **What would settle it.** The concept study of the temple; the Hebrews analyst.

### R02-180. Senses not settled in Luke: ἐπιούσιος (11:3), ἐντὸς ὑμῶν (17:21), χριστὸς κύριος (2:11)

- **Books and records.** Luke Luke.P3.H-16 (word-senses Luke.P3.ws.03, ws.07, ws.18). The same word ἐπιούσιος is left open by Matthew H-15 (Matt 6:11).
- **Positions.** Each is stated in its record, with the evidence found in the library (Abbott-Smith; Rahlfs) (Luke.P3.H-16). For ἐπιούσιος the derivation is undecided (Matthew H-15).
- **What would settle it.** Lexical evidence from papyri and writings of the period not in the library, such as Moulton-Milligan (citation needed), and the word studies; for ἐπιούσιος, the Aramaic behind the Lord's Prayer (Matthew H-15, citation needed).

### R02-181. Names in Luke's genealogy: Ἰωβήλ (3:32) and Καϊνάμ (3:36)

- **Books and records.** Luke Luke.P3.H-17 (Luke.3.23a; links Luke.3.23a>L1, L2); Ruth H-Ruth-11. Rule: R02-010.
- **The matter.** SBLGNT reads «Ἰωβήλ» at 3:32, where Ruth 4:21-22 has Obed (Hebrew «עוֹבֵד», Rahlfs Ωβηδ); Luke 3:36 has Καϊνάμ, with the Greek of Gen 11:12-13 against the Hebrew.
- **Positions.** Both differences are recorded and neither decided (Luke.P3.H-17; H-Ruth-11 agrees).
- **Support.** SBLGNT; Rahlfs; WLC.
- **What would settle it.** A textual analyst.

### R02-182. The speaker of Luke 7:29-30

- **Books and records.** Luke Luke.P3.H-18 (Luke.7.29a; corrections).
- **Positions.** The narrator speaks (the analyst's judgement); the verses could be read as Jesus' words continued (Luke.P3.H-18).
- **Support.** Luke 7:29-31.
- **What would settle it.** The concept council, if the matter bears on a concept.

### R02-183. Luke 4:8 «προσκυνήσεις» against Rahlfs Deuteronomy 6:13 «φοβηθήσῃ»

- **Books and records.** Luke Luke.P3.H-20 (Luke.4.5b).
- **Positions.** Luke's verb answers the devil's «προσκυνήσῃς» (4:7). Whether a Greek witness of Deuteronomy reads προσκυνήσεις is not known (Luke.P3.H-20).
- **Support.** Luke 4:7-8; Rahlfs Deut 6:13.
- **What would settle it.** A Septuagint apparatus, the Göttingen Deuteronomy (citation needed; not read).

## 1 Peter

The other matters of 1 Peter are gathered into R02-001 (H-1Pet-02), R02-003 (H-1Pet-03) and R02-004 (H-1Pet-04).

### R02-184. The order of 1 Peter and 2 Peter, and whether 2 Peter 3:1-2 refers back to 1 Peter

- **Books and records.** 1 Peter H-1Pet-01 (links r4: 1Pet.1.1a>L0 removed; 2Pet.1.1a>L0 completed), H-1Pet-13 (2-peter queue.jsonl, the 1 Peter analyst's entry); 2 Peter H-2Pet-05 (and 2Pet.P3.link.2).
- **The matter.** The reference of facts gives 1 Peter AD 30-68 and 2 Peter AD 50-68, overlapping. 2 Pet 3:1 calls itself the second letter to the same hearers.
- **Positions.**
  1. 2 Peter is later than 1 Peter: 2 Pet 3:1 «Ταύτην ἤδη, ἀγαπητοί, δευτέραν ὑμῖν γράφω ἐπιστολήν» names itself the second letter, and the only other letter in Scripture from "Peter, apostle of Jesus Christ" is 1 Peter; the greeting link is completed in that direction (H-1Pet-01; H-2Pet-05 agrees, "by the testimony of Scripture").
  2. Whether 2 Pet 3:2 refers back to 1 Pet 1:10-12 is possible, not demonstrated: both join the prophets and those who preached to "you", and 2 Pet 3:1 says that both letters remind the hearers (H-1Pet-13).
- **What would settle it.** The council's confirmation that the text's own statement of sequence fixes the direction between the two letters, and a matching entry in the reference of facts (H-1Pet-01; H-2Pet-05); the 2 Peter analyst's judgement of the queued entry (H-1Pet-13).

### R02-185. The spirits in prison (1 Peter 3:19), the angels who sinned (2 Peter 2:4; Jude 6) and the sons of God of Genesis 6:1-4

- **Books and records.** 1 Peter H-1Pet-05 (word-senses sense.5-9; readings reading.14); Jude H-Jude-05 (Jude.P3.ref.11; Jude.P3.sense.4, sense.5; Jude.P3.obs.10; Jude.P3.reading.3); 2 Peter H-2Pet-09; Genesis Gen.P3.H.004; Numbers Num.P3.H.008.
- **The matter.** Who the spirits in prison are, to whom Christ went and proclaimed (1 Pet 3:19), and who the dead are to whom the gospel was preached (4:6); what sin of the angels Jude 6 and 2 Pet 2:4 mean; and whether these texts refer to Gen 6:1-4.
- **Positions.**
  1. 1 Pet 3:19: spirit-beings who disobeyed in Noah's days are favoured over the human dead; what was proclaimed is unstated, and Christ's victory (3:22) fits it best. 4:6: those who heard the gospel while alive and have since died. The two places are kept apart (H-1Pet-05).
  2. Jude says the angels did not keep their position and left their dwelling, and that the cities sinned "in the same way as these" by going after other flesh; the identification with the sons of God of Gen 6:2 is the reading of 1 Enoch 6-16 and T. Naphtali 3:5, consistent with Jude's wording but not established by it; no link to Gen 6 (H-Jude-05).
  3. 2 Peter names no time or sin of the angels; the order angels, flood, Sodom is chronological in the other two members, which places the angels' sin before the flood and agrees with Gen 6:1-4, but the text does not say so; no link (H-2Pet-09).
  4. Gen 6:1-4 has three proposed readings, heavenly beings, the line of Seth, and rulers; in Job 1:6; 2:1; 38:7 the phrase בְּנֵי הָאֱלֹהִים denotes heavenly beings (Gen.P3.H.004). The scouts' claim that the Anakim descend from the Nephilim (Num 13:33) is in a report the narrator calls evil (Num.P3.H.008).
- **Support.** 1 Pet 3:19 the plural πνεύματα used absolutely, ψυχαί for humans at 3:20, πορευθείς at 3:19 and 3:22 framing the unit; 4:6 εὐηγγελίσθη νεκροῖς after "the living and the dead" (4:5); the gender of τούτοις (Jude 7); ἀπολείπω shared with 1 En 12:4 Greek (outside reading, Charles 1912).
- **What would settle it.** A concept study of the spirit-powers and their judgement across Scripture (Gen 6; Ps 82; Isa 24:21-22; 2 Pet 2; Jude; Rev 20), with the Enoch tradition read as a writing of the period, and with the sources obtained: Heiser, Augustine (Letter 164), Selwyn and Dalton (citation needed: not in the library) (H-1Pet-05); the Genesis analyst on בְנֵי־הָאֱלֹהִים and the 2 Peter analyst on 2 Pet 2:4 (H-Jude-05); a reading of Gen 6:1-4, 1 Pet 3:19-20, Jude 6 and 2 Pet 2:4 together by the council (H-2Pet-09).

### R02-186. Who the hearers of 1 Peter were

- **Books and records.** 1 Peter H-1Pet-06 (1 Pet 1:1, 14, 18; 2:9-12; 4:3-4; authorship/1Pet.json; pass2 notes). Related: R02-157 (Jas 1:1).
- **Positions.** Most were Gentiles by birth: they had a former life in ignorance, a futile way of life handed down from their fathers, and the Gentiles' practices; the letter gives them Israel's names and condition. Whether they were also legally πάροικοι cannot be shown (H-1Pet-06).
- **Support.** 1:14, 18; 4:3 describe a pagan past; 2:10 cites Hosea's "not a people"; 2:12 and 4:3 set them over against "the Gentiles".
- **What would settle it.** A concept study of the people of God and of Israel's names given to those in Christ; historical evidence on the churches of the five provinces, which the text does not give (citation needed).

### R02-187. In what respect the wife is the "weaker vessel" (1 Peter 3:7)

- **Books and records.** 1 Peter H-1Pet-07 (1Pet.3.7a, ambiguity field).
- **Positions.** The text does not say. It sets ἀσθενεστέρῳ σκεύει beside συγκληρονόμοις χάριτος ζωῆς: she is weaker in one respect, and in the gift of life an equal heir; the comparison is made in order to require honour (H-1Pet-07).
- **Support.** σκεῦος is used of the human body or person elsewhere (1 Thess 4:4 is disputed).
- **What would settle it.** A word study of σκεῦος and ἀσθενής for persons in the New Testament and the period.

### R02-188. The referent of Babylon (1 Peter 5:13)

- **Books and records.** 1 Peter H-1Pet-08 (referents 1Pet.P3.ref.30; structure struct.1; Revelation 14:8; 17-18). Related: Revelation Rev.P3.H12.
- **Positions.** Uncertain. The name is chosen for its meaning, the place of the exile of God's people, which matches διασπορά in 1:1. That Rome is meant is likely but not demonstrated by the wording; the Mesopotamian city is less likely (H-1Pet-08).
- **Support.** The frame of 1:1 and 5:13; Revelation, a later book, describes Babylon as the great city on seven hills that reigns over the kings of the earth (Rev 17:9, 18).
- **What would settle it.** The early witnesses, Papias as reported by Eusebius, Ecclesiastical History 2.15, obtained and read (citation needed: not in the library); the council's view of the figurative name across Revelation and 1 Peter.

### R02-189. "To this they were also appointed" (1 Peter 2:8)

- **Books and records.** 1 Peter H-1Pet-09 (1Pet.2.6a, ambiguity field).
- **Positions.** Open. Grammatically ὅ most naturally takes up the stumbling of the disobedient; the text names no agent of ἐτέθησαν, but the passive with τίθημι echoes God's τίθημι in 2:6, which suggests God (H-1Pet-09).
- **What would settle it.** A concept study of election and appointment in Scripture, including Rom 9:22-33, with the same stone texts.

### R02-190. The referent of κύριος in 1 Peter 2:13 (διὰ τὸν κύριον)

- **Books and records.** 1 Peter H-1Pet-10 (word-senses sense.19). Related: R02-164.
- **Positions.** Most probably Christ; God the Father is possible (H-1Pet-10).
- **Support.** Outside quotations 1 Peter uses κύριος of Jesus Christ (1:3); 2:15 names "the will of God" as the ground; 2:16 calls them θεοῦ δοῦλοι.
- **What would settle it.** A concept study of the title Lord in the letters.

### R02-191. The judge of the living and the dead (1 Peter 4:5)

- **Books and records.** 1 Peter H-1Pet-11 (expressions expr.25; 1 Pet 1:17; 2:23; Acts 10:42; 2 Tim 4:1).
- **Positions.** Open. 1 Peter names the Father as judge (1:17) and God as the one who judges justly (2:23); Acts 10:42 and 2 Tim 4:1 name Christ with the same phrase. In 1 Peter the phrase most probably refers to God, and that God judges through Christ is not excluded (H-1Pet-11).
- **What would settle it.** A concept study of the judge of the living and the dead.

### R02-192. The kind of the link from 1 Peter 2:24 to Isaiah 53:5

- **Books and records.** 1 Peter H-1Pet-12 (1Pet.2.21a; links a1; the Pass 2 outbound note); Isaiah Isa.53.4a (the Isaiah analyst's record). Rule: R02-007.
- **Positions.** (1) Quotation: the rare noun μώλωψ with ἰάομαι, in the Greek order, with only person and pronoun adapted (the 1 Peter analyst). (2) Allusion (the Isaiah analyst) (H-1Pet-12).
- **What would settle it.** A second analyst's judgement or the council's, under the rule on adapted quotations.

## 1 John

The other matters of 1 John are gathered into R02-001 (H-1Jn-16) and R02-004 (H-1Jn-01).

### R02-193. The order of the letters of John, and their relation to John's Gospel and Revelation

- **Books and records.** 1 John H-1Jn-02 (1John.2.20a>L0, 2.24a>L0, 3.4a>L1, 3.23a>L2, 5.1b>L2; readings 1John.P3.reading.9, .17); 2 John H-01 (2John.1.4a>L0-L3, 1.7a>L0-L2, 1.9a>L0; 2John.1.9a>L1 to 3 John 1:5-8, removed and kept as observation 2John.P3.obs.07; the inbound records from 1 John and 3 John); 3 John H-02 (3John.1.11a>L0, L1 to 1 John 3:6, 3:10; John.21.24a>L2, queued on John); John H-22 (John 21:24 / 3 John 12). Rule: R02-003. Related: Revelation Rev.P3.H02.
- **The matter.** The reference of facts gives 1, 2 and 3 John the same range (AD 30-117, tradition), John's Gospel AD 60-117 and Revelation AD 81-96, all overlapping. 2 John 5-7, 9 and 3 John 11 repeat 1 John's formulas; none cites another.
- **Positions.**
  1. The shared wording is real; the links are held for the council and no queue entry is made on 2 John, 3 John or Revelation (H-1Jn-02).
  2. The links to 1 John hold as restatements of the same teaching, with the direction not shown; 2 John's unexplained ὁ ἀντίχριστος (1:7) does not show order, since 1 John 2:18 itself presupposes earlier teaching («καθὼς ἠκούσατε»). Several links are stored in both directions, and one copy of each pair should be removed by one convention (2 John H-01).
  3. 3 John 11 states briefly what 1 John 3:4-10 argues at length; brevity does not show which is earlier; the links are kept with the direction open (3 John H-02).
  4. John 21:24 and 3 John 12 share «οἴδαμεν / οἶδας ὅτι ἡ μαρτυρία ... ἀληθής ἐστιν»; the texts do not show which takes up the other (John H-22).
- **What would settle it.** A decision of the council on the order of the Johannine letters, from their texts or from the reference of facts (H-1Jn-02); a ruling of the standing council or the link families on how links between books of one author with overlapping dates are directed, and on one convention for pairs stored in both directions (2 John H-01; 3 John H-02).

### R02-194. Who the opponents of 1 John were

- **Books and records.** 1 John H-1Jn-03 (1John.2.18a, 2.20a, 4.1b, 5.6b; referents 1John.P3.ref.8).
- **Positions.** The text defines them only by what they deny or do not confess (2:22; 4:2-3; 5:6, "not by water only") and by their going out (2:19). Outside readings identify them with Cerinthus (Irenaeus, Against Heresies 1.26.1; 3.11.1) or with docetists. Tested against the wording, 5:6 and 2:22 are consistent with a separation of Jesus and the Christ, and 4:2 with a denial of the flesh, but the text names neither and supplies no system. No identification is recorded (H-1Jn-03).
- **Support.** 2:19, 2:22-23, 2:26, 4:1-3, 5:6.
- **What would settle it.** Nothing within the text; the outside readings are to be kept as outside readings. The Irenaeus passages were not read from the library (citation needed: Irenaeus, Against Heresies 1.26.1 and 3.11.1, in the library's copy of the New Advent translation if held).

### R02-195. "Whoever says he has no sin deceives himself" (1 John 1:8-10) and "whoever is begotten of God does not sin and cannot sin" (3:6, 9; 5:18)

- **Books and records.** 1 John H-1Jn-04 (1John.1.5b, 2.1a, 3.4a, 3.7b, 5.16a, 5.18a; word-senses 1John.P3.sense.10, .21).
- **Positions.** The letter holds both, and its own terms set them in relation: the sin the begotten does not do is ποιεῖν τὴν ἁμαρτίαν, which 3:4 defines as ἀνομία and 3:8 makes the devil's continuing work (present tense); the acts of sin of 2:1 (aorist) and 5:16 are expected and provided for. Open: whether the present tense alone carries the distinction, or whether "sin" in 3:4-10 names the apostasy and lawlessness of the last hour (2:18) (H-1Jn-04).
- **Support.** 1:8; 2:1 «ἐάν τις ἁμάρτῃ»; 3:4 «ἡ ἁμαρτία ἐστὶν ἡ ἀνομία»; 3:8; 3:9 «οὐ δύναται ἁμαρτάνειν»; 5:16; 5:18.
- **What would settle it.** The concept study of sin, reading 1 John 3:4-10 with John 8:34-44 and 2 Thess 2:3-12; the word study of ἀνομία.

### R02-196. Little children, fathers and young men (1 John 2:12-14)

- **Books and records.** 1 John H-1Jn-05 (1John.2.12a; structure 1John.P3.struct.5; titles 1John.P3.title.19, .21).
- **Positions.** Undecided between age groups and all the hearers under three aspects: τεκνία and παιδία address all the hearers elsewhere (2:1, 18, 28), and what is said to each group fits its name (H-1Jn-05).
- **What would settle it.** The word study of τεκνίον and παιδίον in the Johannine writings.

### R02-197. «ὁ λόγος τῆς ζωῆς» (1 John 1:1) and «τὸν ἀπ’ ἀρχῆς» (2:13-14)

- **Books and records.** 1 John H-1Jn-06 (1John.1.1b, 2.12a; expressions 1John.P3.expr.2; titles 1John.P3.title.9).
- **Positions.** Both open. The handling with hands and 1:2 (the life was with the Father) favour a person; περί favours a message. τὸν ἀπ’ ἀρχῆς is most likely the Son (1:1), but 2:14 names the Father in the neighbouring clause (H-1Jn-06).
- **Support.** 1:1-2; 2:13-14; John 1:1-4.
- **What would settle it.** The word study of λόγος in the Johannine writings.

### R02-198. The syntax of 1 John 3:19-20

- **Books and records.** 1 John H-1Jn-07 (1John.3.19a; expressions 1John.P3.expr.23).
- **Positions.** Two constructions are possible: "we shall assure our heart, whenever it condemns us, that God is greater", or "because if our heart condemns us, (we know) that God is greater". The sense in both is assurance before God who knows all. Whether God's greater knowledge is a comfort or a warning is debated; the analyst judges it a comfort, from 3:21 and 3:19 (πείσομεν) (H-1Jn-07).
- **What would settle it.** A grammatical study of ὅτι ἐάν in Koine (citation needed); the concept study of assurance.

### R02-199. Water and blood (1 John 5:6-8)

- **Books and records.** 1 John H-1Jn-08 (1John.5.6b; expressions 1John.P3.expr.29; readings 1John.P3.reading.23; the removal 1John.P3.link.r3).
- **Positions.** Undecided. The text assumes the hearers know; "not with the water only" implies a denial of the blood. The readings the wording allows are the baptism and the death of Jesus, or the water and blood from his side (John 19:34-35); the present witness of 5:8 has also been read of baptism and the Lord's Supper (outside reading) (H-1Jn-08).
- **Support.** 5:6 «ὁ ἐλθὼν δι’ ὕδατος καὶ αἵματος ... οὐκ ἐν τῷ ὕδατι μόνον»; 5:8; John 1:31-34; 19:34-35.
- **What would settle it.** The concept study of testimony; the John analyst's record of 19:34-35.

### R02-200. What "the idols" are (1 John 5:21)

- **Books and records.** 1 John H-1Jn-09 (1John.5.21a; word-senses 1John.P3.sense.25; structure 1John.P3.struct.13).
- **Positions.** Undecided between images of pagan worship and any false god, including a false Christ. The contrast with "the true God" (5:20) is the text's own; the letter mentions no pagan worship elsewhere (H-1Jn-09).
- **What would settle it.** The concept study of the true God and idols across Scripture.

### R02-201. "Sin unto death" (1 John 5:16-17)

- **Books and records.** 1 John H-1Jn-10 (1John.5.16a; expressions 1John.P3.expr.31; readings 1John.P3.reading.24).
- **Positions.** Not defined by the text. Possible readings: from the letter, the denial of the Son by those who went out (2:19, 22; 5:12); from the law, sin with a high hand (Num 15:30-31). None is adopted (H-1Jn-10).
- **Support.** 5:16-17; 3:14; 5:12; Num 15:30-31; 18:22 Rahlfs «θανατηφόρον»; Jubilees 21:22; 33:18 (English only in the library).
- **What would settle it.** The concept study of sin; the concept council.

### R02-202. The referent of οὗτος in 1 John 5:20, "this is the true God and eternal life"

- **Books and records.** 1 John H-1Jn-11 (1John.5.18a; titles 1John.P3.title.11).
- **Positions.** Undecided. The nearest antecedent is Ἰησοῦ Χριστῷ, and "eternal life" is said of the Son in 1:2 and 5:11-12; τὸν ἀληθινόν is the Father, as in John 17:3 (H-1Jn-11).
- **What would settle it.** The concept study of the deity of the Son and of the true God; the council.

### R02-203. "Antichrist is coming" and "many antichrists have come" (1 John 2:18, 22; 4:3), and 2 Thessalonians 2:3-12 and Revelation 13

- **Books and records.** 1 John H-1Jn-12 (1John.2.18a, 2.20a, 4.1b; titles 1John.P3.title.14; word-senses 1John.P3.sense.14); 2 Thessalonians H-07.
- **Positions.**
  1. The text holds the singular foretold figure and the many present ones together without explaining their relation; the spirit of the antichrist is already in the world (4:3). 2 Thessalonians (AD 50-52) is earlier only if 1 John is after it, which the reference does not settle; Revelation overlaps (H-1Jn-12).
  2. None of the later texts takes up the wording of 2 Thessalonians in a way the text demonstrates; the ideas coincide (an opponent of God coming before the end, already at work; deceiving signs), and these are concepts for the council (2 Thessalonians H-07).
- **Support.** 1 John 2:18 «καθὼς ἠκούσατε ὅτι ἀντίχριστος ἔρχεται, καὶ νῦν ἀντίχριστοι πολλοὶ γεγόνασιν»; 2:22; 4:3.
- **What would settle it.** The concept study of the opponent of the last time, reading these passages in the order of writing.

### R02-204. Who «ὁ γεννηθεὶς ἐκ τοῦ θεοῦ» is (1 John 5:18)

- **Books and records.** 1 John H-1Jn-13 (1John.5.18a; titles 1John.P3.title.17; link 1John.5.18a>L1). Rule: R02-010.
- **Positions.** Most likely the Son: the aorist participle against the perfect used of the believer, and SBLGNT «αὐτόν» (not ἑαυτόν) requires a keeper other than the one kept; the text does not name him (H-1Jn-13).
- **Support.** 5:18 «πᾶς ὁ γεγεννημένος ... ὁ γεννηθεὶς ἐκ τοῦ θεοῦ τηρεῖ αὐτόν»; John 17:12, 15.
- **What would settle it.** The textual question (αὐτόν / ἑαυτόν) and the concept study of begetting.

### R02-205. What the "seed" of 1 John 3:9 is

- **Books and records.** 1 John H-1Jn-14 (1John.3.7b; images 1John.P3.image.3; word-senses 1John.P3.sense.13). Related: R02-168.
- **Positions.** Open: the life-principle of God (his Spirit, or his word) imparted in the begetting; the text does not say (H-1Jn-14).
- **Support.** 3:9 «σπέρμα αὐτοῦ ἐν αὐτῷ μένει ... ὅτι ἐκ τοῦ θεοῦ γεγέννηται»; 2:14; 3:24; 1 Pet 1:23; Jas 1:18.
- **What would settle it.** The concept study of begetting from God.

### R02-206. The referent of αὐτός and "him" in 1 John (God or the Son)

- **Books and records.** 1 John H-1Jn-15 (referents 1John.P3.ref.4, .5).
- **Positions.** Many places are undecided (1:9-10; 2:3-6, 12, 25, 27-29; 3:2, 22-24; 5:14-15). Where the text joins them (2:24, "the Son and the Father") it does not separate them; ἐκεῖνος is consistently Jesus (2:6; 3:3, 5, 7, 16; 4:17) (H-1Jn-15).
- **What would settle it.** The register of referents, read across the Johannine writings.

### R02-207. ἱλασμός (1 John 2:2; 4:10): propitiation, expiation, or both

- **Books and records.** 1 John H-1Jn-17 (word-senses 1John.P3.sense.1; titles 1John.P3.title.7).
- **Positions.** 1 John's wording does not decide it; its uses in the Greek Old Testament include both elements; 4:10 makes it God's own act of love (H-1Jn-17).
- **Support.** Lev 25:9; Num 5:8; Ps 129:4; Ezek 44:27; Dan Th 9:9; 2 Macc 3:33 (Rahlfs).
- **What would settle it.** The word study of ἱλασμός and its cognates (ἱλάσκομαι, ἐξιλάσκομαι, ἱλαστήριον).

### R02-208. Observations of 1 John left for a second analyst

- **Books and records.** 1 John H-1Jn-18 (readings 1John.P3.reading.2, .5, .8, .11, .16, .25; word-senses 1John.P3.sense.22).
- **The matter.** Lev 19:14 and Ps 118(119):165 with 1 John 2:10-11; Jer 24:7 and 38(31):33 with 5:20; Exod 19:10-11 with 3:2-3; Zech 13:2 with 4:1-6 and 5:21; Isa 40:6-8 with 2:17; Deut 18:21 with 4:1-2; Luke 24:39 with 1:1; John 8:42 with 5:20 (ἥκω).
- **Positions.** Each is recorded with its wording; none is made a link, because the wording at the 1 John end shares only single words or a common construction (H-1Jn-18).
- **What would settle it.** A second reading of each from both ends; the concept studies.

### R02-209. The variant at 1 John 2:20 (πάντες or πάντα), on which the link to Jeremiah 31:34 partly rests

- **Books and records.** 1 John H-1Jn-19 (1John.2.20a; link 1John.2.26a>L1). Rule: R02-010.
- **Positions.** SBLGNT reads πάντες ("you all know"). With πάντα ("you know all things") the element "all know" of Jer 38:34 (Rahlfs) would rest on 2:27 alone; the link holds on its other three elements in either reading (H-1Jn-19).
- **Support.** 2:20 SBLGNT «καὶ οἴδατε πάντες»; Jer 38:34 Rahlfs «πάντες εἰδήσουσίν με».
- **What would settle it.** The project's text-critical record for 2:20.

## 2 John

The other matters of 2 John are gathered into R02-193 (H-01), R02-004 (H-02), R02-006 (H-03) and R02-001 (H-08).

### R02-210. The elect lady, her children and her elect sister (2 John 1, 5, 13)

- **Books and records.** 2 John H-04 (referents 2John.P3.ref.02, ref.03, ref.09; titles 2John.P3.title.02, title.03; images 2John.P3.image.02; struct.02). Related: 1 Peter 5:13 (R02-188, the referent of Babylon).
- **Positions.** Undecided. The letter's own evidence leans toward a congregation: the address turns plural (6-12); the sister's children greet, not the sister; "all who have known the truth" love her. The singular address and the ordinary sense of κυρία and τέκνα fit a woman and her household (H-04).
- **Support.** 2 John 1, 4-6, 8, 10, 12-13; 1 Pet 5:13 «ἡ ἐν Βαβυλῶνι συνεκλεκτή».
- **What would settle it.** The concept council's decision whether the image of a woman for an assembly (1 Pet 5:13; the daughter of Zion) is a concept the text takes up here; the word study of κυρία and ἐκλεκτός.

### R02-211. Whether "the truth that abides in us and will be with us forever" (2 John 2) is the Spirit of truth of John 14:16-17

- **Books and records.** 2 John H-05 (link 2John.1.1a>P3-L1; reading 2John.P3.reading.02; ws.01). Related: R02-004 (the time of the spoken word).
- **Positions.** The wording takes up Jesus' promise of the Spirit of truth ("that he may be with you forever ... he abides with you") and says it of "the truth"; the text does not name the Spirit, and the identification is not made (H-05).
- **Support.** John 14:16-17; 16:13; 1 John 5:6 «τὸ πνεῦμά ἐστιν ἡ ἀλήθεια».
- **What would settle it.** The concept studies of the truth and of the Spirit, reading every Johannine passage.

### R02-212. The time of «ἐρχόμενον ἐν σαρκί» (2 John 7)

- **Books and records.** 2 John H-06 (ws.09; expr.09).
- **Positions.** Better supported: the coming in flesh stated without regard to time, "the one who comes" as a designation of Jesus Christ. Open: a future coming in flesh (H-06).
- **Support.** 1 John 4:2 «ἐν σαρκὶ ἐληλυθότα» (perfect); ὁ ἐρχόμενος as designation (John 1:15, 27; 6:14; 11:27; Matt 11:3); 2 John says nothing of a future appearing.
- **What would settle it.** The word study of ἔρχομαι in Johannine use; the concept study of the confession of Jesus Christ in flesh.

### R02-213. The genitive in «ἡ διδαχὴ τοῦ Χριστοῦ» (2 John 9)

- **Books and records.** 2 John H-07 (ws.12; title.07).
- **Positions.** Undecided between "the Christ's own teaching" and "the teaching about the Christ"; the two are not exclusive (H-07).
- **Support.** 2 John 7, 10; John 7:16-17 «ἡ ἐμὴ διδαχή».
- **What would settle it.** The word study of διδαχή.

## 3 John

The other matters of 3 John are gathered into R02-006 (H-01), R02-193 (H-02), R02-001 (H-06) and R02-012 (H-07).

### R02-214. What the elder "wrote to the church" (3 John 9)

- **Books and records.** 3 John H-03 (3John.1.9a; referent 3John.P3.ref.15); 2 John (whole). Related: R02-193.
- **Positions.** Open. Nothing in 3 John identifies the writing (Ἔγραψά τι, indefinite); 2 John is addressed to "the elect lady and her children" and concerns the deceivers, not the receiving of the brothers. Neither the identification with 2 John nor its denial is shown (H-03).
- **What would settle it.** Nothing within the texts; the council's decision on the order of the Johannine letters (R02-193) would not settle it either.

### R02-215. Whose name is "the Name" (3 John 7)

- **Books and records.** 3 John H-04 (3John.1.5a; title 3John.P3.title.07; referent 3John.P3.ref.09; word-senses 3John.P3.ws.13).
- **Positions.** Open between God (named in 6) and Jesus Christ. The New Testament use of the absolute phrase (Acts 5:41 after 5:40) and the Johannine "name of his Son Jesus Christ" (1 John 3:23; 5:13) incline to Jesus Christ; the Old Testament absolute הַשֵּׁם (Lev 24:11) is of the LORD (H-04).
- **What would settle it.** The concept study of the Name across Scripture.

### R02-216. Two undecided senses in 3 John: ἐν ἀληθείᾳ (1) and τῇ ἀληθείᾳ with συνεργοί (8)

- **Books and records.** 3 John H-05 (word-senses 3John.P3.ws.01, ws.07).
- **Positions.** Both left open, each with the reading the letter's usage favours: the truth as sphere ("in truth"); "fellow workers with the truth" (H-05).
- **What would settle it.** The word study of ἀλήθεια in the Johannine writings.

### R02-217. Whether Demetrius carries the letter (3 John 12)

- **Books and records.** 3 John H-08 (3John.1.12a; referent 3John.P3.ref.06).
- **Positions.** Open; the text commends him and says no more. The authorship record calls him "probably the bearer", by inference (H-08).
- **What would settle it.** Nothing in the text; the authorship record should state its inference as inference.

### R02-218. "The friends" (3 John 15): a name drawn from Jesus' word, or the common word

- **Books and records.** 3 John H-09 (3John.1.13a; title 3John.P3.title.05).
- **Positions.** Open. That believers on both sides are meant is clear; the source of the usage is not stated (H-09).
- **Support.** John 15:14-15; Luke 12:4; Acts 27:3 «πρὸς τοὺς φίλους».
- **What would settle it.** The word study of φίλος in the New Testament.

### R02-219. How "the truth itself" bears witness to Demetrius (3 John 12)

- **Books and records.** 3 John H-10 (3John.1.12a; word-senses 3John.P3.ws.03; concept 3John.P3.concept.02).
- **Positions.** The text names the truth as an agent of witness beside "all" and "we" and does not explain the mode; the analyst supplies none (H-10).
- **Support.** 3 John 3, 8, 12.
- **What would settle it.** The concept study of the truth (with R02-211).

### R02-220. Whether «Εἰρήνη σοι» (3 John 15) confers peace or is a greeting only

- **Books and records.** 3 John H-11 (3John.1.13a; expression 3John.P3.expr.19).
- **Positions.** Not decided. The text says no more than the greeting; Luke 10:5-6 shows the spoken peace of those sent resting on a house (H-11; Pass 2 held the content category open).
- **Support.** Judg 6:23; 19:20; John 20:19, 21, 26; Luke 10:5-6.
- **What would settle it.** The expression study of the peace greeting across Scripture.

## Jude

The other matters of Jude are gathered into R02-001 (H-Jude-04), R02-185 (H-Jude-05), R02-013 (H-Jude-10) and R02-015 (H-Jude-11).

### R02-221. The subject of Jude 5 (Ἰησοῦς, κύριος or θεός) and the place of ἅπαξ

- **Books and records.** Jude H-Jude-01 (Jude.P3.ref.4; Jude.P3.title.2; Jude.P3.sense.35; Jude.P3.corr.8; synopses Jude.1.5a and Jude). Rule: R02-010.
- **Positions.** The analyst followed the edition: in SBLGNT «Ἰησοῦς» saved a people from Egypt and afterwards destroyed the unbelievers, and is the subject of τετήρηκεν in 6. With κύριος the referent would be open; with θεός it would be God. The place of ἅπαξ (with εἰδότας in SBLGNT, with σώσας elsewhere) changes the pairing "once ... the second time" (H-Jude-01).
- **Support.** The SBLGNT text as the matrix prints it; the variants are taken from the Pass 2 records, because the apparatus was not in the source index and was not fetched.
- **What would settle it.** A reading of the apparatus (SBLGNT, NA28 and the early witnesses listed there) by whoever is responsible for the text of the matrix (citation needed: the SBLGNT apparatus is not in the library index as read); a decision whether the claim and synopsis of 1.5a should be stated conditionally.

### R02-222. The direction of the shared wording of Jude and 2 Peter

- **Books and records.** Jude H-Jude-02 (Jude.P3.links.parallels: Jude.1.3b>L0, 5a>L4, 5a>L5, 8b>L0, 8b>L1, 11a>L5, 12a>L1, 12a>L2, 14b>L1, 17a>L0, 17a>L1), H-Jude-09 (2Pet.3.17a → Jude.1.24a); 2 Peter H-2Pet-01 (2Pet.1.12a>L0, 2.1a>L0, 2.4b>L4, 2.4b>L5, 2.11b>L1-L3, 2.17a>L0, 2.17a>L1, 3.1a>L0; inbound links from Jude; Jude queue.jsonl; 2Cor.HO1). Rule: R02-003; for the doxology, R02-006.
- **The matter.** The reference of facts gives Jude AD 30 to an open end and 2 Peter AD 50-68; the ranges overlap.
- **Positions.**
  1. Neither text names or quotes the other; the parallels are kept without direction and are not counted among the links that hold. Jude 17-18 ("the apostles were saying" mockers would come) and 2 Pet 3:3 ("mockers will come") can each be read as earlier or later (H-Jude-02).
  2. The relation is real and the wording at both ends exact; the 2 Peter analyst leans to Jude as the later text, but does not hold the direction demonstrated and lists none of the links as holding. For: Jude 17-18 gives as the apostles' foretelling what is 2 Pet 3:3 in substance and much of its wording, and 2 Pet 3:2 speaks of "the commandment ... through your apostles"; 2 Peter foretells (2:1 ἔσονται; 2:3; 3:3 ἐλεύσονται) what Jude reports as come (4 παρεισέδυσαν). Against: Jude's "apostles" are plural and may refer to spoken teaching; 2 Peter mixes present and future (2:10-22); each has examples the other lacks (H-2Pet-01).
  3. The inbound record 2Pet.3.17a → Jude.1.24a shares only «καὶ νῦν καὶ εἰς» in a doxological formula; that is a common doxological form, not a link, and the direction is undecided. The record belongs to 2 Peter and was not changed (H-Jude-09).
- **What would settle it.** A reasoned order of writing for Jude and 2 Peter set in the reference of facts by the council, or an agreed reading of Jude 17-18 as citing 2 Pet 3:3 (H-2Pet-01; H-Jude-02); the 2 Peter analyst's judgement of 2Pet.3.17a (H-Jude-09).

### R02-223. Who κύριος is in Jude 9 and 14: God, or the Lord Jesus Christ

- **Books and records.** Jude H-Jude-03 (Jude.P3.ref.3, ref.4; Jude.P3.title.7). Related: R02-221; Zechariah H-Zech-15 (R02-120, on Zech 3:2 and Jude 9).
- **Positions.** Undecided. In 9 the words are those of the LORD in Zech 3:2. In 14 Jude supplies κύριος where the Greek of 1 Enoch 1:9 has no subject. Jude calls Jesus Christ "our Lord" in 4, 17, 21 and 25, and in SBLGNT names Jesus as the one who acted in the exodus (5); that inclines toward Jesus in 14, but the text does not say so (H-Jude-03).
- **Support.** Jude's own use of κύριος; Charles 1912, App. I, for the Greek of 1 Enoch 1:9.
- **What would settle it.** A study of absolute κύριος across the later New Testament letters, with the result of R02-221.

### R02-224. κυριότης in Jude 8: the Lord's lordship or a rank of powers

- **Books and records.** Jude H-Jude-06 (Jude.P3.sense.8).
- **Positions.** Undecided. The singular and verse 4 favour the Lord's lordship; Eph 1:21 and Col 1:16 show the word for a rank of powers (H-Jude-06).
- **Support.** Jude 4, 8; Abbott-Smith s.v. κυριότης.
- **What would settle it.** A joint reading with the analysts of Ephesians, Colossians and 2 Peter (2 Pet 2:10).

### R02-225. The sense of «διακρινομένους» (Jude 22): "wavering" or "disputing"

- **Books and records.** Jude H-Jude-07 (Jude.P3.sense.9). Related: R02-226.
- **Positions.** Undecided. "Wavering" suits the mercy commanded; "disputing" is the sense of the same verb in 9 (H-Jude-07).
- **Support.** Jude 9, 22; Jas 1:6; Rom 4:20; Acts 11:2.
- **What would settle it.** The decision on the text of 22-23 (R02-226).

### R02-226. The text of Jude 22-23: three groups (SBLGNT) or two

- **Books and records.** Jude H-Jude-08 (Jude.1.22b; Jude.P3.corr.9; Jude.P3.struct.9). Rule: R02-010.
- **Positions.** The analyst followed SBLGNT (three clauses, «οὓς μὲν ... οὓς δὲ ... οὓς δὲ»); the Pass 2 synopsis recorded the variation, and the Pass 3 synopsis follows the edition (H-Jude-08).
- **What would settle it.** A reading of the apparatus by whoever is responsible for the text of the matrix (citation needed: the apparatus was not fetched).

### R02-227. Other undecided variants in Jude: 4 (+ θεόν), 15, 16

- **Books and records.** Jude H-Jude-12 (Jude.P3.sense.27). Rule: R02-010.
- **Positions.** The analyst followed SBLGNT. With θεόν after δεσπότην in 4 (RP), "the only Master" would be God and Jesus Christ "our Lord" distinct; the reading in 15 (πάντας τοὺς ἀσεβεῖς / πᾶσαν ψυχήν) does not change the sense of judgement; 16 αὐτῶν / ἑαυτῶν (H-Jude-12).
- **What would settle it.** A reading of the apparatus (citation needed).

## Galatians

The other matters of Galatians are gathered into R02-003 (Gal.P3.H010), R02-006 (Gal.P3.H011), R02-154 (Gal.P3.H012) and R02-001 (Gal.P3.H017).

### R02-228. πίστις (Ἰησοῦ) Χριστοῦ: faith in Christ, or the faithfulness of Christ

- **Books and records.** Galatians Gal.P3.H001 (Gal 2:16 twice, 2:20, 3:22; word-senses Gal.P3.W012; link Gal.3.21a>L0); Romans Rom.P3.handed.04 (Rom 3:22, 26; Gal 2:16, 20; 3:22; Phil 3:9; Rom.P3.expr.02, Rom.P3.sense.03).
- **Positions.** Undecided at both ends. In Galatians the believing clauses that follow (2:16 "we believed into Christ Jesus"; 3:22 "to those who believe") favour faith in Christ; the genitive with a person elsewhere (Rom 3:3; 4:16) and the description of the Son in 2:20 leave the other reading open (Gal.P3.H001). The Romans analyst records it undecided (Rom.P3.handed.04).
- **Support.** The Greek of the places named; no outside source decides it.
- **What would settle it.** A word study of πίστις across all the places of the construction in Paul, with a decision on each place by reading (Gal.P3.H001; Rom.P3.handed.04).

### R02-229. ἐξ ἀκοῆς πίστεως (Gal 3:2, 5): "hearing with faith" or "the message of faith"

- **Books and records.** Galatians Gal.P3.H002 (expression Gal.P3.E020; word-senses Gal.P3.W014).
- **Positions.** Undecided. Isa 53:1 Rahlfs ἀκοή is "message" (quoted in Rom 10:16-17); the contrast with works of law favours the act of hearing (Gal.P3.H002).
- **What would settle it.** The word study of ἀκοή.

### R02-230. The meaning of Gal 3:20, "the mediator is not of one, but God is one"

- **Books and records.** Galatians Gal.P3.H003 (Gal 3:19-20; link Gal.3.19a>L0 to Deut 6:4; referent Gal.P3.R036).
- **Positions.** The allusion to the Shema is clear. What the contrast argues is not settled: either the law, given through intermediaries, is set below the promise, given by God himself; or a mediator implies two parties and so a conditional arrangement, unlike the promise (Gal.P3.H003).
- **What would settle it.** The concept study of the law and the promise; commentary of the critical tier may illuminate but not decide (none in the library, per the record).

### R02-231. τὰ στοιχεῖα (τοῦ κόσμου): elementary principles, physical elements, or heavenly bodies and powers (Gal 4:3, 9; Col 2:8, 20; 2 Pet 3:10, 12)

- **Books and records.** Galatians Gal.P3.H004 (word-senses Gal.P3.W026; structure Gal.P3.S010); Colossians Col.ho.3 (Col.ws.13; links Col.L.d2, Col.L.d3); 2 Peter H-2Pet-04 (2Pet.3.10a, 3.11a; 2Pet.P3.sense.21; 2Pet.3.11a>L2).
- **Positions.**
  1. Galatians: undecided among the three senses; the letter joins the elements to the service of "beings that by nature are not gods" and to the calendar (4:8-10), which favours the third, or the first joined to the calendar (Gal.P3.H004).
  2. Colossians: undecided; the phrase stands with human tradition (2:8) and decrees (2:20-22), which favours principles of the world order, but the powers of 2:10, 15 keep the third sense open (Col.ho.3).
  3. 2 Peter: open between physical elements and heavenly bodies; the heavenly bodies agree with the link to Isa 34:4 and with the word's place between heavens and earth (3:10, 12); "elementary principles" has no support there (H-2Pet-04).
- **Support.** LSJ s.v. στοιχεῖον, which lists Gal 4:3 "so perh." under the heavenly bodies (Gal.P3.H004); Wis 7:17; 19:18; 4 Macc 12:13 for physical elements, read in the library's LXX (Gal.P3.H004; Col.ho.3). The reading as spiritual powers (Heiser and others; Testament of Solomon 8:2; 18:1) is not in the library: citation needed (Gal.P3.H004; Col.ho.3). Greek usage of the period for heavenly bodies: citation needed (H-2Pet-04).
- **What would settle it.** The word study of στοιχεῖον, reading all three books' places, with the sources of the third sense obtained; the concept study of the powers. The three contexts may settle on different senses; the register does not assume one sense for all.

### R02-232. Whom "the Israel of God" (Gal 6:16) names

- **Books and records.** Galatians Gal.P3.H005 (title Gal.P3.T019; referent Gal.P3.R038).
- **Positions.** Undecided among: the church of Jew and Gentile who walk by the rule of the new creation; Jewish believers within it; Israel to whom God will show mercy. The καί before ἐπὶ τὸν Ἰσραήλ can join a further group or explain the first (Gal.P3.H005).
- **Support.** Gal 6:15-16; Ps 124:5 and 127:6 Rahlfs, the closing blessing for Israel.
- **What would settle it.** The concept study of Israel and the people of God, read with Rom 9-11.

### R02-233. Where Paul's words to Cephas end (Gal 2:14, 2:16 or 2:21)

- **Books and records.** Galatians Gal.P3.H006 (matrix Gal.2.15a, 2.17a, 2.19a, speaker field; structure Gal.P3.S023).
- **Positions.** Undecided. The first person plural of 2:15-17 continues the address to a fellow Jew; the first person singular of 2:18-21 may still address Cephas or turn to the Galatians; 3:1 names the Galatians again (Gal.P3.H006).
- **What would settle it.** No further evidence is in the text; the record (speaker field) should carry both readings.

### R02-234. ἐπάθετε (Gal 3:4): "suffered" or "experienced"

- **Books and records.** Galatians Gal.P3.H007 (word-senses Gal.P3.W016).
- **Positions.** Undecided. The letter records no persecution of the Galatians, but speaks of persecution in 4:29 and 6:12 (Gal.P3.H007).
- **What would settle it.** The word study of πάσχω.

### R02-235. Who "some from James" and "those of the circumcision" (Gal 2:12) were

- **Books and records.** Galatians Gal.P3.H008 (referents Gal.P3.R017, R018; Acts 11:2; 15:1, 5, 24).
- **Positions.** Undecided: whether they were sent by James or only came from his circle; whether "those of the circumcision" are the same men, Jewish believers of a circumcision party, or Jews in general. Acts 15:24 says some who went out from Jerusalem had no instruction from the apostles (Gal.P3.H008).
- **What would settle it.** The Acts analyst's records and the concept study of the circumcision party.

### R02-236. Paul's visits to Jerusalem in Galatians and in Acts, with the date and the addressees of Galatians

- **Books and records.** Galatians Gal.P3.H009 (Gal 1:18; 2:1; 4:13; Acts 9:26-30; 11:30; 12:25; 15:1-29; 16:6; 18:23; reference of facts; authorship/Gal.json; Acts links Acts.9.26a>L0, Acts.15.1a>L0, Acts.26.19a>L3); Acts Acts.P3.H-10 (Acts.15.1a-15.30a; 11.27a; 12.25a; galatians queue.jsonl), Acts.P3.H-11 (Acts.26.19a). Related: R02-003 (the order of Paul's letters).
- **The matter.** Which visit in Acts is Gal 2:1-10 (Acts 15:2-29 or 11:30 / 12:25); with it, the date (reference of facts: Galatians AD 49-57, Hemer 49-50, Lightfoot 52-57) and the addressees (north or south Galatia); the sense of τὸ πρότερον in 4:13 (the first of two visits, or "formerly"); and the differences between Gal 1:22 and Acts 26:20, and between Gal 1:17-19 and Acts 9:26-28.
- **Positions.**
  1. Undecided. The text gives intervals but no place or year; the reference of facts records both positions, and so does the analyst. The conflicts named are recorded, not harmonized (Gal.P3.H009).
  2. Open. The issue and the persons agree best with Acts 15; the count of visits in Gal 1:18-2:1 agrees better with Acts 11:30. No parallel-account link between Acts 15 and Gal 2 is recorded for this reason; the links from Acts to Galatians stand on shared wording only (Acts.P3.H-10).
  3. Acts 26:20 (preaching "throughout all the region of Judea") and Gal 1:22 ("unknown by face to the churches of Judea") say different things, perhaps of different times or audiences; the text does not reconcile them, and the analyst does not (Acts.P3.H-11).
- **Support.** Gal 1:18; 1:22; 2:1-10; Acts 9:26-29; 11:30; 12:25; 15:2-29; 26:20 «πᾶσάν τε τὴν χώραν τῆς Ἰουδαίας».
- **What would settle it.** A council decision on the correlation, which would also narrow the date in the reference of facts (Gal.P3.H009); the concept council with the Galatians and Acts analysts (Acts.P3.H-10, H-11).

### R02-237. The law given through angels (Gal 3:19; Acts 7:53; Heb 2:2) and Deut 33:2 in the Greek

- **Books and records.** Galatians Gal.P3.H013 (link Gal.3.19a>L3; removed Gal.3.19a>L1, L2; referent Gal.P3.R037; Acts.7.51a>P3-L2).
- **Positions.** The three texts draw independently on one tradition; the nearest written ground is Deut 33:2 Rahlfs «ἄγγελοι μετ’ αὐτοῦ», which the Hebrew lacks (Gal.P3.H013).
- **What would settle it.** A link family for the tradition; Jewish reception of the tradition (tier 5) would illuminate it (citation needed: no such source in the library, per the record).

### R02-238. The scope of "us" in Gal 3:13-14 and 4:5

- **Books and records.** Galatians Gal.P3.H014 (synopses Gal.3.13a, Gal.4.4a).
- **Positions.** Undecided. "Those under the law" (4:5) and "the curse of the law" (3:13) point first to Israel; "that we might receive the promise of the Spirit" (3:14) and "we were enslaved under the elements" (4:3, said also of the Gentile Galatians in 4:8-9) widen it (Gal.P3.H014).
- **What would settle it.** The concept study of redemption and of the law.

### R02-239. οἱ περιτεμνόμενοι (Gal 6:13), and its variant

- **Books and records.** Galatians Gal.P3.H015 (referent Gal.P3.R008). Rule: R02-010.
- **Positions.** Undecided between "those who are circumcised" (the troublers, Jewish) and "those who are getting circumcised" (Gentile converts of the troublers' party). SBLGNT marks a variant at the word; the alternative usually reported is the perfect περιτετμημένοι (Gal.P3.H015).
- **What would settle it.** The referent study of the troublers; the apparatus (citation needed: not in the prepared text).

### R02-240. πνεῦμα in Gal 6:1: a human disposition or the Holy Spirit

- **Books and records.** Galatians Gal.P3.H016 (word-senses Gal.P3.W042; expression Gal.P3.E039).
- **Positions.** Undecided (Gal.P3.H016).
- **Support.** Gal 6:1 «ἐν πνεύματι πραΰτητος»; 1 Cor 4:21 (cited by the record). The register notes, beyond the record, that πραΰτης is among the fruit of the Spirit in Gal 5:23.
- **What would settle it.** The word study of πνεῦμα.

### R02-241. Whether Paul's illness was of the eyes (Gal 4:13-15; 6:11)

- **Books and records.** Galatians Gal.P3.H018 (expression Gal.P3.E031).
- **Positions.** Not shown by the text. "You would have torn out your eyes and given them to me" is a figure of devotion; that the weakness was of the eyes is an inference, and the large letters of 6:11 do not establish it (Gal.P3.H018).
- **What would settle it.** Nothing in the text; the record should not assert it.

### R02-242. Ishmael's "persecution" of Isaac (Gal 4:29; Gen 21:9)

- **Books and records.** Galatians Gal.P3.H019 (link Gal.4.28a>L1; Gen 21:9 Rahlfs παίζοντα, Hebrew מְצַחֵק).
- **Positions.** Paul reads the episode as persecution; Genesis does not describe it so. The record keeps Paul's reading and does not explain it from later Jewish tradition without a source (Gal.P3.H019).
- **What would settle it.** A source of the tier of Jewish reception in the library (citation needed).

## Hebrews

The other matters of Hebrews are gathered into R02-012 (Heb.P3.H.001, H.017, H.024), R02-008 (H.011, H.019) and R02-003 (H.018). The signature part of Heb.P3.H.002 is in R02-001.

### R02-243. The upper bound of the date of Hebrews in the reference of facts (AD 68)

- **Books and records.** Hebrews Heb.P3.H.002 (facts/order-of-writing.json, Heb; authorship/Heb.json). Related: R02-001, R02-003.
- **The matter.** The reference of facts gives Hebrews AD 49-68 (tradition). The analyst used it to direct every link (Old Testament earlier; Revelation, AD 81-96, later).
- **Positions.** The text gives no datable event: it shows a second generation (2:3), a former persecution without martyrdom (10:32-34; 12:4), and Timothy released (13:23). The earliest external witness in the authorship record, 1 Clement, is itself dated "traditionally c. AD 96", which gives only an upper limit near AD 96. The bound AD 68 is therefore narrower than the evidence in the authorship record; if Hebrews could be as late as the 90s, Revelation would overlap it, and the direction between them would be judged from the texts (Heb.P3.H.002). No record holds the opposite position. The reference itself states the ground of its bounds (read by the council member, not part of the record): the tradition that Paul wrote the book, reckoned "within Paul's ministry with Timothy, from Timothy's joining him (Acts 16:1-3, about AD 49-50 ...) to Paul's death (Jerome, AD 67/68)"; the bound AD 68 therefore stands or falls with the Pauline tradition, which Heb.P3.H.001 does not assume for the speaker label (R02-012).
- **Support.** Heb 2:3; 10:32-34; 12:4; 13:23; authorship/Heb.json (1 Clement, c. AD 96).
- **What would settle it.** A review of the upper bound of Hebrews with its sources by the agent entitled to write in `facts/` (under the amended instructions, the analyst who verifies); a signature only by an analyst who has verified it (Heb.P3.H.002). The date of 1 Clement (citation needed: the source of "c. AD 96" is not named in the record).

### R02-244. Heb 1:8 «Ὁ θρόνος σου ὁ θεός» and Ps 45:7-8 (vocative or nominative)

- **Books and records.** Hebrews Heb.P3.H.003 (Heb.1.5b; Ps 45:7 / LXX 44:7; Heb.P3.title.07); Psalms Ps.P3.H09 (word-senses Ps.P3.WS09; titles Ps.P3.T24; readings Ps.P3.RD08).
- **Positions.**
  1. Two readings: vocative ("Your throne, O God, is for ever"), addressing the Son as God; or nominative ("God is your throne for ever"). The frame πρὸς δὲ τὸν υἱόν and the parallel κύριε in 1:10, also addressed to the Son, favour the vocative; the grammar allows both (Heb.P3.H.003).
  2. At the Psalm end the vocative is judged. The tension between a king called God (45:7) and a God who anoints him ("God, your God", 45:8) is the text's own; it is recorded and not resolved; Heb 1:8-9 discloses it of the Son (Ps.P3.H09).
- **Support.** Ps 45:7 «כִּסְאֲךָ אֱלֹהִים עוֹלָם וָעֶד»; 45:8 «מְשָׁחֲךָ אֱלֹהִים אֱלֹהֶיךָ»; Rahlfs Ps 44:7 «ὁ θρόνος σου ὁ θεός»; Heb 1:8, 10.
- **What would settle it.** A study of the nominative-for-vocative ὁ θεός in the Greek Psalms and of the parallel address in 1:10, in the concept study of the Son's titles (Heb.P3.H.003); the council's concept study of the king as son of God and God's representative (Ps 2:7; 89:27-28; 110:1; Isa 9:5) (Ps.P3.H09).

### R02-245. The text of Heb 2:9: χωρὶς θεοῦ or χάριτι θεοῦ

- **Books and records.** Hebrews Heb.P3.H.004 (Heb.2.5b). Rule: R02-010.
- **Positions.** The fixed edition (pass3/prep/plain.md; pass2/prep/edition/Heb.tsv) reads «ὅπως ⸀χωρὶς θεοῦ ὑπὲρ παντὸς γεύσηται θανάτου», with the variant mark at χωρίς; Pass 1 (audit Heb-01) took it as confirmed by the morphology; Pass 2 notes name the other reading χάριτι θεοῦ. The two give different senses ("apart from God"; "by the grace of God"). The analyst quotes only the undisputed words of 2:9, leaves the verse out of the concept "the grace of God", and does not decide (Heb.P3.H.004).
- **What would settle it.** The project's policy on variants where the fixed edition's reading is disputed (R02-010), and a check of the edition's apparatus at 2:9 (citation needed).

### R02-246. The impossibility of renewing to repentance (Heb 6:4-6)

- **Books and records.** Hebrews Heb.P3.H.005 (Heb.6.4b, 10.26b, 12.14a).
- **Positions.** The text states the impossibility («ἀδύνατον ... πάλιν ἀνακαινίζειν εἰς μετάνοιαν»), and 10:26-31 and 12:17 say the same in other words. Whether those described had received salvation, or only its gifts, is not stated; 6:9 distinguishes the hearers ("better things ... belonging to salvation"). The warning is recorded as the text gives it, with no doctrine supplied (Heb.P3.H.005).
- **What would settle it.** The concept study of apostasy and perseverance, reading every warning of the book together.

### R02-247. The θυμιατήριον of Heb 9:4 and its place

- **Books and records.** Hebrews Heb.P3.H.006 (Heb.9.1b; Heb.P3.ref.55; Heb.P3.WS.028). Related: R02-077 (1 Kgs 8:9 and Heb 9:4).
- **Positions.** Undecided between censer (the only sense in the Greek Old Testament) and the altar of incense, whose place before the veil (Exod 30:6) Hebrews would then assign to the inner tent with ἔχουσα. The Hebrew of 1 Kgs 6:22 says the altar "belonged to the inner sanctuary" (אֲשֶׁר־לַדְּבִיר), which may explain ἔχουσα (Heb.P3.H.006).
- **Support.** Heb 9:4; Exod 30:1-6; Lev 16:12-13; 1 Kgs 6:22; 2 Chr 26:19; Ezek 8:11.
- **What would settle it.** The word study, with the Greek usage of Philo and Josephus (citation needed: Philo, Quis rerum divinarum heres 226; Josephus, Antiquities 3.147).

### R02-248. "Daily" (καθ’ ἡμέραν) at Heb 7:27 against the yearly Day of Atonement

- **Books and records.** Hebrews Heb.P3.H.007 (Heb.7.26a, 10.11b).
- **Positions.** Hebrews says the high priests offer daily first for their own sins and then for the people's; the order is that of Lev 16 (yearly). Sir 45:14 speaks of offerings twice every day, and Lev 6:13 LXX (MT 6:20) of the daily offering of Aaron and his sons; Hebrews may join the daily offerings and the yearly order. Not settled (Heb.P3.H.007).
- **Support.** Heb 7:27; 10:11; Lev 16:6, 11, 15; Lev 6:13 LXX; Sir 45:14.
- **What would settle it.** A concept study of the priesthood in Hebrews reading 5:1-3, 7:27, 9:7, 9:25 and 10:11 together.

### R02-249. The subject of Heb 11:11: Abraham or Sarah

- **Books and records.** Hebrews Heb.P3.H.008 (Heb.11.11a; Heb.P3.ref.26). Rule: R02-010.
- **Positions.** SBLGNT reads «Πίστει καὶ αὐτῇ Σάρρᾳ δύναμιν εἰς καταβολὴν σπέρματος ἔλαβεν». With the dative, Abraham is the subject ("with Sarah herself"), and καταβολὴ σπέρματος is the father's part; with a nominative Sarah, she is the subject. In 11:12 "from one" (ἀφ’ ἑνός, masculine) and "him as good as dead" point to Abraham. The matrix claim leaves both open, and so does the analyst (Heb.P3.H.008).
- **What would settle it.** The council, with the grammar of καταβολὴ σπέρματος and the text-critical evidence (citation needed).

### R02-250. Which departure Heb 11:27 means

- **Books and records.** Hebrews Heb.P3.H.009 (Heb.11.27a; Heb.P3.ref.37).
- **Positions.** Either Moses' flight to Midian (Exod 2:15), where Exodus says he feared (2:14), or the exodus (Exod 12-14). Hebrews says he did not fear the king's wrath and places the event before the Passover (11:28) (Heb.P3.H.009).
- **Support.** Heb 11:27-28; Exod 2:14-15; 10:28-29; 12:31-41.
- **What would settle it.** The concept study of faith in Hebrews 11 with the Exodus narrative.

### R02-251. The referent of αὐτήν in Heb 12:17: the repentance or the blessing

- **Books and records.** Hebrews Heb.P3.H.010 (Heb.12.14a).
- **Positions.** Esau sought "it" with tears: the repentance (μετανοίας, the nearer noun) or the blessing (τὴν εὐλογίαν). Gen 27:34, 38 has him seek the blessing with weeping (Heb.P3.H.010).
- **What would settle it.** The council, on the grammar and on Genesis.

### R02-252. «διὰ πνεύματος αἰωνίου» (Heb 9:14): the Holy Spirit or Christ's own spirit

- **Books and records.** Hebrews Heb.P3.H.012 (Heb.9.11b; Heb.P3.ref.12; Heb.P3.CORR.009).
- **Positions.** Undecided. Hebrews names the Holy Spirit with ἅγιον elsewhere (2:4; 3:7; 9:8; 10:15, 29); here it uses αἰώνιος, which it also uses of redemption (9:12), inheritance (9:15) and covenant (13:20) (Heb.P3.H.012).
- **What would settle it.** The concept study of the Spirit in Hebrews.

### R02-253. The source and text form of Heb 1:6: Deut 32:43 (Greek), the Odes, or Ps 97:7

- **Books and records.** Hebrews Heb.P3.H.013 (Heb.1.5b>L3); Psalms Ps.P3.H27 (synopses Ps.97.7a; hebrews/pass3; deuteronomy/pass3/handed-on.jsonl, which, as read, hands on no record on 32:43). Rule: R02-009.
- **Positions.**
  1. Hebrews' wording agrees with Odes 2:43 (with the article) and with the two clauses of Rahlfs' Deut 32:43 combined; the Masoretic text has no counterpart; Ps 96:7 LXX is related. The cited form is Greek; whether Hebrews cites Deuteronomy or the Odes form of the Song is not decided (Heb.P3.H.013).
  2. The wording «καὶ προσκυνησάτωσαν αὐτῷ πάντες ἄγγελοι θεοῦ» stands in the longer Greek of Deut 32:43; Ps 96:7 LXX «προσκυνήσατε αὐτῷ πάντες οἱ ἄγγελοι αὐτοῦ» is less close but shares the thought (Ps.P3.H27).
- **Support.** Rahlfs Deut 32:43; Odes 2:43; Rahlfs Ps 96:7; Ps 97:7 «הִשְׁתַּחֲווּ־לוֹ כָּל־אֱלֹהִים»; 4QDeut(q) (citation needed).
- **What would settle it.** The link families, with the Qumran evidence for Deut 32:43 (Heb.P3.H.013); the Hebrews analyst's evaluation, now given in Heb.P3.H.013 (Ps.P3.H27).

### R02-254. "The reproach of the Christ" (Heb 11:26)

- **Books and records.** Hebrews Heb.P3.H.014 (Heb.11.23a; Heb.11.23a>L4; Heb.P3.WS.037).
- **Positions.** Undecided between the reproach of Jesus the Christ, which Moses is said to have borne in advance, and the reproach of God's anointed people, as in Ps 88:51-52 LXX ("the reproach of your servants ... of your anointed"). 13:13 takes up the expression of Jesus (Heb.P3.H.014).
- **What would settle it.** The concept study of reproach and of the Christ in Hebrews.

### R02-255. The form and source of Heb 13:5, "I will never leave you nor forsake you"

- **Books and records.** Hebrews Heb.P3.H.015 (Heb.13.5a>L0, L1); Joshua Josh.P3.handed.13. Rule: R02-009.
- **Positions.**
  1. The form is in no Rahlfs passage; it combines the two verbs of Deut 31:6 (ἀνῇ, ἐγκαταλίπῃ) in the first person, as in Gen 28:15 and the Hebrew of Josh 1:5. Philo, Conf. 166, is reported to have the same form (Heb.P3.H.015).
  2. The promise is given to Joshua in Josh 1:5 («לֹא אַרְפְּךָ וְלֹא אֶעֶזְבֶךָּ») and Deut 31:8, and to the people in Deut 31:6. Hebrews applies it in the second person singular, which fits Josh 1:5 and Deut 31:8 better than 31:6; the Greek matches none of the Rahlfs texts word for word (Josh.P3.handed.13).
- **Support.** Deut 31:6, 8; Josh 1:5; Gen 28:15; 1 Chr 28:20 (WLC, Rahlfs, SBLGNT).
- **What would settle it.** The Greek text of Philo, De confusione linguarum 166 (citation needed: not in the library) (Heb.P3.H.015); the Hebrews analyst and the link family (Josh.P3.handed.13).

### R02-256. Ps 40:7: σῶμα (Hebrews) against ὠτία (Rahlfs) and "ears" (Hebrew)

- **Books and records.** Hebrews Heb.P3.H.016 (Heb.10.1b>L0; Heb.P3.reading.20); Psalms Ps.P3.H13 (word-senses Ps.P3.WS11; readings Ps.P3.RD06). Rule: R02-009.
- **Positions.**
  1. Hebrews cites σῶμα and builds 10:10 on it. Rahlfs prints ὠτία, against the great uncials, which Swete prints. Whether Hebrews follows a Greek text that already read σῶμα, or itself gives the reading, is not settled by Hebrews (Heb.P3.H.016).
  2. The Hebrew sense is the opened, obedient ear («אָזְנַיִם כָּרִיתָ לִּי»); Rahlfs «ὠτία δὲ κατηρτίσω μοι»; Hebrews reads σῶμα, as do the major uncials. The difference is recorded (Ps.P3.H13).
- **What would settle it.** The apparatus of the Göttingen Psalms at Ps 39:7 LXX (citation needed: not in the library) (both records); the link families.

### R02-257. The referent of τὸν κύριον in Heb 12:14

- **Books and records.** Hebrews Heb.P3.H.020 (Heb.12.14a; Heb.P3.ref.01).
- **Positions.** "Without which no one will see the Lord": God (the citations of 12:5-6) or Jesus (2:3; 7:14; 13:20). The text does not decide (Heb.P3.H.020).
- **What would settle it.** The concept study of seeing God.

### R02-258. διαθήκη at Heb 9:16-17: covenant or testament

- **Books and records.** Hebrews Heb.P3.H.021 (Heb.9.15b; Heb.P3.WS.025).
- **Positions.** Undecided; the argument of 9:15-22 turns on the death that puts the διαθήκη in force (Heb.P3.H.021).
- **What would settle it.** The word study of διαθήκη in Greek legal usage and the Greek Old Testament.

### R02-259. "The first tent" (Heb 9:8) and "the greater and more perfect tent" (9:11)

- **Books and records.** Hebrews Heb.P3.H.022 (Heb.9.1b, 9.11b; Heb.P3.ref.50, ref.51).
- **Positions.** At 9:8 "the first tent" may be the outer room or the whole earthly sanctuary; at 9:11 "through the greater tent" may name the place Christ passed through or the means. The text settles neither (Heb.P3.H.022).
- **Support.** Heb 8:2; 9:2-8, 11, 24; 10:20.
- **What would settle it.** The concept study of the heavenly sanctuary.

### R02-260. The leaders of Heb 13:7, 17, 24

- **Books and records.** Hebrews Heb.P3.H.023 (Heb.13.7a, 13.17a, 13.22a; Heb.P3.ref.48, ref.49).
- **Positions.** Probably two groups: former leaders whose course is ended (13:7 ἐλάλησαν, ἔκβασιν) and present leaders (13:17, 24); the text does not say so in one sentence (Heb.P3.H.023).
- **What would settle it.** The referent study of the leaders.

### R02-261. ὑπόστασις at Heb 3:14 and 11:1

- **Books and records.** Hebrews Heb.P3.H.025 (Heb.P3.WS.003; Heb.11.1a>L0, removed).
- **Positions.** Undecided among confidence, substance (reality given in advance), and assurance or title; at 1:3 the sense "being" is judged (Heb.P3.H.025).
- **What would settle it.** The word study of ὑπόστασις with the Greek Old Testament and papyri (citation needed).

### R02-262. Senses in Hebrews that the matrix claims had resolved, kept open

- **Books and records.** Hebrews Heb.P3.H.026 (Heb.P3.WS.004 (1:6), WS.006 (1:7), WS.020 (5:7), WS.027 (6:2), WS.032 (12:28), WS.033 (4:13), WS.035 (2:7, 9), WS.036 (12:1)).
- **Positions.** Each is kept open in the word-sense records with its reason; the matrix claims had stated them as resolved (Heb.P3.H.026).
- **What would settle it.** The word studies of each.
