# Dispute register of council member r03

Pass 3 concept council, "The dispute register" (brief `instructions/pass3/BRIEF-concept-council.md`). Member r03, 2026-12-29.

## Scope and how this register is made

- **Books.** The matters in the `pass3/handed-on.jsonl` of these books, in the order of writing given by the reference of facts (`facts/order-of-writing.md`): 1 Thessalonians, 2 Thessalonians, 2 Peter, 1 Corinthians, 2 Corinthians, Romans, Ephesians, Philippians, Colossians, Philemon, Matthew, John, Mark, Acts, 1 Timothy, 2 Timothy, Titus, Revelation. These files hold 300 handed-on records.
- **Gathering.** Where one matter is handed on by more than one book, the records are gathered into one entry, and every book and record concerned is named, also where the book lies outside my set. A record outside my set is named in an entry only where I have read that record in full and it hands on the same matter. Where an outside record touches the matter but asks a different question, it is named as a related record and is not gathered.
- **What each entry gives.** The matter; the books and records concerned; each position with its support, as the records state it; and what would settle it. Where a source would settle the matter, the source is named and the entry is marked **citation needed**.
- **What this register does not do.** It decides nothing. Following the brief, the standing council decides each matter after the list of concepts is approved. Positions are given as the analysts hold them. Where I checked a fact that bears on a matter, such as whether a file or a reading exists, the entry says what I checked and where, under "Note of the register". That note records evidence and is not a decision.
- **Changes queued.** The brief says that where a change to a book's records follows from the list, the register names the passage and the change, and the change is queued for the recursive re-reading. The list of concepts is not yet approved, so no change follows from it yet. This register queues no change.
- **Identifiers.** Entries R03-A01 to R03-A21 are matters of procedure, of link kinds and directions, of the edition and of the reference of facts that run across many books. Entries R03-001 onward are matters of reading. They are ordered by the earliest book of my set that hands them on, in the order of writing. Every handed-on record of my books is listed in `r03-accounting.jsonl` with the entry it is gathered into.
- **Form of reference.** A record is named by its book and its identifier as the book's `handed-on.jsonl` gives it, for example "Philemon H-01". Several books use the same short identifiers (H-01, H-02, ...), so the book is always named with them.

---

# Part A. Matters that run across many books

### R03-A01. Signatures on the reference of facts

- **Matter.** Analysts verified the fact for their book in `facts/order-of-writing.json` but did not append a signature. Each says that the brief limited their writing to the book's folder.
- **Handed on by (my books).** 1 Thessalonians 1Thess.P3.handed.9; 2 Thessalonians H-02; 2 Peter H-2Pet-11; 1 Corinthians 1Cor.P3.H01; 2 Corinthians 2Cor.HO15; Romans Rom.P3.handed.18; Ephesians Eph.P3.HO001; Philippians Phil.P3.H.001; Philemon H-11; Titus Titus.handon.7.
- **Handed on by (other books, same matter).** James H-Jas-01; Luke Luke.P3.H-12 (also the fact that the Old Testament precedes the New); 1 Peter H-1Pet-02; 1 John H-1Jn-16; 2 John H-08; 3 John H-06 (also a quoted rendering); Jude H-Jude-04; Galatians Gal.P3.H017; Hebrews Heb.P3.H.002. In the Old Testament: Gen.P3.H.016; Exod.P3.H03; H-Job-01; Ps.P3.H02; H-Lev-01; Num.P3.H.001; Deut.ho.1; Josh.P3.handed.4; 1Sam.ho.2; 2Sam.ho.1; H-Ruth-01; H-Eccl-01; H-Song-01; H-Prov-01; Obad.P3.H09; Jonah.P3.H-14; H-Amos-01; H-Hos-01; H-Mic-01; Isa.P3.H01; H-Joel-01; H-Hab-01; H-Zeph-01; H-Dan-21; Jer.P3.H-15; Ezek.ho.1; Lam.P3.H03; 1Kgs.P3.H-02; 2 Kings H-05; 1Chr.handon.1; 2Chr.P3.handed.01; Hag.ho.1; H-Zech-01; H-Esth-06; Mal.ho.1; Ezra.ho.2; Neh.ho.3. (Judg.P3.H03, Nah.P3.handed.1 and Revelation Rev.P3.H01 concern the date itself; see R03-183 for Revelation.)
- **What each analyst verified (my books).** 1 Thessalonians: the relative time from the text (3:6 Ἄρτι; 2:17; 3:1; 2:2), in agreement with Acts 16-18; the absolute years rest on the Gallio inscription, which was not read. 2 Thessalonians: 2 Thessalonians after 1 Thessalonians (2:15; 3:10-12 recalling 1 Thess 4:11; 3:17). 2 Peter: the entry AD 50-68 by tradition, checked against the documents it names. 1 Corinthians: nothing against AD 53-55 (16:8; 3:6; 16:1-4). 2 Corinthians: consistent with AD 55-57 (8:10; 9:2; 1:16; 13:1). Romans: consistent with AD 55-58 (15:19-29; 16:1, 22-23). Ephesians: Paul named and a prisoner (1:1; 3:1; 4:1; 6:20); place not named. Philippians: in bonds, praetorium, Caesar's household (1:7, 13; 4:22). Philemon: Paul a prisoner, release expected; the years rest on the record's reckoning of Acts, not on Philemon. Titus: author named (1:1); setting not narrated in Acts (1:5; 3:12); years by the tradition reported by Jerome.
- **Positions.**
  1. The analysts' position (all records): the fact was verified and found right, but the brief confined their writing to the book's folder, so no signature was written. They ask that the agent entitled to write in `facts/` append the signature, or that they be told how to sign.
  2. Micah (H-Mic-01) states the question as a conflict between the instructions to sign and the rule that the analyst writes only in the book's folder.
- **What would settle it.** The procedural question is answered by the Pass 3 instructions as they now stand on branch pass3 (section "Reference of facts", commit 161da6c of 2026-12-29 15:31 UTC, after these records were written): "The analyst writes each signature and each correction in the reference, notwithstanding any limit that the brief sets on where else to write." What remains is the signatures themselves. Each is to be written by an analyst who has verified the fact, with date, time (UTC) and analyst identifier, in the fact's own list `signatures`. The council cannot sign on another analyst's behalf without verifying the fact itself. For 1 Thessalonians the absolute years still rest on the Gallio inscription, unread: **citation needed** (an edition of the Delphi inscription of Gallio, tier 2).
- **Related.** R03-A03 (the place of writing of Philippians bears on its date and order); R03-183 (the date of Revelation); R03-195 (the identity of John).

### R03-A02. Links between books whose order of writing the reference of facts leaves open: the general rule

- **Matter.** The reference of facts gives many New Testament books overlapping ranges and leaves the direction of a link between them to the analysts (`order-of-writing.md`, "The rule"). Where the texts do not show which is later, how is the relation to be recorded?
- **Handed on by (my books).** 1 Thessalonians 1Thess.P3.handed.10 (James, Luke 21:34-36, 1 Pet 3:9); 2 Corinthians 2Cor.HO1 (Galatians, 1 Peter, James, Hebrews, Jude, 2 Peter, Luke); Titus Titus.handon.1 (Titus with 1-2 Timothy; also R03-A05); 1 Timothy 1Tim.ho.1 (1 Timothy with Titus and 1 Peter; also R03-A05); John H-22 (John 21:24 and 3 John 12); Revelation Rev.P3.H02 (Revelation and John, ἐξεκέντησαν of Zech 12:10).
- **Handed on by (other books, same matter).** James H-Jas-02 (James and 1 Peter); Luke Luke.P3.H-01 (Luke 21:34-36 and 1 Thess 5:1-3); 1 Peter H-1Pet-03; 1 John H-1Jn-02; 2 John H-01; 3 John H-02; Galatians Gal.P3.H010; Hebrews Heb.P3.H.018. The same question for Old Testament pairs is handed on in Exod.P3.H01, H-Job-07, H-Lev-04, Isa.P3.H02, Jer.P3.H-01, 1Sam.ho.1, 1Kgs.P3.H-01, H-Hos-09, H-Mic-08, H-Joel-13, H-Hab-07, H-Zeph-02, Lam.P3.H01, Ezek.ho.18, Ezra.ho.1, Neh.ho.1, Hag.ho.11, Mal.ho.3, Obad.P3.H01, Jonah.P3.H-01 and H-Ruth-03, and for particular pairs in many other records of those books.
- **Positions.**
  1. *Hold each relation once, at one end, with the direction recorded as undecided or "not fixed".* Ephesians (Eph.P3.HO002, through R03-A04), Colossians, Philemon, Titus, 1 Timothy, Acts (Acts.P3.H-14), Luke, James, 1 Peter, 2 John, 3 John and Revelation (Rev.P3.H02, which kept its link to John 19:37 without deciding which is later). Support: the reference of facts makes the books overlap; no text names or quotes the other. 1 Timothy adds that most of its parallels with Titus are now recorded twice in opposite directions and asks that each be recorded once.
  2. *Make no link from the end that may be earlier; record observations only, and leave the direction to the analyst of the other book.* 1 Thessalonians (to James, Luke, 1 Peter); 2 Corinthians (no link treats either book of an overlapping pair as earlier); Hebrews (Heb.P3.H.018 holds observations, not links, with Colossians and James). Support: a link points from the later text to the earlier, and the texts do not show which is later.
  3. *Narrow the order in the reference of facts.* 2 Corinthians and Galatians ask for a fact added with its sources; the Romans analyst asks the same (R03-A03). Support: the instruction that a missing fact is established from sources and added.
  4. John H-22: the direction between John 21:24 and 3 John 12 (καὶ οἴδαμεν / οἶδας ὅτι ἡ μαρτυρία ... ἀληθής ἐστιν) is not shown; the 3 John analyst's judgement is awaited. 3 John H-02 keeps its links with the direction open.
- **What would settle it.** A rule of the standing council or of the link families for relations between books whose order is not given: for example one record, at one end, with a kind that does not imply direction, or a narrower order added to the reference of facts with its sources. The instructions ("Links") say only that a link points in the order of writing as the reference gives it, and the reference leaves overlapping pairs to the analysts.
- **Related.** R03-A03, R03-A04, R03-A05 (particular orders); R03-A06 (parallel accounts in the Gospels); R03-A08 (words of Jesus); R03-016 (2 Peter and Jude).

### R03-A03. The relative order of Romans, 1-2 Corinthians, Galatians and Philippians, and the place of writing of Philippians

- **Matter.** Whether Romans, 2 Corinthians and Galatians are earlier than Philippians; whether Romans is later than 1-2 Corinthians; and whether Philippians was written at Rome, Caesarea or Ephesus.
- **Handed on by.** Romans Rom.P3.handed.10; Philippians Phil.P3.H.002 and Phil.P3.H.003; Galatians Gal.P3.H010 (outside my set, same matter for Galatians); 2 Corinthians 2Cor.HO1 (for its pairs; see R03-A02).
- **Records concerned.** Rom.15.25a>L0, Rom.15.25a>P3.24, Rom.15.17a>P3.23; removed Rom.11.1a>L4 and Rom.16.17a>L1; Phil.P3.L.031, L.032, L.035, L.036, L.039-L.046, L.050, L.052-L.054, L.059-L.061; word-senses Phil.P3.WS.026 (πραιτώριον); the "other positions" of the Philippians fact (an Ephesian imprisonment, AD 53-55).
- **Positions.**
  1. *Philippians analyst:* Romans, 2 Corinthians and Galatians are earlier than Philippians. Support: Rom 15:25-32 plans the journey to Jerusalem while Paul is free; 2 Corinthians and Galatians are written while he travels free; Philippians is written in bonds that, on the testimony of the reference, follow the arrest of Acts 21 (Phil 1:7, 13; Acts 21:33).
  2. *Romans analyst:* Romans is later than 1-2 Corinthians, by the collection (Rom 15:25-26 against 1 Cor 16:1-4 and 2 Cor 8-9) and by Rom 15:24 against 2 Cor 10:16. The order with Galatians, Philippians, James, 1 Peter and Luke is undecided, because the ranges overlap (Romans 55-58; Philippians 57-62). The Romans and Philippians analysts agree on the removals of Rom.11.1a>L4 and Rom.16.17a>L1, which were removed on kind, not on direction. They differ on whether the order is settled.
  3. *Galatians analyst:* both positions in the reference place Galatians before Romans and the prison letters, but the reference lists them as overlapping, so direction was not used as the ground of any removal.
  4. *On the place of writing (Philippians analyst):* Rome is the reading the text most readily bears, but the text does not name the place. πραιτώριον (1:13) may name the guard or a governor's residence (Acts 23:35 τῷ πραιτωρίῳ τοῦ Ἡρῴδου); "those of Caesar's household" (4:22) were imperial slaves and freedmen, who served in provinces as well as in Rome. On the Ephesian hypothesis Romans, 2 Corinthians and Galatians would be later than Philippians, and the links completed from Philippians to them would point the wrong way.
- **What would settle it.** A decision on the relative order, written into the reference of facts with its sources, and every affected link direction checked. The order depends on the place of writing. **Citation needed**: a tier 2 or 3 source on members of Caesar's household serving outside Rome (the Philippians record names P. R. C. Weaver, *Familia Caesaris*, not in the library).
- **Related.** R03-A07 (Phil.P3.H.005, the reverse-direction duplicates on 2 Corinthians).

### R03-A04. Links between the letters of one sending: Ephesians, Colossians, Philemon (with Philippians and 1 Peter)

- **Matter.** How to hold links between Ephesians, Colossians and Philemon, which the texts show to be of one sending, and between these and Philippians and 1 Peter, when neither the texts nor the reference give their order.
- **Handed on by.** Ephesians Eph.P3.HO002; Colossians Col.ho.1 (also Hebrews and 1 Peter); Philemon H-02; Philippians Phil.P3.H.004 (also 1 Timothy).
- **Records concerned.** Ephesians links.jsonl (26 completed parallels); Colossians links Col.L.pending (16 ids); Philemon links to Col 1:3; 4:9, 10, 12, 14, 17 and Eph 1:15; Phil.P3.L.055 (Phil.2.9a>L2 to Eph 1:21) and its reverse duplicate Eph.1.20a>L6.
- **Positions.** All four records agree that no direction can be fixed. Support: Tychicus is sent with nearly the same words (Eph 6:21-22; Col 4:7-8); Onesimus is sent back (Phlm 1:12; Col 4:9); the household code (Eph 5:22-6:9; Col 3:18-4:1) and Eph 4:22-24 / Col 3:9-10 are close; the reference gives Ephesians, Philippians, Colossians and Philemon AD 57-62. They differ in the form proposed:
  1. *Ephesians:* hold each relation once, at one end, with the direction "undecided"; where the other book also holds it, one of the pair must go.
  2. *Colossians:* hold the links without a direction.
  3. *Philemon:* record the links with no direction; distinctive sequences of one sending (Phlm 1:4-5 with Col 1:3-4 and Eph 1:15-16) are kept as links (see R03-A09).
  4. *Philippians:* the Eph 1:21 link was completed with its direction left open; Eph.1.20a>L6 duplicates it in the other direction, and one of the two is to be removed once the order is decided.
- **What would settle it.** A rule of the council or of the link families for parallels of one sending: one record, at one end, with the direction stated as undecided.
- **Related.** R03-A02; R03-A09; R03-087 (the letter from Laodicea).

### R03-A05. The letters to Timothy and Titus: their order among themselves, and against Acts, Matthew and 1 Peter

- **Matter.** Which of 1 Timothy, 2 Timothy and Titus is later, and whether Acts and Matthew were written before or after 2 Timothy, where the events and words they record are earlier.
- **Handed on by.** Titus Titus.handon.1; 1 Timothy 1Tim.ho.1 (Titus and 1 Peter); 2 Timothy 2Tim.P3.H03 (Acts and Matthew); Acts Acts.P3.H-14 (Matthew, Mark, John, 1 Peter, 2 Timothy; and Mark 16:18 with Acts 28:3-6).
- **Records concerned.** 1Tim.links.titus (10 links), 1Tim.2.8a>L0, 1Tim.3.16a>N1; Titus.1.1a>L1, Titus.1.10a>L0, Titus.1.12a>L0, Titus.2.3a>L0, Titus.3.8a, Titus.3.8a>L0, Titus.1.5b>N1; 1Pet.3.1a; 2Tim.2.11a>L0 (Matt 10:33); 2Tim.3.10a>L0, L1 (Acts 14:19; 13:50); 2Tim.4.6a>L2 (Acts 20:24); Acts.16.1a, Acts.20.22a, Acts.20.25a; the Acts links to Matthew, Mark, John, 1 Peter and 2 Timothy held with direction not fixed.
- **Positions.**
  1. *Titus and 1 Timothy:* the texts do not decide which of the three letters is later; the reference gives all three AD 62-68 by tradition; none names or quotes another. The parallels (Titus 1:5-9 with 1 Tim 3:1-7; Titus 3:9-11 with 2 Tim 2:23; Titus 1:14 with 1 Tim 1:4 and 2 Tim 4:4) are repetitions of the same author's instructions, not citations. Most of the 1 Timothy-Titus relations are recorded twice in opposite directions.
  2. *2 Timothy:* the events of Acts are earlier than the situation of 2 Tim 4:6-8 (Acts ends with Paul under guard in Rome, 28:30), and Matt 10:33 records a saying spoken before either text; that shows that the events are earlier, not that the books were. The links from 2 Timothy to the earlier events and words are recorded, with the order of the writings stated as not settled. (For 2 Timothy's position that Romans, Titus, Colossians, Philippians, Philemon and 1 Timothy are earlier than 2 Timothy, see R03-A07.)
  3. *Acts:* no direction can be fixed with Matthew, Mark, John, 1 Peter and 2 Timothy; only Luke is fixed as earlier (Acts 1:1). No link rests on Mark 16:9-20 alone, which the project's text prints in double brackets.
- **What would settle it.** A decision of the standing council on how to record links where the events are earlier but the order of the writings is not settled, and on a kind that does not imply direction (Titus asks for this); or a narrower order in the reference of facts.
- **Related.** R03-A02; R03-A07; R03-A16 (Mark 16:9-20); R03-144 (the setting of 2 Timothy against the end of Acts); R03-159 (1 Tim 5:18 and Luke).

### R03-A06. Parallel accounts: accounts of the same event or saying in the Gospels, Acts and the letters

- **Matter.** Whether two accounts of one event or saying, where neither cites the other, are links in the Pass 3 sense; what their direction is; and how they are kept.
- **Handed on by (my books).** Matthew H-01 (354 links typed "parallel account"); Mark Mark.P3.H-01 (299 records); John H-16; Acts Acts.P3.H-16 (the use of the kind); 2 Corinthians 2Cor.HO3 (Acts' narrative of events told in the letter); 2 Peter H-2Pet-02 (2 Pet 1:16-18 and the Synoptic transfiguration; 2 Pet 2:20 and the saying of the returning spirit); 1 Timothy 1Tim.ho.2 (1 Tim 6:13 and the trial before Pilate).
- **Handed on by (other books, same matter).** Luke Luke.P3.H-01 (323 links); Zechariah H-Zech-13 (in part: "parallel account" where the two texts do not report one event).
- **Records concerned.** Matt.P3.links.parallel-accounts; Mark.P3.links.parallel-accounts; John links.jsonl ("parallel account" links kept and corrected; reclassified where the events differ: Luke 7:38; Mark 1:11; Matt 18:18); 2 Corinthians removals 2Cor.1.18b>L0, 2Cor.2.12a>L0, 2Cor.11.22b>L0, L1, 2Cor.11.30b>L1 and readings 2Cor.RD22, RD23; Acts.9.23a>P3-L0, Acts.14.19a>P3-L0, Acts.16.22a>L0, Acts.18.4a>P3-L1, Acts.20.1a>P3-L0; 2Pet.1.16a>L0, L1, L2; 2Pet.2.20a>L1, L2; Mark.P3.H-20; 1Tim.6.11b>L0, 1Tim.6.11b>L3, John.18.36a.
- **Positions.**
  1. *Keep them as cross-references between accounts, without direction; Mark's priority is not assumed* (Matthew, Mark, Luke). A parallel account is a second testimony to the same event or saying, not a later author taking up an earlier text; the Gospels overlap in the reference of facts and none names or quotes another.
  2. *Keep them as links where the wording corresponds, with no direction asserted beyond the order of writing; reclassify where the events differ* (John).
  3. *Restrict the kind to accounts of the same event:* places that share teaching are "repetition"; places that tell like events at different times are "allusion" or observation (Acts). Pass 2 used the kind more widely.
  4. *A later narrative of the same event that takes up no words of the letter is a relation of referents and events, not a link* (2 Corinthians, against the Acts analyst, who holds the five Acts records as links from the Acts end). The only shared words are those any account of the event would use (ῥαβδίζω, Μακεδονία, Damascus, the wall).
  5. *2 Peter:* the links from 2 Pet 1:16-18 to the transfiguration accounts are held: 2 Peter reports what Peter heard on the mountain and refers to the event, not to a written Gospel. Its form (ὁ υἱός μου ὁ ἀγαπητός μου οὗτός ἐστιν, εἰς ὃν ἐγὼ εὐδόκησα) agrees with Matt 17:5 in εὐδόκησα and differs from all three in order and in εἰς ὅν. The reference gives 2 Peter AD 50-68, Matthew 60-68, Mark 60-, Luke 30-64.
  6. *1 Timothy:* the kind for 1 Tim 6:13 is "names the event narrated": it refers to an event that all four Gospels narrate and shares John's verb μαρτυρέω, without showing that it takes up John's wording. Pass 2 typed it callback; the John analyst typed it allusion.
  7. *Zechariah:* "parallel account" should not be used where the two texts do not report one event.
- **What would settle it.** A ruling of the link families and the standing council for the four Gospels and Acts together: whether parallel accounts are links, what their direction is, and how they are kept (Matthew and Mark ask for one ruling for all four Gospels; 2 Peter asks for a link type without direction, or a link to the event's earliest written account).
- **Related.** R03-A02; R03-A08; R03-128 (one occasion or two).

### R03-A07. Links that point from the earlier text to the later, and duplicates awaiting removal at the far end

- **Matter.** Records held by one book that point the wrong way by the order of writing, or duplicate a relation already held in the right direction at the other end, or rest on a formula or a name only, and which the other book's analyst has asked to be removed or reversed.
- **Handed on by (my books).** 2 Timothy 2Tim.P3.H08 (inbound links from earlier books); Titus Titus.handon.6 (inbound links judged wrong in direction or basis); Philippians Phil.P3.H.005 (reverse duplicates on 2 Corinthians); Colossians Col.ho.7 (the incoming "formula" link from 2 Thess 3:17).
- **Related records outside my set (same kind of request, other books).** Joshua Josh.P3.handed.17; Ruth H-Ruth-04 and H-Ruth-06; 2 Kings H-03; Nehemiah Neh.ho.2; Esther H-Esth-03; 1 Chronicles 1Chr.handon.13; Jude H-Jude-09 (the record 2Pet.3.17a → Jude.1.24a; see R03-016).
- **The records named.**
  - 2 Timothy: Rom.16.3a; Titus.1.1a, Titus.3.3a, Titus.3.8a, Titus.3.9a, Titus.1.12a; Col.4.7a; Phil.1.21a, Phil.2.17a (already removed by the Philippians analyst); Phlm.1.23a; 1Tim.1.1a, 1Tim.4.11b, 1Tim.6.3a, 1Tim.6.11b, 1Tim.3.1b, 1Tim.4.1b, 1Tim.2.1b, 1Tim.4.6b, 1Tim.5.19a; Acts.16.1a, Acts.20.22a, Acts.20.25a; Jas.1.12a; 1Pet.4.1a.
  - Titus: Gal.1.1b → Titus 2:14 (duplicates Titus.2.11a>L6); Eph.2.1a → Titus 3:3, Eph.2.8a → Titus 3:5, Eph.5.25a → Titus 2:14 (duplicate Titus.3.3a>L0, L1 and Titus.2.11a>L7); Col.4.7a → Titus 3:12 and Acts.18.24a → Titus 3:13 (a personal name only; see R03-A10); Acts.2.32a → Titus 3:6 (a real relation of content, direction undecided); 1Tim.3.1b, 1Tim.4.6b, 2Tim.2.11a → Titus 3:8 (the formula πιστὸς ὁ λόγος only, to be occurrences of the expression Titus.expr.14); 2Tim.3.12a → Titus 2:12 (a common pair of words, judged not a link).
  - Philippians: 2Cor.11.7a>L1 (to Phil 4:14) and 2Cor.11.22b>L4 (to Phil 3:4), which the same relations held on Philippians (Phil.3.4a>L2, Phil.4.14a>L1) replace. The Romans, Galatians and Philemon analysts have already removed their duplicates (Rom.11.1a>L4, Rom.16.17a>L1, Gal.1.13a>L1, Phlm.1.23a>L4).
  - Colossians: the link at 2Thess.3.17a to Col 4:18 should point from Col 4:18 to 2 Thess 3:17 and carry a type other than "formula"; Colossians added it from its own end (Col.L.new.12; Col.corr.8).
- **Positions.**
  1. *The requesting analysts:* these records point the wrong way or rest on a formula or name, and should be removed or reversed at the far end. 2 Timothy holds that Romans, Titus, Colossians, Philippians, Philemon and 1 Timothy are earlier than 2 Timothy (running log item 1; 2 Tim 4:6-8; 1 Tim 3:14; 4:13; Titus 3:12; Phil 1:25; 2:24; Phlm 22; Col 4:14 and Phlm 24 against 2 Tim 4:10). Titus holds Galatians earlier than Titus (Galatians AD 49-57) and the Ephesians links wrong "on the reference's own bases".
  2. *The positions of the far-end analysts* are not stated in these records, except where they have already acted (Philippians removed Phil.1.21a and Phil.2.17a; Romans, Galatians and Philemon removed their duplicates). The order of the letters to Timothy and Titus among themselves is itself undecided in Titus.handon.1 and 1Tim.ho.1 (R03-A05), which bears on the 1 Timothy and Titus records that 2 Timothy names.
  3. *Philippians and 2 Corinthians:* the direction depends on R03-A03.
- **What would settle it.** The analysts of the books that hold the records, in the recursive re-reading, or the council; then the link families. For the Philippians-2 Corinthians pair, the decision of R03-A03. For the 1 Timothy-Titus-2 Timothy records, the decision of R03-A05.
- **Note of the register.** Philippians H.005 says that the 2 Corinthians analyst "has not yet written a links file". On branch pass3 as I read it (2026-12-29), `2-corinthians/pass3/links.jsonl` exists and records both 2Cor.11.7a>L1 and 2Cor.11.22b>L4 with the action "removed", for the reason that Philippians is later and the Philippians end holds the relation. The part of Phil.P3.H.005 that concerns those two records is therefore already answered by the 2 Corinthians analyst; the order on which both rest is still the matter of R03-A03.

### R03-A08. Letters and the words of Jesus recorded in Gospels written later or in overlapping years

- **Matter.** How to record a relation between a letter that presupposes or carries a word of Jesus and a Gospel, later or overlapping in the order of writing, that records the same word. A link from the Gospel to the letter would say that the Gospel takes up the letter; a link from the letter to the Gospel would point against the order of writing.
- **Handed on by (my books).** 1 Thessalonians 1Thess.P3.handed.6 (4:15-5:6 and Matt 24, Luke 12 and 21); 2 Thessalonians H-01 (2:1-12 and Matt 24, Mark 13, Luke 21); Matthew H-02 (Matt 24 and 2 Thess 2) and H-18 (Matt 19:6 / 1 Cor 7:10; Matt 26:26 / 1 Cor 11:23-24; Matt 17:20 / 1 Cor 13:2); Mark Mark.P3.H-03 (Mark 13 and 2 Thess 2; Mark 7:7-8 and Col 2:8, 22; Mark 14:22-24 and 1 Cor 11:23-25); 1 Corinthians 1Cor.P3.H02 (1 Corinthians and Luke: 9:12; 11:23; 15:3); 2 Peter H-2Pet-10 (2 Pet 1:14 and John 21:18-19); 2 Timothy 2Tim.P3.H03 (in part: 2 Tim 2:12 and Matt 10:33; see R03-A05).
- **Handed on by (other books, same matter).** Luke Luke.P3.H-02 (Luke 22:19-20 and 1 Cor 11:23-25); 2 John H-02 (2 John 4-6 and John 13:34; 15:12; 14:16-17); James H-Jas-05 (Jas 5:12 and Matt 5:34-37); 1 Peter H-1Pet-04 (1 Pet 3:14; 4:13-14 and Matt 5:10-12); 1 John H-1Jn-01.
- **Records concerned (my books).** 1Thess.4.13b, 1Thess.5.1b; Matt.24.29a, Matt.24.42a; Luke.12.39a, Luke.21.34a; 2Thess.2.1b, 2Thess.2.9b; Matt.24.3a, 24.6a, 24.23a; Mark.13.5b; Matt.P3.links.2thess-queue; Matt.P3.links.1cor-queue; 1Cor.7.10a>L1, 1Cor.11.23b>L4, 1Cor.13.1a>L0 (removed); Mark.13.5b>L2, Mark.7.1b>L2, Mark.4.13a>L2, Mark.14.22a>L3; 1Cor.9.12a>L0, 1Cor.11.23b>L0, 1Cor.15.3b>L1; 2Pet.1.12a, 2Pet.1.12a>L1 (removed).
- **The wording the records give.** θροέομαι occurs only in Matt 24:6, Mark 13:7 and 2 Thess 2:2; μή τις ὑμᾶς πλανήσῃ (Matt 24:4) beside μή τις ὑμᾶς ἐξαπατήσῃ (2 Thess 2:3); σημεῖα καὶ τέρατα that deceive (Matt 24:24; 2 Thess 2:9-11); ἐπισυνάξουσιν / ἐπισυναγωγῆς; οὔπω τὸ τέλος and Luke 21:9 δεῖ γὰρ ταῦτα γενέσθαι πρῶτον beside 2 Thess 2:3 πρῶτον. 1 Thess 4:15 ἐν λόγῳ κυρίου; 5:2 αὐτοὶ γὰρ ἀκριβῶς οἴδατε. 1 Cor 7:10 and 11:23 name the Lord as the source. Luke 22:19 and 1 Cor 11:24 share τοῦτο ποιεῖτε εἰς τὴν ἐμὴν ἀνάμνησιν.
- **Positions.**
  1. *No link; record an observation* (2 Thessalonians, Matthew, Mark, 1 Thessalonians "from this end"). Support: the Gospels do not show that they take up the letters, and the order of writing forbids a link from the letter to the later Gospel. Both texts rest on the Lord's word (1 Thess 4:15; 2 Thess 2:5, 15; 1 Cor 11:23).
  2. *Link from the letter to the Gospel's record of the word, with the direction resting on the time of the spoken word, not of the book* (2 John, agreeing with the John analyst's John.P3.reading.26; 1 John keeps its links pointing from 1 John to the Gospels' record of the words, without judging the order of the books). Support: the letter refers to the commandment as heard "from the beginning" (2 John 4-6; 1 John 2:7, 24; 3:11; 4:21).
  3. *Hold the link without direction* (1 Peter for Matt 5:10-12; Luke and 1 Corinthians for Luke 22 / 1 Cor 11, kept at the 1 Corinthians end with direction unsettled; James holds only Jas 5:12 / Matt 5:34-37 as a link, other places sharing common words only).
  4. *2 Peter 1:14 and John 21:18-19:* observation only. The event is plausibly the same, but 2 Peter cites a word of the Lord to Peter, not John's account; there is no shared wording (ταχινή does not appear in John 21), and the books overlap.
- **What would settle it.** A ruling of the standing council (with the link families) on how a letter that presupposes Jesus' teaching is related to a later or overlapping Gospel that records it: a link to the passage, to the saying as an event, a relation of both to the spoken word, or an observation. Several records ask for the rule to be one for the whole matrix.
- **Related.** R03-A02; R03-A05; R03-A06.

### R03-A09. The same author's wording in two letters: restatement, formula, or expression

- **Matter.** Whether wording that one author uses in two letters (a restated teaching, a recalled fact, a fixed formula of greeting, oath, blessing or closing, a declared practice and its later instance) is a textual link or a lexicon record of the author's usage; and if a link, under what kind and in what direction.
- **Handed on by (my books).** 1 Thessalonians 1Thess.P3.handed.11; 2 Thessalonians H-03 (2 Thess 3:13 / Gal 6:9) and H-08 (the autograph greeting, 2 Thess 3:17 with 1 Cor 16:21, Col 4:18, Gal 6:11, Phlm 19; μὴ συναναμίγνυσθαι, 2 Thess 3:14 with 1 Cor 5:9, 11); 1 Corinthians 1Cor.P3.H03 and 1Cor.P3.H04 (the answer to 2 Thessalonians H-08); 2 Corinthians 2Cor.HO2; Romans Rom.P3.handed.11; Philippians Phil.P3.H.006; Philemon H-01; Colossians Col.ho.7 (in part: no link is typed "formula"); Titus Titus.handon.6 (in part: πιστὸς ὁ λόγος).
- **Handed on by (other books, same matter).** Galatians Gal.P3.H011; 2 John H-03; 3 John H-01; 2 Kings H-08 (removal of links sharing only a refrain or formula).
- **Records concerned.** 2Thess links to 1Thess (typed repetition or callback); 1Cor.15.51a>L0; 1Cor.15.9b>L0; Rom.13.11a>L1, Rom.12.17a>L2; 2Thess.3.13b>L0 (removed); Gal.6.9a; 2Thess.3.17a>L0, L1 and 2Thess.3.14a>L1 (removed); 1Cor.16.19a, 1Cor.5.9a; Col.4.18a; Gal.6.11a; Gal.1.13a>L0 (removed by the Galatians analyst); the Philippians links typed "restatement by the same author"; 2Cor.5.16a>L0, 2Cor.9.6a>L1, 2Cor.12.19a>L1 and the 2 Corinthians removals to Romans, Ephesians, Philippians, Colossians; Rom.5.9a>L0, Rom.14.7a>L0, Rom.14.10a>L1, Rom.15.17a>L1; Rom.3.19a>L1, Rom.4.1a>L1, Rom.6.5a>L0, Rom.10.4a>L1; Phil.P3.L.002-L.013, Phil.P3.L.041, Phil.P3.E.001, E.002, E.039; Gal.6.14a>L2, Gal.6.7a>L0; Eph.1.11a>L1; Phlm.1.1a>L0, L2; 1.4a>L2; 1.8a>L1, L2; 1.17a>L0, L1; 1.23a>L1, L4; 2John.1.12a>L0, L1 (removed); 3John.1.1a>L0, 1.2a>L0, 1.13a>L0 (removed), 3John.1.12a>L0 (removed).
- **Positions.**
  1. *Not a link where the letters go to different churches; record the wording as an expression with all its occurrences* (Galatians; 2 Corinthians; Philemon; 2 John; 3 John; 2 Thessalonians for 3:13 / Gal 6:9 and for the autograph greeting and μὴ συναναμίγνυσθαι; 1 Corinthians for those two, withdrawing its earlier proposal, running log item 18). Support: neither text takes up the other; neither church could read the other letter; the brief says that sharing a word or a sense does not by itself make a link, and the specification that sharing a sense does not make a textual link. 2 Corinthians adds: *a repetition to the same church (1 Corinthians to 2 Corinthians) is a link*, since the hearers knew the earlier words. Philemon adds: *distinctive sequences of letters of one sending are kept as links* (Phlm 1:4-5 with Col 1:3-4 and Eph 1:15-16). 3 John adds: *a teaching restated (3 John 11 / 1 John 3:6-10) is kept as a link.*
  2. *A link of the kind "restatement by the same author" where the author restates a teaching or fact in a distinctive stretch of the same wording; remove links resting only on a fixed formula and record the formula as an expression* (Romans; Philippians; 1 Corinthians, which removed the holy kiss, the conditional ἀνάθεμα and the autograph greeting and kept restatements of content). Support: the same fact or teaching in the same words; it is not a citation, and the later readers need not have read the earlier letter.
  3. *A distinct kind "the same author takes up and develops his earlier teaching", kept apart from "repetition"* (1 Thessalonians), for 1 Cor 15:51-52 (adding the change of the living to 1 Thess 4:15-17) and Rom 13:11-14 (developing the night and day of 1 Thess 5:4-8).
  4. *A declared practice and its later instance* (2 Thess 3:17 and 1 Cor 16:21): not a link (2 Thessalonians and 1 Corinthians agree); 1 Cor 5:9 refers to an earlier letter to Corinth. Colossians asks that the 2 Thess 3:17 / Col 4:18 relation be recorded from Col 4:18 and not typed "formula" (R03-A07).
  5. *Titus:* the links from 1 Tim 3:1, 4:9 and 2 Tim 2:11 to Titus 3:8 rest on the formula πιστὸς ὁ λόγος alone and should be occurrences of the expression (Titus.expr.14).
- **What would settle it.** A ruling of the link families or the standing council on the kind "restatement by the same author" (and on any distinct kind for development of one's own teaching), applied to the whole matrix so that the letters of Paul and of John are treated alike.
- **Related.** R03-A04; R03-A07; R03-A11.

### R03-A10. Relations that rest only on a shared personal name

- **Matter.** Whether a relation between two books that rests only on a shared personal name (Tychicus, Onesimus, Aristarchus, Mark, Epaphras, Luke, Demas, Archippus, Apollos) is a link or belongs only to the register of referents.
- **Handed on by.** Colossians Col.ho.8; Titus Titus.handon.6 (in part: Col.4.7a → Titus 3:12; Acts.18.24a → Titus 3:13); 2 Timothy 2Tim.P3.H08 (in part: inbound links that rest only on a shared person, recorded as referents instead).
- **Records concerned.** Colossians referents.jsonl and links r1-r8; the Philemon links retyped "names the same person(s)"; the Acts queue entries on Acts.20.4a and Acts.27.1a; Col.4.7a; Acts.18.24a.
- **Positions.**
  1. *Not a link; a name joins referents, and the register of referents holds every place each person is named* (Colossians, Titus, 2 Timothy). Support: the brief's statement that sharing a word does not by itself make a link; neither text takes up the other's words. The Acts analyst removed Acts.20.4a>L0 and Acts.27.1a>L0 as "a shared name only" (Acts running log item 23).
  2. *A link of the kind "names the same person(s)"* (the Philemon analyst's retyping, as Colossians reports it).
- **What would settle it.** A ruling of the council on the kind of record for name-only relations, applied to every book.

### R03-A11. Names of the kinds of link

- **Matter.** The instructions ask each link to name its kind in the plainest words and leave the reconciliation of names to the link families, with disputes to the standing council. Particular disputes of kind are handed on.
- **Handed on by (my books).** Mark Mark.P3.H-05 (Dan 7:13 at Mark 13:26 and 14:62: allusion or quotation); 1 Timothy 1Tim.ho.2 (in part, see R03-A06); Acts Acts.P3.H-16 (in part, see R03-A06).
- **Handed on by (other books, same matter).** Zechariah H-Zech-13 ("repetition" between books, "structural", "parallel account"); Malachi Mal.ho.11 (a fixed list of kinds); Ruth H-Ruth-08 (kinds for laws taken up); 1 Peter H-1Pet-12 (1 Pet 2:24 / Isa 53:5: quotation, against the Isaiah analyst's allusion).
- **Positions (Mark 13:26; 14:62).** The Mark analyst keeps "allusion": four words agree with Theodotion (μετὰ τῶν νεφελῶν τοῦ οὐρανοῦ), but they are woven into Jesus' own sentence with Ps 110:1 without a mark of citation. The Daniel analyst asked that "quotation" be considered (Pass 2 argument of Mark.14.55b>L1).
- **Positions (the general question).** Zechariah uses "repetition" only within one book, "unmarked quotation" for words taken word for word between books without a formula, "allusion" for a taken-up phrase or scene, and "back-reference" where a book names earlier prophets or a known event. Malachi wrote each kind as a short description and did not invent a fixed list; the matrix uses "callback", "allusion", "repetition", "quotation".
- **What would settle it.** The link families' single list of kinds, with a rule for an unmarked phrase of four or more words (Mark) and for adapted quotations (1 Peter), and the standing council where they disagree.
- **Related.** R03-A06; R03-A09; R03-081 (Isaiah 53).

### R03-A12. Relations shown in only one form of the Old Testament text, or on sense alone across languages

- **Matter.** How to record a relation whose wording agrees only with the Hebrew against the Greek, or only with a Greek text that differs from the edition's Hebrew or Aramaic, or only in sense across languages.
- **Handed on by.** 1 Corinthians 1Cor.P3.H20 (the rock that was Christ, 10:4, and the Rock of Deut 32); Mark Mark.P3.H-22 (Isa 63:19 Hebrew behind Mark 1:10); 1 Timothy 1Tim.ho.11 (Dan 4:37 Old Greek; Prov 30:8 Greek); Revelation Rev.P3.H19 (Rev 22:20 and Μαράνα θά in 1 Cor 16:22).
- **Records concerned.** 1Cor.10.1a>L2, L3; 1Cor.P3.WS23; Mark.P3.sense.22; 1Tim.rd.17; 1Tim.6.6b>N1; Rev.22.20a>L3 (removed); 1Cor.P3.E28; 1 Corinthians running log item 14.
- **Positions.**
  1. *1 Corinthians:* an observation, not a link. The Song names God הַצּוּר, but Rahlfs renders θεός, so Paul's wording does not show the Rock; 10:20 and 10:22 do take up Deut 32:17, 21.
  2. *Mark:* an observation, not a link. The Hebrew prays that God would tear the heavens and come down (לוּא־קָרַעְתָּ שָׁמַיִם יָרַדְתָּ); in Mark the heavens are torn and the Spirit comes down; the Greek has another verb (ἐὰν ἀνοίξῃς τὸν οὐρανόν), and Mark gives no other signal.
  3. *1 Timothy:* where the Greek renders the same verse (Prov 30:8 τὰ αὐτάρκη), a link, recording that it agrees with the Greek only; where the Greek is a text not found in the edition (the Old Greek of Dan 4), an observation only. Support: the specification requires a link to record which wording a quotation agrees with, and exact words of the edition at both ends.
  4. *Revelation and 1 Corinthians:* the Revelation analyst removed Rev.22.20a>L3: Paul writes an Aramaic phrase and Revelation a Greek imperative with a vocative, so no word is the same at both ends, and nothing in 22:20 points to the letter. The 1 Corinthians analyst holds that 22:20 is the same prayer in Greek. Both positions are on record.
- **What would settle it.** A rule of the standing council on links shown only in the Hebrew, on links resting on a Greek text other than the edition's, and on whether a cross-language link may be made on sense alone; for Μαράνα θά, also the 1 Corinthians analyst's decision on the division (μαράνα θά or μαρὰν ἀθά). For the division, Didache 10:6 is named by 1 Corinthians as a witness not in the library: **citation needed** (a Greek text of the Didache).

### R03-A13. Composite citations, and citations of Scripture that name no passage or whose wording no text has

- **Matter.** How a link records a citation that joins several texts under one heading or name; and how to record "it is written" or "the Scripture" where no passage is named, or where no extant text has the words cited.
- **Handed on by.** Mark Mark.P3.H-15 (Mark 1:2-3 under "Isaiah the prophet") and Mark.P3.H-10 (9:13 and 14:21 "as it is written of him"); John H-03 (7:38 "as the Scripture said"), H-09 (20:9) and H-15 (5:46 "Moses wrote of me"; 8:56 Abraham saw); Romans Rom.P3.handed.15 (ἐκ Σιών in 11:26); Ephesians Eph.P3.HO010 (the source of 5:14); 1 Corinthians 1Cor.P3.H14 (the source of the wording of 2:9).
- **Records concerned.** Mark.1.2b>L0, L1, L2; Mark.9.11a>P3-L1; John.7.37a>L0, L2, L3; John.P3.ws.08; John.20.8a; John.5.45a, John.8.56x and removed links John.5.45a>L1, John.8.56x>L0; removed link Rom.11.25a>L2 (kept as observation); Eph.5.11a; 1Cor.2.9a>L0, L1.
- **Positions.**
  1. *Mark 1:2-3:* the three sources and the heading are recorded as they stand: Exod 23:20 Greek word for word in the first clause, Mal 3:1 Hebrew in the second, Isa 40:3 Greek in the third. The analyst takes the name to point to the main text, Isaiah, whose "way of the Lord" governs the book, and records this as a judgement.
  2. *Mark 9:13 and 14:21:* 9:13 is linked to 1 Kgs 19:2, 10 as the Scripture of what men sought to do to Elijah (the analyst's own identification); 14:21 names no text (Ps 41:10 stands in the same scene, 14:18).
  3. *John 7:38:* the agent of "out of his belly" is undecided (the edition's punctuation favours the believer, the narrator's gloss in 7:39 suits Jesus as source); no single passage is quoted; Isa 44:3, Zech 14:8 and Ps 78:16, 20 hold as links by wording or sense.
  4. *John 20:9; 5:46; 8:56:* no passage is named; the single-passage links were removed; Deut 18:15-18, Gen 22 and Gen 18 are candidates not shown by the wording.
  5. *Romans 11:26:* undecided whether Paul's ἐκ Σιών reflects Ps 13:7 (ἐκ Σιων) or another text; Isa 59:20 reads ἕνεκεν Σιων (LXX) and לְצִיּוֹן (MT).
  6. *Ephesians 5:14:* no Greek Scripture has the words; the nearest are Isa 26:19, 60:1, 51:17 and 52:1; no link is held. διὸ λέγει introduces Scripture in 4:8, so the formula alone does not decide.
  7. *1 Corinthians 2:9:* an explicit citation, probably composite (Isa 64:3 with Isa 65:16-17); no extant text agrees exactly.
- **What would settle it.** The link families' reading of joined citations and of "it is written" without a named text across the New Testament (Mark, John, Romans), and a council decision on citations of unknown source (Ephesians). For Eph 5:14 and 1 Cor 2:9, a source of the period with the same words would settle the source: **citation needed** (none is in the library).
- **Related.** R03-107 (Matt 27:9-10, Jeremiah and Zechariah); R03-076 (Eph 4:8 and Ps 68:19); R03-029 (κατὰ τὰς γραφάς, 1 Cor 15:3-4).

### R03-A14. Writings outside the canon that share wording with the New Testament

- **Matter.** How the matrix records wording that a New Testament book shares with the Apocrypha or Pseudepigrapha, and a New Testament quotation of such a writing, given that these writings are never linked as Scripture.
- **Handed on by.** Ephesians Eph.P3.HO018 (Eph 6:11-17 and Wis 5:17-20); Matthew H-17 (Sir 51:23-27 at 11:28-30; Wis 2:13-18 at 27:43; 1 Enoch 62:5 and 69:29 at 19:28 and 25:31; 1 Macc 1:54 at 24:15). Outside my set, the same question: Jude H-Jude-11 (Jude 14-15 quotes words found in 1 Enoch 1:9; Michael and the body of Moses in Jude 9).
- **Records concerned.** Eph.6.10a, Eph.6.14a; Matt.P3.ws.25-ws.28; Jude.P3.link.c2.
- **Positions.**
  1. *Ephesians and Matthew:* recorded only as evidence of usage, as the brief directs; no link is made, and no claim is made that the New Testament text takes up the writing. Wisdom gives the Lord πανοπλία, the breastplate of righteousness and the helmet of judgement from Isa 59:17; Ephesians shares πανοπλία and the image. The date of the Parables of Enoch is not settled.
  2. *Jude:* the matrix has no field that says plainly that a New Testament text quotes a non-canonical writing; Jude's words were recorded in outside-reading fields and linked to Deut 33:2.
- **What would settle it.** A ruling of the council on how writings outside the canon are used in the concept studies (Matthew), the later study of the Apocrypha in their own right (Ephesians), and a decision on a matrix field for quotations of non-canonical writings kept apart from links (Jude). For the date of the Parables of Enoch: **citation needed** (a critical introduction to 1 Enoch).

### R03-A15. Textual variants that bear on meaning: how they are recorded

- **Matter.** The edition (SBLGNT) marks variants at places where a link, title or sense rests on one reading. How is such a record kept: kept, marked, or doubled?
- **Handed on by.** John H-02 (1:18 μονογενὴς θεός / ὁ μονογενὴς υἱός; 1:34 ὁ ἐκλεκτός / ὁ υἱός; 20:31 πιστεύητε / πιστεύσητε); Mark Mark.P3.H-14 (1:1 without υἱοῦ θεοῦ) and Mark.P3.H-21 (1:41 ὀργισθείς / σπλαγχνισθείς; 7:19 καθαρίζων / καθαρίζον); Acts Acts.P3.H-23 (11:20; 12:25; 13:18; 16:12; and the absent verses 8:37, 15:34, 24:7, 28:29, for which see also R03-A16); 1 Timothy 1Tim.ho.9 (3:16 Ὅς / θεός; 6:13 ζῳογονοῦντος); Revelation Rev.P3.H11 (15:3 αἰώνων / ἐθνῶν; 21:3 λαοί / λαός).
- **Records concerned.** John.1.18a, John.1.32a>L1, John.20.30a, John.P3.title.05, title.08; Mark.1.1a; Mark.P3.sense.04, sense.17; Acts.11.19a, 12.25a, 13.16b, 16.11a; 1Tim.3.16a, 1Tim.6.11b, 1Tim.exp.15, 1Tim.tit.11; Rev.P3.T06, Rev.21.3a>L5, Rev.P3.C01.
- **Positions.** Every record reads the edition's text and records the variant without building on the other reading. Particulars: the link John.1.32a>L1 to Isa 42:1 depends on ἐκλεκτός, and the title θεός at 1:18 on μονογενὴς θεός; the variant at 20:31 bears on whether the book is written to bring to faith or to keep in faith. Mark's design does not depend on υἱοῦ θεοῦ at 1:1 (God calls Jesus Son at 1:11 and 9:7; the centurion at 15:39). At 1 Tim 3:16 the six clauses can be said only of Christ, so the reading does not change the referent; the reading of the variant at 6:13 is not shown in the project's text. Revelation follows αἰώνων and λαοί; λαοί agrees with Zech 2:15.
- **What would settle it.** A project decision, for the project director, on how variants that the edition marks or does not print are recorded, and whether a link or title that rests on one reading is kept, marked or doubled. For each place, the apparatus of the edition: **citation needed** for those books whose apparatus is not in the library (the library holds the SBLGNT text and apparatus of Romans only, as listed in its index; 1 Timothy names the SBLGNT apparatus as needed).
- **Related.** R03-A16; R03-A17; R03-012 (2 Thess 2:13); R03-023 (2 Pet 3:10); R03-027 (1 Cor 14:34-35); R03-141 (Acts 20:28).

### R03-A16. Passages that the edition omits or prints in double brackets

- **Matter.** How the matrix treats passages that the fixed edition omits (John 7:53-8:11; Acts 8:37, 15:34, 24:7, 28:29) or prints within double brackets (Mark 16:9-20, the shorter ending; in Luke 22:43-44, 23:34a, 24:51b, 24:52a), and passages whose attestation is in question (Luke 22:19b-20, 24:12).
- **Handed on by.** Mark Mark.P3.H-08 (16:8 and 16:9-20); John H-14 (7:53-8:11); Acts Acts.P3.H-23 (in part: the absent verses) and Acts.P3.H-14 (in part: no link resting on Mark 16:18 alone). Outside my set, the same question: Luke Luke.P3.H-11.
- **Records concerned.** Mark.16.8b, Mark.16.9a, Mark.16.12a, Mark.16.14b, Mark.16.19a, Mark.P3.struct.29; John structure.jsonl (no passages between John.7.50a and John.8.12a); Acts.8.36a, Acts.15.30a, Acts.24.1b, Acts.28.25a; Luke.22.19a, 22.39b, 23.34a, 24.12a, 24.50a.
- **Positions.** *Mark:* the endings were read and recorded as the edition prints them, with their own synopses, and not drawn on for the design of the book, whose own design ends at 16:8 (16:9 begins with a new subject; Mary Magdalene is introduced again as if new). *John:* the edition omits 7:53-8:11 and the matrix gives it no records; none is made in Pass 3. *Acts:* the absent verses receive no records. *Luke:* the bracketed text is read and every finding that rests on it is marked.
- **What would settle it.** A decision of the project (for the project director) on how Scripture printed in double brackets, and passages that the edition omits, are treated in the matrix. For Luke, a textual analyst with the apparatus: **citation needed** (the SBLGNT apparatus for Luke, not in the library).

### R03-A17. Romans 16:25-27, absent from the project's text of Romans

- **Matter.** The doxology Rom 16:25-27 is not in the project's text of Romans, which ends at 16:24. Where does it stand, and can links be made to it?
- **Handed on by.** Romans Rom.P3.handed.01; 2 Timothy 2Tim.P3.H07 (2 Tim 1:9-10 and Rom 16:25-26); Titus Titus.handon.4 (Titus 1:2-3 and Rom 16:25-26).
- **Records concerned.** Rom.P3.corr.01, Rom.P3.struct.01, Rom.P3.struct.12; 2Tim.1.8b, 2Tim.P3.E07; Titus.obs.2; Romans pass3/prep/plain.md and text.md (ending at 16:24).
- **Positions.**
  1. *Romans:* the analyst reads the doxology as part of the book at 16:25-27, "as the assignment directs"; it closes the frame opened at 1:1-5. The SBLGNT apparatus gives it at 16:25-27 as the reading of WH, Tregelles and NA28, and at 14:24-26 as the reading of RP; the SBLGNT text omits it.
  2. *2 Timothy:* the relation of 2 Tim 1:9-10 (πρὸ χρόνων αἰωνίων ... φανερωθεῖσαν δὲ νῦν) to Rom 16:25-26 (χρόνοις αἰωνίοις σεσιγημένου, φανερωθέντος δὲ νῦν) cannot be linked because the matrix has no passage for Rom 16:25-27, "which the SBLGNT prints". Romans is earlier than 2 Timothy.
  3. *Titus:* the relation of Titus 1:2-3 to Rom 16:25-26 cannot be made a link until the far-end words stand in the fixed edition. In the library's macula-greek SBLGNT data the last verse of Romans is 16:24 and σεσιγημένου does not occur; whether the printed SBLGNT includes the doxology needs a citation from the edition itself.
- **What would settle it.** The project director's decision on how the fixed edition treats Rom 16:25-27, with the SBLGNT text and apparatus as source; then the Romans analyst or the council records the two links.
- **Note of the register.** The library holds the SBLGNT text and apparatus of Romans (index lines 127-128, downloaded by the Romans analyst on 2026-12-28). I read both. The text (`LogosBible/SBLGNT/master/data/sblgnt/text/Rom.txt`) ends at 16:24, with Ἡ χάρις ... ὑμῶν in variant marks and Ἀμήν, and has no 16:25-27. The apparatus (`.../sblgntapp/text/Rom.txt`, at Romans 16:24) gives the wording of 16:25-27 as the reading of WH, Treg and NA28. This bears out the Romans record's report and the Titus record's finding. It does not bear out the statement in 2Tim.P3.H07 that the SBLGNT prints 16:25-27 in its text. The citation that Titus asks for is therefore in the library.

### R03-A18. Passage boundaries and passage identifiers

- **Matter.** Whether Pass 3 changes passage boundaries and identifiers where an analyst finds that the text divides otherwise.
- **Handed on by.** 2 Peter H-2Pet-14 (2:10b as the start of a passage; 3:10 as part of 3:8-10); Matthew H-12 (19:1 to stand alone, as 11:1 and 13:53 do) and H-13 (whether the fifth discourse begins at 23:1 or 24:1). Outside my set, the same question: Zephaniah H-Zeph-10 (Zeph.3.5a now begins at 3:6).
- **Records concerned.** 2Pet.2.4b, 2Pet.2.11b, 2Pet.3.8a, 2Pet.3.10a, 2Pet.P3.struct.21, struct.22, 2Pet.P3.corr.4, corr.5; Matt.P3.struct.34, Matt.P3.corr.01, Matt.19.1a, Matt.S22, Matt.S23; Matt.P3.struct.02, Matt.S25, Matt.S26.
- **Positions.** *2 Peter:* both boundaries proposed (2:10a closes the conditional sentence begun in 2:4; 2:10b starts a new list with an asyndetic predicate; 3:10 ἥξει δέ answers 3:4 with 3:8-9); the existing ids were kept in every record and synopses written for the existing units. *Matthew:* split so that 19:1 stands alone. For 23:1 or 24:1, the closing formula (26:1) does not settle it; 23:1 is addressed to the crowds and disciples in the temple, 24:1-3 changes place and hearers; the matrix keeps chapter 23 as its own section, which the analyst leaves. *Zephaniah:* identifiers kept, so an identifier may no longer name its first verse.
- **What would settle it.** A decision of the council, or of the keepers of the matrix, on whether Pass 3 changes passage boundaries and identifiers; for Matthew's discourses, the structure study of Matthew or the council.

### R03-A19. The project's speaker-class labels

- **Matter.** Whether a speaker class (such as "apostle") is applied where the text does not give the title.
- **Handed on by.** Philippians Phil.P3.H.012 (Paul does not call himself an apostle in Philippians; 1:1 δοῦλοι Χριστοῦ Ἰησοῦ). Outside my set, the same question: Hebrews Heb.P3.H.001 (the class "apostle" for the unnamed author, who by 2:3 received the message from those who heard the Lord); Numbers Num.P3.H.015 (the class "prophet" for Balaam, whom Numbers never calls נָבִיא, while 2 Pet 2:16 calls him προφήτης).
- **Records concerned.** All passages of Philippians (speaker field); Phil.P3.CORR.001.
- **Positions.** *Philippians:* the speaker of 1:1-2 was corrected to name both senders; the type of the other passages was left unchanged, since it may be a label of the project's own. Contrast Rom 1:1; 1 Cor 1:1; 2 Cor 1:1; Gal 1:1. *Hebrews* and *Numbers* hold that the label should follow what the text calls the speaker, and ask the council to decide the label.
- **What would settle it.** A rule of the council for speaker types: whether a class names what the text calls the speaker or what the speaker does.

### R03-A20. Sources to be added to the library

- **Matter.** Places where an analyst made no claim because the source that would decide it is not in the library.
- **Handed on by.** 1 Corinthians 1Cor.P3.H17 (Pseudo-Philo, *Biblical Antiquities* 10.7, and Tosefta Sukkah 3.11-13 for the following rock, 10:4; Menander's *Thais* for 15:33; Didache 10.6 for Μαράνα θά, 16:22); Philemon H-12 (ἀπέχω as a receipt formula, Phlm.P3.ws.14; ἐλλογάω in documents, Phlm.P3.ws.17; the pronunciation of χρηστός / Χριστός, Phlm.P3.struct.11; Ignatius, *To the Ephesians* 1.3, Phlm.P3.ref.09).
- **Records concerned.** 1Cor.10.1a, 1Cor.15.33a, 1Cor.16.22a; Phlm.P3.ws.14, ws.17, struct.11, ref.09.
- **Positions.** No claim either way is made at any of these places (both records).
- **What would settle it.** **Citation needed**: Pseudo-Philo, *Liber Antiquitatum Biblicarum* 10.7; Tosefta Sukkah 3.11-13; Menander, *Thais* (fragment); the Didache in Greek; J. H. Moulton and G. Milligan, *The Vocabulary of the Greek Testament* (public domain, named by Philemon); a Greek text of Ignatius, *To the Ephesians*. Each is to be downloaded under the rule for web sources and read.
- **Related.** Many entries of Part B mark their own sources as citation needed.

### R03-A21. Queue files named by one analyst and not found by another

- **Matter.** Bookkeeping between books' queues.
- **Handed on by.** 1 Corinthians 1Cor.P3.H21 (the 2 Thessalonians analyst's running-log entries name queue entries in `1-corinthians/pass3/queue.jsonl`; no such file existed at step 4); 2 Corinthians 2Cor.HO16 (two queue entries placed on Ephesians already answered by the Ephesians analyst: Eph.1.3a>L0 removed, Eph.1.11a>L1 completed).
- **Positions.** *1 Corinthians:* the questions were answered from 2 Thessalonians' handed-on.jsonl (H-08; see 1Cor.P3.H04 in R03-A09). *2 Corinthians:* nothing more is needed unless the class question (R03-A09) changes the outcome.
- **What would settle it.** For 1 Corinthians, the 2 Thessalonians analyst pushes the queue file, or confirms that its handed-on.jsonl holds the same matters. For Ephesians, the recursive re-reading marks the entries as answered.
- **Note of the register.** On branch pass3 as I read it (2026-12-29), `1-corinthians/pass3/queue.jsonl` does not exist. The matters that the 2 Thessalonians analyst raised with 1 Corinthians are in 2 Thessalonians H-08, which this register gathers in R03-A09.

---

# Part B. Matters of reading

Ordered by the earliest book of my set that hands each matter on, in the order of writing. Each entry names every book that hands the matter on.

## 1 Thessalonians

### R03-001. θεοδίδακτοι (1 Thess 4:9) and Isa 54:13: link or observation

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.1; 1Thess.4.9b>P3.L1; Isa.54.11a; John.6.45 (later); the Pass 2 outbound note to Isa.54.11a (observation).
- **Positions.** 1. *Link (allusion), with its doubt stated* (the 1 Thessalonians analyst). Support: the compound is formed from the two words of Isa 54:13 in Rahlfs (διδακτοὺς θεοῦ) and is first attested here; the promise concerns all the children of restored Zion; John 6:45 shows the verse read as a promise of God's teaching in the new age. 2. *Observation*, as Pass 2 recorded it. Support stated against the link: one compound word only.
- **What would settle it.** A word study of θεοδίδακτος and διδακτὸς θεοῦ, and the concept study of God's teaching of his people (Isa 54:13; Jer 31:33-34; John 6:45; 1 John 2:27), judging whether Paul's other new compounds point to texts.

### R03-002. εἰς τέλος and the aorist ἔφθασεν (1 Thess 2:16)

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.2; 1Thess.2.13b; 1Thess.P3.expr.10; 1Thess.P3.sense.6; Matt 23:36 (later) and Luke 21:23 (overlapping).
- **Positions.** The sense of εἰς τέλος is undecided between "fully" and "at last"; "until the end" is the weakest. The aorist states the judgement as having come; whether it points to a past event or to the certainty of a judgement begun is not shown. Support: T. Levi 6:11 (Charles 1908) has the identical clause of a completed judgement on Shechem; Matt 23:36 ἥξει ταῦτα πάντα ἐπὶ τὴν γενεὰν ταύτην (later) places the judgement on that generation.
- **What would settle it.** The concept study of wrath, reading its timeline across Scripture (including Matt 23:36; 24; Luke 21:20-24), and the word study of εἰς τέλος.
- **Related.** R03-101 (the time sayings in Matthew, Mark and Luke).

### R03-003. "The Jews" of 1 Thess 2:14-16, and whether the passage is part of the letter

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.3; 1Thess.2.13b; 1Thess.P3.ref.11; `authorship/1Thess.json` (the interpolation hypothesis of critical scholarship).
- **Positions.** 1. *The analyst:* the participles of 2:15-16 restrict the referent to those who did the acts named, in the context of Judea; the passage is part of the text, since the edition prints it without a variant affecting its presence. Support: tier 1 (the text as established) outranks tier 6 (critical scholarship). 2. *The interpolation hypothesis* (critical scholarship, tier 6): recorded as a conflict, not harmonised.
- **What would settle it.** The council's ruling on how the referent of a group named with restrictive participles is recorded, and the concept study of the killing of the prophets.

### R03-004. "All his holy ones" at the coming of the Lord (1 Thess 3:13; 2 Thess 1:10)

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.4 (1Thess.3.11a>L0; Zech.14.1b; 1Thess.P3.title.18; 2Thess.1.5b; Deut 33:2-3; Jude 14); 2 Thessalonians H-11 (2Thess.1.5b; 2Thess.P3.title.15; 1 Thess 3:13; Zech 14:5; Ps 89:8; Ps 68:36). The two records cite each other.
- **Positions.** Both analysts hold the referent open between angels, believers, or both.
  1. *Heavenly holy ones:* Zech 14:5 (πάντες οἱ ἅγιοι μετ’ αὐτοῦ) and Deut 33:2-3 use "holy ones" of heavenly beings; the psalm sources of 2 Thess 1:10 (Ps 89:8; 68:36) allow it; 2 Thess 1:7 has angels.
  2. *Believers:* 1 Thess 4:14 says God will bring the dead "with him"; in 2 Thess 1:10 the parallel ἐν πᾶσιν τοῖς πιστεύσασιν favours the believers.
- **What would settle it.** The concept study of the coming of the Lord, the referent study of "holy ones" with the coming of the Lord across Scripture, and the word study of substantival ἅγιοι in the Septuagint and the New Testament.
- **Related.** R03-084 (Col 1:12, "the holy ones in the light"); outside my set, H-Dan-07 (the holy ones of the Most High) and Deut.ho.21 (Deut 33:2 מרבבת קדש) touch the same word but ask other questions.

### R03-005. τὸ ἑαυτοῦ σκεῦος κτᾶσθαι (1 Thess 4:4): body or wife

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.5; 1Thess.4.3b; 1Thess.P3.expr.18; 1Thess.P3.sense.11-12; 1 Pet 3:7.
- **Positions.** Undecided. 1. *Wife:* κτάομαι "acquire" (Sir 36:24 Rahlfs ὁ κτώμενος γυναῖκα); 1 Pet 3:7 uses σκεῦος of the wife. 2. *Body:* "each of you" without limit; 2 Cor 4:7.
- **What would settle it.** The word studies of σκεῦος and κτάομαι, reading every occurrence.
- **Related.** Outside my set, 1 Peter H-1Pet-07 asks in what respect the wife is the "weaker vessel" (1 Pet 3:7), a different question on the same passage.

### R03-006. κύριος where the text does not say whether God or the Lord Jesus is meant

- **Matter.** At several places the referent of κύριος (God, or the Lord Jesus) is not stated by the text.
- **Handed on by (my books).** 1 Thessalonians 1Thess.P3.handed.7 (4:6 ἔκδικος κύριος; 1Thess.4.3b; 1Thess.P3.title.3, title.10); 2 Timothy 2Tim.P3.H12 (1:18 and 2:19; 2Tim.1.15a, 2Tim.2.19a, 2Tim.P3.WS09, 2Tim.P3.T12); Acts Acts.P3.H-07 (1:24 Σὺ κύριε καρδιογνῶστα πάντων; Acts.1.23a; titles κύριος, καρδιογνώστης).
- **Handed on by (other books, same question at their own places).** James H-Jas-17; 1 Peter H-1Pet-10 (2:13); Jude H-Jude-03 (Jude 9, 14); Hebrews Heb.P3.H.020 (12:14).
- **Positions.**
  1. *1 Thess 4:6:* undecided. For Jesus: κύριος alone in this letter otherwise designates Jesus; 2 Thess 1:8 gives the vengeance to the Lord Jesus. For God: 4:7-8 speak of God; Ps 93:1 Rahlfs ὁ θεὸς ἐκδικήσεων κύριος.
  2. *2 Tim 1:18 and 2:19:* open. At 2:19 the Hebrew of Num 16:5 has יְהוָה and the LXX ὁ θεός; Paul writes κύριος, and 2:22 "those who call on the Lord" is used of Christ in Rom 10:9-13. At 1:18 δῴη αὐτῷ ὁ κύριος εὑρεῖν ἔλεος παρὰ κυρίου may name two persons or repeat one. At 4:8 and 4:14 the Lord is Christ the judge (4:1).
  3. *Acts 1:24:* open. Jesus chose the apostles (1:2 οὓς ἐξελέξατο), which favours Jesus; καρδιογνώστης is said of God in 15:8.
- **What would settle it.** The study of the title κύριος in the New Testament (Paul's letters; prayer in Acts), the concept study of the Lord as avenger and judge, and the council's handling of Old Testament texts with יהוה that the New Testament applies to Christ (2 Timothy).
- **Related.** R03-043 (the Lord and the Spirit, 2 Cor 3:16-18).

### R03-007. "Our letter" (2 Thess 2:15): is it 1 Thessalonians?

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.8; 1Thess.5.25a; 2Thess.2.15a; 1Thess.P3.reading.15.
- **Positions.** Not shown (the 1 Thessalonians analyst). Support: 2 Thess 2:15 δι’ ἐπιστολῆς ἡμῶν; 1 Thess 5:27 commands its own reading; 2 Thess 2:2 warns of a letter "as from us". The 2 Thessalonians analyst, in verifying the order (2 Thessalonians H-02, R03-A01), reads 2:15 as a letter by which they were taught and 1 Thessalonians as naming no earlier letter, but does not hand on an identification.
- **What would settle it.** The 2 Thessalonians analyst's reading of 2:2, 2:15 and 3:17.

### R03-008. Εἰρήνη καὶ ἀσφάλεια (1 Thess 5:3) as a Roman political slogan

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.12; 1Thess.P3.expr.29.
- **Positions.** No claim either way. The text gives only an unnamed "they". An outside reading identifies the phrase with Roman imperial propaganda (pax et securitas).
- **What would settle it.** **Citation needed**: a first-century source (inscription, coin or writer) using the phrase, under tier 2 or 3 of the source hierarchy.

### R03-009. The sense of σαίνεσθαι (1 Thess 3:3)

- **Books and records.** 1 Thessalonians 1Thess.P3.handed.13; 1Thess.P3.sense.9.
- **Positions.** Undecided between "be shaken" and "be beguiled". For "shaken": the context (στηρίξαι 3:2; στήκετε 3:8). For "beguiled": the literal "fawn". The word is not in the Septuagint.
- **What would settle it.** **Citation needed**: lexical evidence for the passive of σαίνω in Hellenistic Greek (for example LSJ, the papyri).

## 2 Thessalonians

### R03-010. The restrainer, the man of lawlessness, the apostasy and the temple of God (2 Thess 2:3-7)

- **Books and records.** 2 Thessalonians H-04; 2Thess.2.1b, 2Thess.2.5b; 2Thess.P3.ref.12-15; the books named: Daniel, Ezekiel, 1 John, Revelation.
- **Positions.** The text does not establish the identities; the readers knew them from Paul's oral teaching (2:5-6 ἔτι ὢν πρὸς ὑμᾶς ταῦτα ἔλεγον ὑμῖν ... τὸ κατέχον οἴδατε), which Scripture does not record. No identification is recorded. The descriptions are taken from Dan 11:36 and Ezek 28:2, and the destruction from Isa 11:4. Outside readings that identify them are to be recorded as such, not as settlement.
- **What would settle it.** Nothing within Scripture, unless the concept study of the opponent before the end finds later Scripture that names them.
- **Related.** R03-013.

### R03-011. "Our God and Saviour / Lord Jesus Christ": one person or two (2 Thess 1:12; 2 Pet 1:1; Titus 2:13)

- **Books and records.** 2 Thessalonians H-05 (2Thess.1.11a; 2Thess.P3.title.5); 2 Peter H-2Pet-08 (2Pet.1.1a; 2Pet.P3.title.2; it names Titus.handon.2); Titus Titus.handon.2 (Titus.2.11a; Titus.title.6; Titus.ref.God, Titus.ref.JesusChrist; it names 2 Pet 1:1, 1:11). The records cite one another and ask for one rule on the construction (article, noun, καί, noun, name).
- **Positions.**
  1. *2 Thess 1:12 (κατὰ τὴν χάριν τοῦ θεοῦ ἡμῶν καὶ κυρίου Ἰησοῦ Χριστοῦ):* two persons, by the book's own usage (1:1, 1:2 and 2:16 name God the Father and the Lord Jesus Christ side by side); κύριος Ἰησοῦς Χριστός functions as a fixed title that may stand without its own article. The analyst holds the question open.
  2. *2 Pet 1:1 (τοῦ θεοῦ ἡμῶν καὶ σωτῆρος Ἰησοῦ Χριστοῦ):* one person, Jesus Christ called our God and Saviour. Support: one article governs both nouns; the same construction in 1:11, 2:20, 3:2 and 3:18 (τοῦ κυρίου ἡμῶν καὶ σωτῆρος Ἰησοῦ Χριστοῦ) names one person by common consent; the doxology of 3:18 gives glory to Jesus Christ. Against: 1:2 distinguishes "God and Jesus our Lord".
  3. *Titus 2:13:* undecided; the evidence within Scripture weighs toward one person, but it is not resolved by preference. Support: one article governs θεοῦ καὶ σωτῆρος, and ἡμῶν follows the second noun; 2 Pet 1:1 and 1:11; Titus gives σωτήρ to Christ (1:4; 3:6); the ἐπιφάνεια is Christ's elsewhere (1 Tim 6:14; 2 Tim 1:10; 4:1, 8). Against: Titus elsewhere distinguishes θεός from Christ (1:1, 4; 3:4-6); a reading with Christ in apposition to τῆς δόξης is possible.
- **What would settle it.** A word study of the construction across the Pauline letters, 2 Peter and Koine, and the concept council's decision, with agreement between the 2 Peter and Titus analysts. **Citation needed** (Titus): Hellenistic inscriptions using "great god and saviour" of rulers (a corpus of Ptolemaic and Roman-era inscriptions; none is in the library).
- **Related.** R03-051 (θεός in Rom 9:5); outside my set, Heb.P3.H.003 (Heb 1:8) and H-1Jn-11 (1 John 5:20) ask about other passages.

### R03-012. ἀπαρχήν or ἀπ’ ἀρχῆς (2 Thess 2:13)

- **Books and records.** 2 Thessalonians H-06; 2Thess.2.13a; 2Thess.P3.image.6; 2Thess.P3.ws.29.
- **Positions.** The records follow the edition (ἀπαρχήν, marked ⸀) and mark the image of firstfruits as dependent on the reading. Abbott-Smith s.v. ἀπαρχή notes the alternative.
- **What would settle it.** **Citation needed**: textual evidence from the SBLGNT apparatus and the manuscripts (a textual commentary or apparatus, not in the library for 2 Thessalonians). See R03-A15 for the rule.

### R03-013. Whether later Scripture takes up 2 Thess 2:1-12 (1 John 2:18; 4:3; Rev 13:13-14; 19:20; 2 Pet 3:15-17)

- **Books and records.** 2 Thessalonians H-07 (2Thess.2.1b, 2Thess.2.9b; Rev.13.13a, inbound link; 2Pet.3.14a; 1 John 2:18). Outside my set, the same question from the later end: 1 John H-1Jn-12 (the relation of "antichrist is coming" and "many antichrists" to 2 Thess 2:3-12 and Revelation 13).
- **Positions.**
  1. *2 Thessalonians:* none of these takes up the wording of 2 Thessalonians in a way the text demonstrates, so no later disclosure is recorded. The ideas coincide (an opponent of God coming before the end and already at work; deceiving signs; Paul's letters on the day misused); these are concepts for the council. The inbound link from Revelation is queued for review.
  2. *1 John:* the text holds the singular foretold figure and the many present ones together without explaining their relation (2:18, 22; 4:3). Whether 2 Thessalonians is earlier depends on the date of 1 John, which the reference does not settle; Revelation overlaps 1 John.
  3. *2 Peter* (H-2Pet-07, R03-021) agrees that no link from 2 Pet 3:15-16 to 2 Thessalonians is shown.
- **What would settle it.** The concept study of the opponent before the end, reading these passages in the order of writing.
- **Related.** R03-010; R03-021.

### R03-014. ἀπὸ τοῦ πονηροῦ: the evil one or evil (2 Thess 3:3; Matt 6:13; 5:37)

- **Books and records.** 2 Thessalonians H-09 (2Thess.3.3a; 2Thess.P3.ws.37); Matthew H-15 (in part: the gender of τοῦ πονηροῦ in 6:13 and 5:37; Matt.P3.ws.14).
- **Positions.**
  1. *2 Thess 3:3:* undecided. The masculine is favoured by 2:9 (Satan) and by the personal πονηρῶν ἀνθρώπων of 3:2; the neuter is possible by Ps 121:7 φυλάξει σε ἀπὸ παντὸς κακοῦ.
  2. *Matt 6:13:* most probably masculine, "the evil one" (Matt 13:19, 38).
- **What would settle it.** The word study of ὁ πονηρός / τὸ πονηρόν with ἀπό across Scripture.

### R03-015. ἀπὸ προσώπου τοῦ κυρίου (2 Thess 1:9): separation or source

- **Books and records.** 2 Thessalonians H-10; 2Thess.1.5b; 2Thess.P3.expr.3; 2Thess.P3.ws.38; Isaiah.
- **Positions.** Separation is the plainer sense; source is possible. Isa 2:10-21, the source of the phrase, has flight from the presence (Isa 2:10, 19, 21 Rahlfs).
- **What would settle it.** The concept study of the judgement (what eternal ruin consists in), and the word study of ἀπὸ προσώπου.

## 2 Peter

### R03-016. The order of 2 Peter and Jude, and the direction of their shared wording

- **Books and records.** 2 Peter H-2Pet-01 (2Pet.1.12a>L0, 2Pet.2.1a>L0, 2Pet.2.4b>L4, L5, 2Pet.2.11b>L1, L2, L3, 2Pet.2.17a>L0, L1, 2Pet.3.1a>L0; the inbound links from Jude; Jude queue.jsonl; it names 2Cor.HO1). Outside my set, the same matter: Jude H-Jude-02 (Jude.P3.links.parallels: Jude.1.3b>L0, 5a>L4, 5a>L5, 8b>L0, 8b>L1, 11a>L5, 12a>L1, 12a>L2, 14b>L1, 17a>L0, 17a>L1) and Jude H-Jude-09 (the record 2Pet.3.17a → Jude.1.24a).
- **Positions.**
  1. *2 Peter:* the relation is real and the wording at both ends exact. The analyst leans to Jude as the later text but does not hold the direction demonstrated and lists none of these links as holding. For Jude later: Jude 17-18 asks the hearers to remember words "spoken beforehand by the apostles of our Lord Jesus Christ" and gives them as Ἐπ’ ἐσχάτου χρόνου ἔσονται ἐμπαῖκται κατὰ τὰς ἑαυτῶν ἐπιθυμίας πορευόμενοι, which is 2 Pet 3:3 in substance and in much of its wording; 2 Pet 3:2 speaks of "the commandment ... through your apostles"; 2 Peter foretells (2:1 ἔσονται; 2:3 ἐμπορεύσονται; 3:3 ἐλεύσονται) what Jude reports as come (Jude 4 παρεισέδυσαν). Against: Jude's "apostles" are plural and may refer to spoken teaching; 2 Peter mixes present tenses with the future (2:10-22); each has examples the other lacks (Jude: Enoch, Michael, the wilderness, Cain, Korah; 2 Peter: the flood, Lot); which shortened or widened the other cannot be shown from the wording.
  2. *Jude:* neither text names or quotes the other; the ranges overlap (Jude AD 30 to open; 2 Peter AD 50-68); the parallels are kept without direction and not counted among the links that hold. Jude 17-18 "were saying" and 2 Pet 3:3 "will come" can each be read as earlier or later.
  3. *Jude H-Jude-09:* the record 2Pet.3.17a → Jude.1.24a ("repetition") shares only καὶ νῦν καὶ εἰς in a doxological formula, too little to show that one text uses the other; a common doxological form (Rom 16:27; Gal 1:5; 1 Pet 4:11), not a link. The record belongs to 2 Peter and was not changed.
- **What would settle it.** A reasoned order of writing for Jude and 2 Peter set in the reference of facts by the council, or an agreed reading of Jude 17-18 as citing 2 Pet 3:3, or a joint judgement of the two analysts. For H-Jude-09, the 2 Peter analyst's judgement on the record.
- **Related.** R03-A02; R03-A09.

### R03-017. ἰδίας ἐπιλύσεως (2 Pet 1:20): the prophet's own interpretation or the reader's

- **Books and records.** 2 Peter H-2Pet-03; 2Pet.1.19a; 2Pet.P3.sense.11; 2Pet.P3.corr.1.
- **Positions.** 1. *The prophet's own* (the analyst's lean): 1:21 gives as ground that prophecy was not brought by the will of man, which speaks of origin; γίνεται (1:20) and ἠνέχθη (1:21) speak of how prophecy came about. 2. *The reader's own:* 3:16 condemns the twisting of Scripture by readers, which gives this reading a place in the letter. The claim and synopsis keep the text's words.
- **What would settle it.** A study of ἐπίλυσις and ἐπιλύω in Greek of the period (Mark 4:34 "he explained"), and of the logical relation of 1:20 to 1:21.

### R03-018. τὰ στοιχεῖα (Gal 4:3, 9; Col 2:8, 20; 2 Pet 3:10, 12)

- **Books and records.** 2 Peter H-2Pet-04 (2Pet.3.10a, 2Pet.3.11a, 2Pet.P3.sense.21, 2Pet.3.11a>L2; it names Gal.P3.H004); Colossians Col.ho.3 (Col.ws.13; links Col.L.d2, Col.L.d3; the Galatians word-senses). Outside my set, the same word and question: Galatians Gal.P3.H004 (Gal.P3.W026; Gal.P3.S010), which names the Colossians and 2 Peter places.
- **Positions.**
  1. *Galatians:* undecided between elementary principles, physical elements, and the heavenly bodies or powers associated with them. Galatians joins them to the service of "beings that by nature are not gods" and to the calendar (4:8-10), which favours the third or a form of the first joined to the calendar. LSJ s.v. στοιχεῖον lists Gal 4:3 "so perh." under the heavenly bodies.
  2. *Colossians:* undecided between elementary principles, physical elements and spiritual powers. Within Colossians the phrase stands with human tradition (2:8) and decrees (2:20-22), which favours principles of the world order; the powers of 2:10, 15 keep the third sense open. Wis 7:17; 19:18; 4 Macc 12:13 have physical elements (read in the library's Septuagint).
  3. *2 Peter:* open between physical elements and heavenly bodies. The heavenly bodies agree with the link to Isa 34:4 (the host of heaven dissolving) and with the place of the word between the heavens and the earth (3:10 heavens, elements, earth; 3:12 heavens, elements). The sense "elementary principles" has no support in this context.
- **What would settle it.** The word study of στοιχεῖον across the three books, and the concept study of the powers. **Citation needed:** for spiritual powers, Testament of Solomon 8:2; 18:1 (named by Colossians) and the tier-6 reading of Heiser and others (named by Galatians), not in the library; for heavenly bodies, usage in Greek writings of the period (named by 2 Peter).

### R03-019. "The second letter" (2 Pet 3:1) and 1 Peter

- **Books and records.** 2 Peter H-2Pet-05 (2Pet.3.1a>L2, 2Pet.1.1a>L0, 1Pet.1.1a>L0, 1-peter queue.jsonl). Outside my set, the same matter: 1 Peter H-1Pet-01 (the order of 1 Peter and 2 Peter) and H-1Pet-13 (whether 2 Pet 3:2 refers back to 1 Pet 1:10-12).
- **Positions.**
  1. *2 Peter and 1 Peter agree:* 2 Peter is later than 1 Peter, and the "first" letter is 1 Peter, by the testimony of Scripture: 2 Pet 3:1 names itself the second letter to the same hearers, and the only other letter under the name "Peter, apostle of Jesus Christ" is 1 Peter (1 Pet 1:1 / 2 Pet 1:1; the shared greeting 1 Pet 1:2 / 2 Pet 1:2; Noah's eight, 1 Pet 3:20 / 2 Pet 2:5). The greeting link is completed at 2Pet.1.1a>L0, and 1Pet.1.1a>L0 is removed. Against (stated by 2 Peter): 3:1 says both letters "remind" them of the prophets and apostles, which some find a poor description of 1 Peter; 1 Peter does remind them of the prophets (1:10-12) and of the Lord's word (1:25).
  2. *1 Peter H-1Pet-13:* that 2 Pet 3:2 refers back to 1 Pet 1:10-12 is possible, not demonstrated; both join the prophets and those who preached to "you"; proposed to the 2 Peter analyst.
- **What would settle it.** The council's confirmation that the text's own statement of sequence fixes the direction, and a matching entry in the reference of facts; the 2 Peter analyst's judgement on 3:2.

### R03-020. "The fathers" (2 Pet 3:4)

- **Books and records.** 2 Peter H-2Pet-06; 2Pet.3.3a.
- **Positions.** Open between the patriarchs of Israel and the first generation of believers. The analyst leans to the patriarchs: "since the beginning of creation" and the following appeal to creation and flood set the scoffers' claim in the whole of history; in the New Testament οἱ πατέρες without qualifier is used of Israel's fathers (Rom 9:5; Heb 1:1; John 6:58). The other reading would make the complaint one about the death of the first believers before the coming.
- **What would settle it.** Further study of the usage in the New Testament and the apostolic fathers. **Citation needed:** 1 Clement 23 (a similar scoffing), not read from the library.

### R03-021. Paul's letters in 2 Pet 3:15-16, "the other Scriptures", and the scope of πᾶσα γραφή (2 Tim 3:16)

- **Books and records.** 2 Peter H-2Pet-07 (2Pet.3.14a; 2Pet.3.14a>L2, removed; 2Pet.P3.sense.31; it names 2Tim.P3.H04, 2 Thessalonians H-07, 1Tim.ho.3); 2 Timothy 2Tim.P3.H04 (2Tim.3.16a, 2Tim.3.14a, 2Tim.P3.WS25, WS26; it names 1Tim.5.17a and 2Pet.3.14a). The two records cite each other on what "Scripture" covers.
- **Positions.**
  1. *2 Peter:* no single letter is shown by "wrote to you". The hearers are in Asia Minor (1 Pet 1:1, by R03-019); letters of Paul to that region (Galatians, Ephesians, Colossians) or to all the churches are possible. ἐν πάσαις ταῖς ἐπιστολαῖς says Paul wrote of these things (the day, patience, holy living) in all his letters. Romans has μακροθυμία with μετάνοια (Rom 2:4) but was written to Rome. "The other Scriptures" at least include the prophets of 1:19-21 and 3:2. No link to 2 Thessalonians is shown (agreeing with 2 Thessalonians H-07).
  2. *2 Timothy:* θεόπνευστος is more naturally predicate (two adjectives joined by καί in a verbless clause are predicates elsewhere in these letters: 1 Tim 1:15; 4:4). "Every Scripture" includes at least the ἱερὰ γράμματα of 3:15; whether it includes apostolic writing is not shown in 2 Timothy itself. 1 Tim 5:18 places a saying in the wording of Luke 10:7 beside Deut 25:4 under λέγει γὰρ ἡ γραφή (R03-159); 2 Pet 3:16 places Paul's letters with "the other Scriptures".
- **What would settle it.** For 2 Peter, the council's decision on how to link a reference to a body of writings that names none. For both, the concept study of Scripture, reading every use of γραφή and γραφαί in the order of writing, with the word study of θεόπνευστος.
- **Related.** R03-013; R03-159.

### R03-022. The angels who sinned (2 Pet 2:4), the δόξαι (2:10-11), Jude 6, the spirits in prison (1 Pet 3:19-20) and Gen 6:1-4

- **Books and records.** 2 Peter H-2Pet-09 (2Pet.2.4b, 2Pet.2.11b, 2Pet.P3.sense.16, sense.17, 2Pet.2.4b>L6, 2Pet.2.4b>L4 to Jude 6). Outside my set, the same matter: Jude H-Jude-05 (Jude 6-7; Jude.P3.ref.11, sense.4, sense.5, obs.10, reading.3); 1 Peter H-1Pet-05 (1 Pet 3:19; 4:6); Genesis Gen.P3.H.004 (the sons of God and the Nephilim, Gen 6:1-4). Related: Numbers Num.P3.H.008 (the Nephilim of Num 13:33).
- **Positions.**
  1. *2 Peter:* not decided. 2 Peter names no time or sin of the angels. The order angels, flood, Sodom is chronological in the other two members, which places the angels' sin before the flood and agrees with Gen 6:1-4, but the text does not say so; no link to Gen 6:1-4 is made. 1 Enoch 10:4-6, 12 (read only in English) has angels bound in darkness until judgement. Heiser's work on Gen 6 (tier 6) was not consulted.
  2. *Jude:* the angels did not keep their position and left their dwelling, and the cities sinned "in the same way as these" by going after other flesh. The identification with the sons of God of Gen 6:2 is the reading of 1 Enoch 6-16 and T. Naphtali 3:5; it is consistent with Jude's wording but not established by it. No link to Gen 6 was made.
  3. *1 Peter:* at 3:19, spirit-beings who disobeyed in Noah's days are favoured over human dead (the plural πνεύματα used absolutely; ψυχαί for humans at 3:20; πορευθείς at 3:19 and 3:22 framing the unit with the subjected powers; the parallels in 2 Pet 2:4-5 and Jude 6). What was proclaimed is unstated; Christ's victory (3:22) fits it best. At 4:6, those who heard the gospel while alive and have since died are favoured. The two places are kept apart.
  4. *Genesis:* three readings of בְּנֵי הָאֱלֹהִים are proposed: heavenly beings, the line of Seth, and rulers. In Job 1:6; 2:1; 38:7 the phrase denotes heavenly beings. Whether the Nephilim are their offspring is not stated plainly (וְגַם אַחֲרֵי־כֵן).
- **What would settle it.** A reading of Gen 6:1-4, 1 Pet 3:19-20, Jude 6 and 2 Pet 2:4 together by the council, with the Second Temple reception recorded as usage; the concept study of the spirit-powers and their judgement across Scripture (Gen 6; Ps 82; Isa 24:21-22; 2 Pet 2; Jude; Rev 20), as 1 Peter proposes. **Citation needed:** Heiser, *The Unseen Realm*; Augustine, Letter 164; Selwyn; Dalton (named by 1 Peter; not in the library); the Greek of 1 Enoch where it is read only in English.

### R03-023. The reading and sense of εὑρεθήσεται (2 Pet 3:10)

- **Books and records.** 2 Peter H-2Pet-12; 2Pet.3.10a; 2Pet.P3.sense.22.
- **Positions.** The edition's εὑρεθήσεται, read as "will be found out (before God's judgement)", with 3:14 αὐτῷ εὑρεθῆναι, whose verb is judicial. The variants (κατακαήσεται and others) were not examined in a critical apparatus in the library.
- **What would settle it.** **Citation needed:** the apparatus of NA28 or the Editio Critica Maior of the Catholic Letters; then the council's decision on the text (see R03-A15).

### R03-024. σπεύδοντας (2 Pet 3:12): "hastening" the day or "eagerly desiring" it

- **Books and records.** 2 Peter H-2Pet-13; 2Pet.3.11a; 2Pet.P3.sense.23.
- **Positions.** Open. *Hastening* (the analyst's lean): 3:9 (the delay waits for repentance) and the transitive construction. *Eagerly desiring:* the pairing with προσδοκῶντας supports an attitude.
- **What would settle it.** **Citation needed:** Greek usage of σπεύδω with an accusative of a thing awaited.

### R03-025. The punctuation and sense of 2 Pet 1:19

- **Books and records.** 2 Peter H-2Pet-15; 2Pet.1.19a; 2Pet.P3.sense.10; 2Pet.P3.reading.2.
- **Positions.** Both senses of βεβαιότερον ("made firmer" or "firmer") are kept. The analyst reads ἐν ταῖς καρδίαις ὑμῶν with the rising of the morning star, as the edition punctuates, and φωσφόρος as Christ at his coming, the day in which the morning star rises (the day of the Lord, 3:10, 12; 3:18 "the day of eternity"). The other construal joins "in your hearts" with "you do well to attend". Num 24:17 and Mal 3:20 share only the common verb of rising (observation).
- **What would settle it.** The council's reading of 1:19 with 3:10-18.

### R03-026. The subject of 2 Pet 2:20-22: the false teachers or those they bait

- **Books and records.** 2 Peter H-2Pet-16; 2Pet.2.20a; 2Pet.2.17a.
- **Positions.** Open. *Those who are baited:* the γάρ of 2:20 joins it to 2:18-19, and ἀποφυγόντες (2:20) takes up ἀποφεύγοντας (2:18). *The teachers:* ἡττῶνται (2:20) takes up 2:19 "by what one is overcome", said of the teachers. The synopsis is written so as not to decide it.
- **What would settle it.** A grammatical reading of 2:18-22 by the council.

## 1 Corinthians

### R03-027. The command of silence (1 Cor 14:34-35) against women praying and prophesying (11:5), and the unnamed law of 14:34

- **Books and records.** 1 Corinthians 1Cor.P3.H05; 1Cor.14.34a; 1Cor.11.4a.
- **Positions.** Left as a tension that the letter does not resolve. 11:5 assumes that a woman prays and prophesies in the gathering; 14:34 says she is not permitted to speak. The text names no passage for ὁ νόμος (καθὼς καὶ ὁ νόμος λέγει); Gen 3:16 is often proposed but is not cited. The placement of 14:34-35 varies in some witnesses.
- **What would settle it.** A study of λαλεῖν in chapter 14, and of the textual witnesses for 14:34-35. **Citation needed:** the critical apparatus (NA28 or the SBLGNT apparatus for 1 Corinthians, not in the library).

### R03-028. Μὴ ὑπὲρ ἃ γέγραπται (1 Cor 4:6)

- **Books and records.** 1 Corinthians 1Cor.P3.H06; 1Cor.4.6a; 1Cor.P3.E37; 1Cor.P3.WS19.
- **Positions.** Scripture, most likely the citations of 1:19-3:20 against human wisdom and boasting. Support: γέγραπται always introduces Scripture in the letter.
- **What would settle it.** A study of the phrase in the concept study of Scripture as the measure.

### R03-029. κατὰ τὰς γραφάς (1 Cor 15:3-4): which Scriptures

- **Books and records.** 1 Corinthians 1Cor.P3.H07 (1Cor.15.3b>L3 to Isa 53; 1Cor.15.3b>L4 to Hos 6:2; 1Cor.P3.WS20). Outside my set, the same matter from the earlier end: Hosea H-Hos-11 (Hos.6.1a; Hos.P3.reading.7; 1Cor.15.3b>L4).
- **Positions.**
  1. *1 Corinthians:* the Scriptures as a whole; Isa 53 and Hos 6:2 held as allusions of low certainty. No text is cited; the wording shared with Isa 53:5 LXX is διὰ τὰς ἁμαρτίας ἡμῶν, and with Hos 6:2 τῇ ἡμέρᾳ τῇ τρίτῃ.
  2. *Hosea:* an observation at the Hosea end. The people's words speak of revival after two days and raising on the third (בַּיּוֹם הַשְּׁלִישִׁי יְקִמֵנוּ; Rahlfs ἐν τῇ ἡμέρᾳ τῇ τρίτῃ ἀναστησόμεθα); Paul does not quote it, and the wording beyond the day does not show that "according to the Scriptures" points here.
- **What would settle it.** The concept study of Christ's death and resurrection according to the Scriptures, and of the resurrection on the third day.
- **Related.** R03-A13; R03-081 (Isaiah 53).

### R03-030. The rulers of this age (1 Cor 2:6, 8), the ruler of the authority of the air (Eph 2:2), and the ruler of this world (John 12:31; 14:30; 16:11)

- **Books and records.** 1 Corinthians 1Cor.P3.H08 (1Cor.2.6a; 1Cor.P3.R16; 1Cor.P3.WS13); Ephesians Eph.P3.HO006 (Eph.2.1a; Eph.P3.WS015); John H-05 (John.12.31a, John.14.30a, John.16.8a; referents). Each asks for the concept study of the powers.
- **Positions.**
  1. *1 Cor 2:6, 8:* at least the human rulers who crucified Jesus (2:8); whether also spiritual powers the text does not say (15:24, every ἀρχή abolished).
  2. *Eph 2:2:* αἰών is temporal ("the course of this world"), as everywhere else in the letter (1:21; 2:7). τοῦ πνεύματος is genitive, not accusative like τὸν ἄρχοντα; it stands in apposition to τῆς ἐξουσίας or names the spirit over which the ruler rules; the text does not settle which (6:12).
  3. *John:* within the book the ruler of this world is the devil or Satan of 8:44 and 13:2, 27 by function; the text does not name him so in these verses. The casting out is tied to the hour of the lifting up (νῦν, 12:31).
- **What would settle it.** The concept study of the powers (read with 1 John 5:19 and Rev 12:9-10 for John), and the word study of αἰών.

### R03-031. The "so-called gods" (1 Cor 8:5; 10:20) and the gods of the nations

- **Books and records.** 1 Corinthians 1Cor.P3.H09 (1Cor.8.4a, 1Cor.10.14b; 1Cor.P3.R19; 1Cor.P3.WS22). Outside my set, the same question at other places: Exodus Exod.P3.H13 (the gods of Egypt); Deuteronomy Deut.ho.2 (the text of 32:8) and Deut.ho.3 (God of gods beside "there is none besides him"); Zephaniah H-Zeph-08 (the gods of the earth, 2:11). Related: R03-114 (the "gods" of Ps 82:6 at John 10:34).
- **Positions.**
  1. *1 Corinthians:* 8:5 concedes that men have many gods and lords; 10:20 says the sacrifices go to demons (Deut 32:17 LXX taken up). The text does not say the gods are nothing in every sense. Heiser's reading (the gods as real lesser beings) is a tier-6 reading not read.
  2. *Exodus:* the book speaks of the gods as judged and powerless before YHWH and does not say what they are.
  3. *Deuteronomy:* the text of 32:8 is undecided (WLC בני ישראל; Rahlfs ἀγγέλων θεοῦ; 4QDeutj בני אלהים); "God of gods" (10:17) is taken as a superlative of supremacy that does not grant the other gods the nature of God (32:17 לא אלה; 32:21 בלא אל).
  4. *Zephaniah:* the text names כָּל־אֱלֹהֵי הָאָרֶץ as objects of YHWH's action and does not say whether they are beings or idols.
- **What would settle it.** The concept study of the gods of the nations, with Deut 32:8-9, 17 and Ps 82. **Citation needed:** M. S. Heiser, *The Unseen Realm* (not in the library); an edition of 4QDeutj (named by Deuteronomy).

### R03-032. ἐξουσία on the head, and "because of the angels" (1 Cor 11:10)

- **Books and records.** 1 Corinthians 1Cor.P3.H10; 1Cor.11.7a; 1Cor.P3.WS11.
- **Positions.** Open. ἐξουσία elsewhere in the letter is one's own right; the context is the covering.
- **What would settle it.** A study of ἐξουσία ἐπί and of angels present at worship.

### R03-033. Baptism on behalf of the dead (1 Cor 15:29)

- **Books and records.** 1 Corinthians 1Cor.P3.H11; 1Cor.15.29a.
- **Positions.** Open. Paul argues from the practice without approving or explaining it; the text gives only the practice and the argument.
- **What would settle it.** **Citation needed:** evidence of the practice outside the text (none in the library).

### R03-034. The man and the virgin (1 Cor 7:36-38)

- **Books and records.** 1 Corinthians 1Cor.P3.H12; 1Cor.7.36a; 1Cor.P3.C03; 1Cor.P3.WS14, WS15.
- **Positions.** Open: a betrothed man, or a father or guardian. The deciding words are γαμίζω and ὑπέρακμος.
- **What would settle it.** A word study of γαμίζω in Greek of the period.

### R03-035. Twenty-three thousand (1 Cor 10:8) against twenty-four thousand (Num 25:9)

- **Books and records.** 1 Corinthians 1Cor.P3.H13 (1Cor.10.6a>L1; Num.25.6a). Outside my set, the same matter: Numbers Num.P3.H.007 (Num.25.6a; 1Cor.10.6a, incoming; Num.P3.reading.11).
- **Positions.** Both analysts record the difference and do not harmonise it. Num 25:9 gives 24,000 in the Hebrew and in Rahlfs; 1 Cor 10:8 gives 23,000 who fell in one day.
- **What would settle it.** The council's rule for how the matrix shows a number that differs between an earlier text and a later text that takes it up.

### R03-036. Hos 13:14, cited in 1 Cor 15:55: promise or threat

- **Books and records.** 1 Corinthians 1Cor.P3.H15 (1Cor.15.54a>L0; Hos.13.14a). Outside my set, the same matter: Hosea H-Hos-10 (Hos.13.14a; Hos.P3.sense.11, sense.12; Hos.P3.reading.4).
- **Positions.**
  1. *1 Corinthians:* Paul reads it as promise; the Hebrew context (13:12-16) can be read as threat (אֱהִי; the close נֹחַם יִסָּתֵר מֵעֵינָי).
  2. *Hosea:* both readings are recorded. The book's movement holds both the sentence (13:15-14:1) and the ransom (11:8-9; 14:5). In context the question fits the following נֹחַם יִסָּתֵר מֵעֵינָי. Paul reads the promise, in a Greek form (Rahlfs ῥύσομαι ... λυτρώσομαι), of the resurrection.
- **What would settle it.** The concept study of ransom from death, recording what the first hearers could understand apart from what 1 Corinthians discloses.

### R03-037. Theodotion at Isa 25:8 (κατεπόθη ὁ θάνατος εἰς νῖκος, 1 Cor 15:54)

- **Books and records.** 1 Corinthians 1Cor.P3.H16; 1Cor.15.54a>P3-L1.
- **Positions.** Paul agrees with the Hebrew in sense and not with Rahlfs; his agreement with Theodotion is reported but unread.
- **What would settle it.** **Citation needed:** F. Field, *Origenis Hexaplorum quae supersunt*, at Isa 25:8, or the Göttingen Isaiah apparatus (neither in the library).

### R03-038. Unmarked quotations of the Corinthians' own words (1 Cor 6:12, 13a; 7:1b; 8:1, 4)

- **Books and records.** 1 Corinthians 1Cor.P3.H18; 1Cor.6.12a, 1Cor.7.1a, 1Cor.8.1a, 1Cor.8.4a; 1Cor.P3.C01, C02.
- **Positions.** Likely, not demonstrated. The text marks 1:12, 3:4 and 15:12 as their words and does not mark these.
- **What would settle it.** The council's rule for unmarked quotations.

### R03-039. κεφαλή in 1 Cor 11:3

- **Books and records.** 1 Corinthians 1Cor.P3.H19; 1Cor.11.2a; 1Cor.P3.WS10.
- **Positions.** Open: authority, source, or both. For source: 11:8-9 (origin). For authority: 11:4-5 (honour).
- **What would settle it.** The concept study of headship, with Eph 5:23 and Col 1:18.
- **Related.** R03-077 (ἀνακεφαλαιώσασθαι, Eph 1:10).

## 2 Corinthians

### R03-040. Which sending of Titus and the brother 2 Cor 12:18 refers to

- **Books and records.** 2 Corinthians 2Cor.HO4; 2Cor.12.16a>L0; running log entry 14.
- **Positions.** Open. 12:18 speaks of a past sending whose result is known; 8:18 sends Titus with a brother now; 8:6 says Titus "began before" (προενήρξατο) (8:6, 8:16-18, 12:17-18).
- **What would settle it.** Nothing within the book; a reading of the whole letter's sequence of visits by the council, with the question of the letter's unity kept apart.

### R03-041. The offender of 2 Cor 2:5-11 and 7:12, and the letter written "with many tears" (2:4; 7:8)

- **Books and records.** 2 Corinthians 2Cor.HO5 (referents; running log entry 15); 1 Corinthians.
- **Positions.** Not identified by the text. 7:12 speaks of "the one who did wrong" and "the one wronged", a wrong against a person; 1 Cor 5:1 describes a different offence. The tearful letter is not named (2:3-11; 7:8-12; 1 Cor 5:1-5).
- **What would settle it.** Nothing in Scripture states it; the matter stays open.

### R03-042. The "super-apostles" (2 Cor 11:5; 12:11) and the "false apostles" (11:13)

- **Books and records.** 2 Corinthians 2Cor.HO6; referents; synopses 2Cor.11.5a, 2Cor.11.12a.
- **Positions.** Open. The text sets them close (11:4-5, 12-13) but never says that they are one group; 12:11 compares Paul with the super-apostles without condemning them.
- **What would settle it.** Nothing within the book decides it.

### R03-043. The Lord and the Spirit in 2 Cor 3:16-18

- **Books and records.** 2 Corinthians 2Cor.HO7; 2Cor.WS6; 2Cor.3.12b>L1.
- **Positions.** κύριος at 3:16 is the Lord of Exod 34:34; 3:17 says the Lord is the Spirit and also speaks of "the Spirit of the Lord". Whether κύριος at 3:16 means God or Christ, and how ἀπὸ κυρίου πνεύματος (3:18) is construed, are open. Support: the article of 3:17 points back to 3:16; 4:5 calls Jesus Christ κύριος.
- **What would settle it.** The concept council, with the record of κύριος and πνεῦμα across Paul's letters.
- **Related.** R03-006.

### R03-044. The second ἁμαρτία of 2 Cor 5:21

- **Books and records.** 2 Corinthians 2Cor.HO8; 2Cor.WS11.
- **Positions.** Open between "sin" (Christ treated as sin in our place) and "sin offering". The antithesis with "righteousness of God" favours one sense in both uses. Lev 4:21, 24 Greek (ἁμαρτία ἐστίν) and Isa 53:10 Greek (περὶ ἁμαρτίας) support the second.
- **What would settle it.** A word study of ἁμαρτία, and the concept study of substitution.

### R03-045. κατοπτριζόμενοι (2 Cor 3:18)

- **Books and records.** 2 Corinthians 2Cor.HO9; 2Cor.WS4.
- **Positions.** Beholding as in a mirror, with "reflecting" kept open. Support: the context of seeing (3:7, 13; 4:4-6); Abbott-Smith gives "reflect".
- **What would settle it.** A word study with the period's usage of the middle voice. **Citation needed:** Liddell-Scott-Jones, s.v. κατοπτρίζω.

### R03-046. How the "two or three witnesses" of 2 Cor 13:1 apply

- **Books and records.** 2 Corinthians 2Cor.HO10; 2Cor.13.1b>L0.
- **Positions.** Open. The text joins the rule to "this third time I am coming" and to the warning given "the second time" (13:2); whether the visits and warnings are counted as the witnesses, or witnesses will be heard at the visit, is not stated.
- **What would settle it.** Nothing within the book decides it.

### R03-047. The "third heaven" (2 Cor 12:2) and "paradise" (12:4)

- **Books and records.** 2 Corinthians 2Cor.HO11; referents.
- **Positions.** Open. The account repeats the rapture in two parallel sentences; it does not say whether paradise is the third heaven or within it.
- **What would settle it.** Nothing in Scripture states it.

### R03-048. Whose righteousness "remains for ever" (2 Cor 9:9)

- **Books and records.** 2 Corinthians 2Cor.HO12; 2Cor.RD11; 2Cor.9.8a>L0.
- **Positions.** The giver's, as in Ps 112 (Greek 111), with 9:10 "the harvest of your righteousness". The same words are said of God in Ps 111:3 (Greek 110:3).
- **What would settle it.** The concept study of righteousness; nothing further in this book.

### R03-049. The subject of καταργεῖται (2 Cor 3:14)

- **Books and records.** 2 Corinthians 2Cor.HO13; 2Cor.WS8.
- **Positions.** Open between the veil and the old covenant (3:14-16).
- **What would settle it.** Nothing within the book decides it.

### R03-050. Silvanus (2 Cor 1:19) and Silas (Acts 15-18): one person?

- **Books and records.** 2 Corinthians 2Cor.HO14 (referents); the books named: Acts, 1 Thessalonians, 2 Thessalonians, 1 Peter.
- **Positions.** Probable but not stated by any text. Both are with Paul and Timothy at Corinth (2 Cor 1:19; Acts 18:5); 1 Thess 1:1.
- **What would settle it.** The register of referents across books.

## Romans

### R03-051. The referent of θεός in Rom 9:5

- **Books and records.** Romans Rom.P3.handed.02; Rom.P3.title.04; Rom.9.1a>P3.22; Rom 1:25; 2 Cor 11:31.
- **Positions.** Undecided. *Christ:* the clause follows ὁ Χριστὸς τὸ κατὰ σάρκα, and ὁ ὤν continues it. *The Father:* Paul's doxologies with εὐλογητός are said of God (1:25; 2 Cor 11:31, with ὁ ὤν).
- **What would settle it.** The council on Christ's titles in Paul.
- **Related.** R03-011.

### R03-052. The ἐγώ of Rom 7:7-25

- **Books and records.** Romans Rom.P3.handed.03; Rom.P3.corr.08.
- **Positions.** Undecided. 7:9 ἔζων χωρὶς νόμου ποτέ and 7:11 ἐξηπάτησεν (compare Gen 3:13) suit Adam or Israel at Sinai; the present tenses of 7:14-25 and 7:25b suit the speaker's present; 8:2 ἠλευθέρωσέν σε answers 7:24.
- **What would settle it.** A concept study of the flesh and the Spirit in Paul.

### R03-053. πίστις (Ἰησοῦ) Χριστοῦ: faith in Christ or the faithfulness of Christ

- **Books and records.** Romans Rom.P3.handed.04 (Rom.P3.expr.02; Rom.P3.sense.03; Rom 3:22, 26; Gal 2:16, 20; 3:22; Phil 3:9); Philippians Phil.P3.H.009 (in part: Phil.P3.WS.029). Outside my set, the same matter: Galatians Gal.P3.H001 (Gal.P3.W012; Gal.3.21a>L0).
- **Positions.** Undecided in all three records. Galatians: the believing clauses that follow (2:16 "we believed into Christ Jesus"; 3:22 "to those who believe") favour faith in Christ; the genitive with a person elsewhere (Rom 3:3; 4:16) and the description of the Son in 2:20 leave the other reading open. Romans refers to its word-senses record Rom.P3.sense.03.
- **What would settle it.** A word study of πίστις across all the places of the construction in Paul, with a decision on each place by reading.

### R03-054. δικαιοσύνη θεοῦ: God's own righteousness or the righteousness he gives

- **Books and records.** Romans Rom.P3.handed.05; Rom.P3.expr.01; Rom 1:17; 3:5, 21-26; 10:3; 2 Cor 5:21; Phil 3:9.
- **Positions.** Both are shown (3:5 and 3:22), and 3:26 joins them; 1:17 is undecided (word-senses 01-02).
- **What would settle it.** The word study of δικαιοσύνη.

### R03-055. ἱλαστήριον (Rom 3:25)

- **Books and records.** Romans Rom.P3.handed.06; Rom.3.21b>P3.16; Exod 25:17; Lev 16; Heb 9:5; 4 Macc 17:22.
- **Positions.** Undecided between "mercy seat" and "means of propitiation" (word-senses 04).
- **What would settle it.** The concept study of atonement.
- **Related.** Outside my set, 1 John H-1Jn-17 asks the parallel question of ἱλασμός (1 John 2:2; 4:10): propitiation or expiation.

### R03-056. τέλος νόμου (Rom 10:4)

- **Books and records.** Romans Rom.P3.handed.07; Rom 10:4; 9:31; 6:21-22.
- **Positions.** Undecided between "end" and "goal" (word-senses 05).
- **What would settle it.** The concept study of the law in Paul.

### R03-057. "All Israel" (Rom 11:26) and the time of its salvation

- **Books and records.** Romans Rom.P3.handed.08; Rom 9:6; 11:5, 7, 25-27; Isa 59:20-21; 27:9.
- **Positions.** The text states that a partial hardening lasts until the fullness of the Gentiles comes in, and that so all Israel will be saved; it does not state the extent of "all Israel" in other words. 9:6 distinguishes two uses of "Israel"; 11:28 (beloved for the fathers' sake) and 11:23-24 (natural branches grafted in) speak of ethnic Israel.
- **What would settle it.** The concept study of Israel and the remnant.
- **Related.** R03-105 (Matt 21:43 and "all the nations"); R03-152 and R03-153 (Acts 1:6; 28:25-28); outside my set, Gal.P3.H005 (the Israel of God, Gal 6:16) asks a different question.

### R03-058. The plus in Rahlfs Ps 13:3 (= Rom 3:13-18)

- **Books and records.** Romans Rom.P3.handed.09; Ps 13:3 LXX; Rom 3:13-18.
- **Positions.** Not decided by these texts whether the plus entered the Greek psalter from Romans. Rahlfs prints it; the Hebrew lacks it; Paul's catena draws the same lines from Ps 5, 139, 9, Isa 59 and Ps 35.
- **What would settle it.** **Citation needed:** the apparatus of the Göttingen Psalter.

### R03-059. Ἰουδαίῳ τε πρῶτον: order in time or precedence

- **Books and records.** Romans Rom.P3.handed.12; Rom 1:16; 2:9-10; 3:1-2, 9, 22; 10:12; 11:11-24.
- **Positions.** Undecided (word-senses 16).
- **What would settle it.** The concept study of Jew and Gentile.

### R03-060. Ἰουνίαν and ἐπίσημοι ἐν τοῖς ἀποστόλοις (Rom 16:7)

- **Books and records.** Romans Rom.P3.handed.13.
- **Positions.** Undecided. The edition accents the name as feminine; the phrase allows "among" or "in the eyes of".
- **What would settle it.** The word study of ἐπίσημος and the usage of ἐν with persons. **Citation needed** (period usage of ἐπίσημος with ἐν).

### R03-061. Coals of fire (Rom 12:20; Prov 25:22)

- **Books and records.** Romans Rom.P3.handed.14 (Rom 12:20; Prov 25:21-22; word-senses 14). Outside my set, the same matter from the earlier end: Proverbs H-Prov-11 (Prov.25.21a; Prov.P3.sense.35; Prov.P3.image.17), which names the analyst of Romans.
- **Positions.**
  1. *Romans:* undecided; no usage found that settles it.
  2. *Proverbs:* the coals are most probably the burning shame that may lead the enemy to change, as Rom 12:20-21 applies them; the verse rests the outcome on YHWH (כִּי גֶחָלִים אַתָּה חֹתֶה עַל־רֹאשׁוֹ וַיהוָה יְשַׁלֶּם־לָךְ). An Egyptian penitential rite is sometimes adduced.
- **What would settle it.** A study of the idiom in the literature of the period. **Citation needed:** a study of the Egyptian rite with its source (named by Proverbs), and period usage of the idiom (named by Romans).

### R03-062. Rom 2:15 and Jer 31(38):33

- **Books and records.** Romans Rom.P3.handed.16; Rom 2:14-15; Jer 38:33 LXX.
- **Positions.** Observation only. Shared "written on hearts"; Jeremiah speaks of the new covenant with Israel, Paul of Gentiles who do the law by nature.
- **What would settle it.** The concept study of the law written on the heart.

### R03-063. Rufus (Rom 16:13) and Mark 15:21

- **Books and records.** Romans Rom.P3.handed.17.
- **Positions.** Identity left open: the same name, no other link in the text.
- **What would settle it.** Nothing in Scripture settles it.

## Ephesians

### R03-064. Who are "we" in Eph 1:11-12 (τοὺς προηλπικότας ἐν τῷ Χριστῷ)

- **Books and records.** Ephesians Eph.P3.HO003; Eph.1.11a; Eph.P3.WS005.
- **Positions.** The turn to "you also" (1:13) and the ἡμεῖς / ὑμεῖς of 2:11-22 favour Jewish believers, Paul among them, who hoped in the Messiah before the Gentiles; but 2:3 "we all" includes both, and the "us" of 1:3-10 is everyone in Christ (1:12-13; 2:3; 2:11-18; 3:6).
- **What would settle it.** The concept study of God's people (Israel and the Gentiles) in Paul, reading the person of the verbs across the letter.

### R03-065. ἐκληρώθημεν (Eph 1:11)

- **Books and records.** Ephesians Eph.P3.HO004; Eph.1.11a; Eph.P3.WS001.
- **Positions.** The analyst favours "we were made God's portion" (Deut 32:9; Eph 1:14 περιποίησις; 1:18 "his inheritance in the saints"); the alternative "we obtained an inheritance" is supported by 1:14 "our inheritance" and Col 1:12.
- **What would settle it.** The word study of κληρόω and κληρονομία, with the concept of God's own possession.
- **Related.** R03-182 (a people for his own possession).

### R03-066. The grammar of Eph 1:23 (τὸ πλήρωμα τοῦ τὰ πάντα ἐν πᾶσιν πληρουμένου)

- **Books and records.** Ephesians Eph.P3.HO005; Eph.1.20a; Eph.P3.WS006.
- **Positions.** The church is the fullness of Christ, who fills all in all (middle participle), filled by him rather than completing him; supported by 4:10 ἵνα πληρώσῃ τὰ πάντα and 3:19. Not settled by grammar alone (1:23; 3:19; 4:10, 13; Col 1:19; 2:9-10).
- **What would settle it.** The word study of πλήρωμα and πληρόω in Paul.

### R03-067. The prophets of Eph 2:20

- **Books and records.** Ephesians Eph.P3.HO007; Eph.2.19a, Eph.3.1b, Eph.4.11a.
- **Positions.** Prophets of the new covenant: the same pair "apostles and prophets" receives the revelation "now" (3:5) and is given by the ascended Christ (4:11); the order (apostles first) and the single article favour this. The prophets of Israel cannot be excluded on grammar alone.
- **What would settle it.** The concept study of revelation through apostles and prophets.

### R03-068. The object of the four dimensions (Eph 3:18)

- **Books and records.** Ephesians Eph.P3.HO008; Eph.3.14b.
- **Positions.** The text gives no object. The nearest is the next clause, "to know the love of Christ that surpasses knowledge"; the temple of 2:21-22 and God's wisdom (3:10) are other candidates. No record is made beyond the open question.
- **What would settle it.** Nothing within Ephesians; possibly the concept study of the love of Christ.

### R03-069. The descent of Eph 4:9 (κατέβη εἰς τὰ κατώτερα μέρη τῆς γῆς)

- **Books and records.** Ephesians Eph.P3.HO009; Eph.4.7a; Eph.P3.WS016.
- **Positions.** Undecided between the incarnation ("the lower parts, namely the earth") and a descent to the dead. The Greek psalms use the superlative of the grave and of the womb (Ps 62:10; 138:15); Rom 10:6-7 sets heaven against the abyss.
- **What would settle it.** The concept study of Christ's descent and ascent across the New Testament.

### R03-070. The washing (λουτρόν) of Eph 5:26 and Titus 3:5

- **Books and records.** Ephesians Eph.P3.HO011 (Eph.5.25a; Eph.P3.WS027; it names Titus 3:5); Titus Titus.handon.3 (Titus.3.3a; Titus.expr.13; word-senses λουτρόν, παλιγγενεσία; it names Eph 5:26). The two records name each other.
- **Positions.**
  1. *Eph 5:26 (τῷ λουτρῷ τοῦ ὕδατος ἐν ῥήματι):* undecided. The washing may be baptism or the bride's washing (Ezek 16:9); the word may be the gospel (1:13) or the confession (Rom 10:8-9).
  2. *Titus 3:5 (διὰ λουτροῦ παλιγγενεσίας καὶ ἀνακαινώσεως πνεύματος ἁγίου):* undecided on the construction and on whether a rite of water is in view. One διά governs two genitives joined by καί: either one washing (of both regeneration and renewal), or two means. λουτρόν is literally a bath. The text does not name water or baptism; Eph 5:26 has τοῦ ὕδατος.
- **What would settle it.** The concept study of cleansing, washing and new birth (with the image of the bride), and the word studies of λουτρόν and παλιγγενεσία (with 1 Cor 6:11; John 3:5).

### R03-071. ἐντολὴ πρώτη ἐν ἐπαγγελίᾳ (Eph 6:2)

- **Books and records.** Ephesians Eph.P3.HO012; Eph.6.1a; Eph.P3.WS028.
- **Positions.** Undecided between "the first commandment with a promise" (order in the Decalogue) and "a chief commandment, with a promise" (Rahlfs Exod 20:6, 12; Mark 12:28-29).
- **What would settle it.** The word study of πρῶτος with ἐντολή.

### R03-072. The land clause left out of the fifth commandment (Eph 6:3)

- **Books and records.** Ephesians Eph.P3.HO013; Eph.6.1a; Eph.6.1a>L0, L1.
- **Positions.** Paul cites to ἐπὶ τῆς γῆς and stops; the Greek of Exod 20:12 goes on τῆς ἀγαθῆς ἧς κύριος ὁ θεός σου δίδωσίν σοι, and Deut 5:16 similarly. Paul speaks to Gentile children far from the land. Whether the omission widens the promise to any land, or is only a shortening, the text does not say.
- **What would settle it.** The concept study of the land and the promise in the New Testament.

### R03-073. The evil day (Eph 6:13)

- **Books and records.** Ephesians Eph.P3.HO014; Eph.6.10a.
- **Positions.** With the article, a particular day of assault; but 5:16 "the days are evil" makes the present time evil as a whole. The text does not decide between a day of special trial and the present age.
- **What would settle it.** The concept study of the evil day and the day of redemption (4:30).

### R03-074. The construal of τὴν ἔχθραν (Eph 2:14-15)

- **Books and records.** Ephesians Eph.P3.HO015; Eph.2.14a; Eph.P3.WS010.
- **Positions.** Either in apposition to "the dividing wall", or object of καταργήσας with "the law of the commandments". Either way the enmity is what separated the two. The matrix claim already marks it open, and the analyst agrees.
- **What would settle it.** Grammar alone will not settle it; the council may leave it open.

### R03-075. ἐν πνεύματι (Eph 5:18; 2:22; 3:5; 6:18)

- **Books and records.** Ephesians Eph.P3.HO016; Eph.5.18a; Eph.P3.WS019; the Pass 2 claim of Eph.5.18a.
- **Positions.** *The analyst:* the Holy Spirit, by whom the believers are filled (1:13; 2:18; 3:16, 19; 4:4, 30; 5:18; 6:17-18). *The Pass 2 claim* leaves three readings open. The analyst records his judgement and does not change the claim, because the word study must decide.
- **What would settle it.** The word study of πνεῦμα with ἐν and with πληρόω.

### R03-076. Eph 4:8 (ἔδωκεν) and Ps 68:19 (Greek ἔλαβες; Hebrew לָקַחְתָּ)

- **Books and records.** Ephesians Eph.P3.HO017 (Eph.4.7a>L0; running log item 1). Outside my set, the same matter from the earlier end: Psalms Ps.P3.H12 (Ps.P3.WS10; Ps.P3.RD09).
- **Positions.**
  1. *Ephesians:* an explicit citation (the text says διὸ λέγει), with the difference stated. The Targum's "you gave" is a lower-tier witness that shows the reading existed among Jews, not that Paul used it.
  2. *Psalms:* recorded, not harmonised. The Hebrew and the LXX read "received"; Eph 4:8 reads "gave", a reading attested in Jewish reception (the Targum applies the verse to Moses giving the torah). The Targum is not in the library.
- **What would settle it.** A council decision on citations whose form differs from every Scripture text. **Citation needed:** an edition of the Targum of Psalms and of the Syriac at 68:19 (named by Psalms; Ephesians cites the Targum without a library copy being named).

### R03-077. Whether ἀνακεφαλαιώσασθαι (Eph 1:10) is to be heard with κεφαλή (1:22; 4:15; 5:23)

- **Books and records.** Ephesians Eph.P3.HO019; Eph.1.7a; Eph.P3.WS002, WS014.
- **Positions.** The sense is "to sum up, gather into one" (Rom 13:9). The letter's repeated naming of Christ as head makes a play on the word possible, but the text does not make it.
- **What would settle it.** The word study of ἀνακεφαλαιόω; root history may not decide it (specification of meaning).

## Philippians

### R03-078. "The name above every name" (Phil 2:9)

- **Books and records.** Philippians Phil.P3.H.007; Isaiah 45:23; Phil.P3.E.015; Phil.P3.WS.024; Phil.P3.RD.002.
- **Positions.** 1. *κύριος* (the analyst's judgement): the word that stands for the divine name in the Greek Old Testament, because the confession is κύριος Ἰησοῦς Χριστός and the words are those Isaiah gives to the one God (LXX Isa 45:23; Isa 42:8). 2. *"Jesus":* supported by the wording of 2:10, ἐν τῷ ὀνόματι Ἰησοῦ.
- **What would settle it.** The concept study of the name of God, with the evidence of the Greek Old Testament and the reception of the passage in the early writers.

### R03-079. The opponents of Phil 1:28, 3:2 and 3:18-19: one group or more

- **Books and records.** Philippians Phil.P3.H.008; Phil.P3.T.016; Phil.P3.WS.009, WS.010, WS.039.
- **Positions.** The text names three: those who oppose (ἀντικείμενοι, 1:28); the dogs, evil workers and mutilation (3:2); the enemies of the cross (3:18). The answer "we are the circumcision" shows that the second group insists on circumcision. The text does not show that the three are one group, and the analyst does not identify them. On the answer depends the sense of κοιλία at 3:19 (food laws or appetite) (Rom 16:18).
- **What would settle it.** The concept council, reading the opponents across Galatians, Romans, 2 Corinthians and Philippians.

### R03-080. Senses left undecided in Philippians

- **Books and records.** Philippians Phil.P3.H.009; Phil.P3.WS.001 (ἁρπαγμός), WS.005 (ἐπέχω), WS.017 (ἐγγύς), WS.019 (σύζυγος), WS.026 (πραιτώριον; see R03-A03), WS.029 (πίστις Χριστοῦ; see R03-053), WS.038 (πνεῦμα at 1:27), WS.039 (κοιλία; see R03-079).
- **Positions.** Each is recorded with the open senses and the reason the text does not decide between them.
- **What would settle it.** The word studies, with the period writings named in each record. Several are marked **citation needed** in the records themselves, because the library holds no copy.

### R03-081. Isaiah 53 behind Phil 2:7, Mark 10:45 and 14:24

- **Books and records.** Philippians Phil.P3.H.010 (Isa 52:13-53:12; Phil.P3.L.025; Phil.P3.WS.004); Mark Mark.P3.H-06 (Mark.10.41a>L2). Related outside my set: 1 Peter H-1Pet-12 (the kind of the link from 1 Pet 2:24 to Isa 53:5; R03-A11); 1 Corinthians 1Cor.P3.H07 (Isa 53 at 1 Cor 15:3; R03-029).
- **Positions.**
  1. *Philippians:* the link to Isaiah's servant was upgraded to a probable allusion on the Greek wording (the servant exalted, ὑψωθήσεται; handed over to death; the many). The proposal that ἐκένωσεν renders the Hebrew הֶעֱרָה ("poured out", Isa 53:12) is not supported by the Greek Old Testament, which reads παρεδόθη εἰς θάνατον ἡ ψυχὴ αὐτοῦ, and the link does not rest on it.
  2. *Mark:* removed as a link; kept as an observation. Mark 10:45 shares only ψυχὴ αὐτοῦ and πολλῶν with Isa 53:12 Greek; λύτρον and ἀντί are not in Isaiah 53. The verb παραδίδωμι (Isa 53:6, 12 Greek; Mark 9:31; 10:33) and "for many" (14:24) agree with the servant, but the wording does not show that Mark takes up the chapter.
- **What would settle it.** The link family on the servant of Isaiah, comparing every place where the New Testament takes up Isa 53, and a concept study of the servant and of ransom that reads Isaiah 53 and the passion sayings together.

### R03-082. Partition theories of Philippians

- **Books and records.** Philippians Phil.P3.H.011; Phil.P3.S.001, S.002, S.013.
- **Positions.** *The analyst:* the letter is read as one. The frame of 1:3-11 and 4:10-20 (partnership, φρονέω, the day, the glory of God), the frame of 1:27 and 4:1-3 (στήκετε, συναθλέω), and the pattern of 2:6-11 repeated in 3:7-21 bind the parts. *Partition* (critical scholarship, tier 6) is argued from the abrupt turn at 3:1-2; no named source was read in this pass.
- **What would settle it.** The council, with the tier-6 scholarship read and weighed under the source hierarchy. **Citation needed:** a named critical source arguing partition.

### R03-083. Clement of Phil 4:3

- **Books and records.** Philippians Phil.P3.H.013; Phil 4:3; referents.
- **Positions.** The text names a Clement among Paul's fellow workers at Philippi and says no more. Identification with Clement of Rome is a claim of later writers (Origen and Eusebius, tier 4) and is not established by the text; the referent is left unidentified beyond the letter.
- **What would settle it.** The register of referents, with the early writers read. **Citation needed:** Origen and Eusebius at the places concerned (no copy read in this pass).

## Colossians

### R03-084. "The holy ones in the light" (Col 1:12)

- **Books and records.** Colossians Col.ho.2; Col.ws.2; Col.ref.19.
- **Positions.** Undecided between the believers and the angels. Elsewhere in Colossians ἅγιοι are believers (1:2, 4, 22, 26; 3:12). Jewish writings speak of a lot with the holy ones, meaning angels. "In the light" fits either.
- **What would settle it.** A reading of the Qumran texts and of Acts 26:18 and Eph 1:18 (τῆς κληρονομίας αὐτοῦ ἐν τοῖς ἁγίοις) by the concept council for the concept of inheritance. **Citation needed:** 1QS 11:7-8 (not in the library).
- **Related.** R03-004; R03-091.

### R03-085. "What is lacking of the afflictions of Christ" (Col 1:24)

- **Books and records.** Colossians Col.ho.4; Col.ws.8; Col.L.new.7 (2 Cor 1:5-6).
- **Positions.** Undecided. The text excludes a lack in the reconciling death (1:20-22). Open: (a) the afflictions belonging to Christ's people, of which Paul takes up his share (2 Cor 1:5-6 uses "the sufferings of Christ" of what overflows to the apostle for the church); (b) an appointed measure of affliction before the end, resting on a Jewish expectation of woes before the end.
- **What would settle it.** A study of θλῖψις and πάθημα across Paul's letters. **Citation needed:** the sources for the expected afflictions before the end.

### R03-086. Whose "body of the flesh" is put off, and what "the circumcision of Christ" is (Col 2:11)

- **Books and records.** Colossians Col.ho.5; Col.ws.10; Col.exp.11, Col.exp.20; Col.rd.4.
- **Positions.** Undecided between the believer's fleshly self put off in union with Christ (3:9 uses ἀπεκδυσάμενοι of the believers) and Christ's own body put off in his death (1:22 uses the same phrase of Christ's body, with αὐτοῦ).
- **What would settle it.** A ruling for the concept "circumcision without hands", read with Rom 2:29, Phil 3:3 and Deut 30:6.

### R03-087. "The letter from Laodicea" (Col 4:16)

- **Books and records.** Colossians Col.ho.6; Colossians referents (second letter); Ephesians.
- **Positions.** Undecided. The text names a letter, to be read at Colossae, that comes from Laodicea. The proposals (Ephesians as a circular letter; a lost letter) are outside readings. The absence of ἐν Ἐφέσῳ in some witnesses of Eph 1:1 is a matter of textual evidence not examined in this pass.
- **What would settle it.** The textual evidence of Eph 1:1 and a ruling on the relation of Ephesians to Colossians (R03-A04). **Citation needed:** an apparatus for Eph 1:1.

### R03-088. Col 1:15-20 and Prov 8:22-31

- **Books and records.** Colossians Col.ho.9 (Colossians notes, steps 1 and 4; Proverbs). Outside my set, the same matter from the earlier end: Proverbs H-Prov-02 (Prov.8.22b; Prov.P3.reading.6; Prov.P3.obs.41; Prov.P3.sense.8, 9, 11; it names Col 1:15-17; John 1:1-3; Rev 3:14; 1 Cor 1:24, 30; Col 2:3; Heb 1:2-3).
- **Positions.**
  1. *Colossians:* observation only, not a link. The two passages share the idea of one present at and active in creation (Prov 8:22 ἀρχήν, 8:30), and Col 1:18 calls the Son ἀρχή; Col 2:3 places all wisdom in Christ (Col 2:3 does take up Prov 2:4-6, link Col.L.new.6). But the shared words are common, and the wording does not demonstrate that Paul takes up Proverbs 8.
  2. *Proverbs:* the New Testament speaks of Christ in terms that Prov 8 uses of Wisdom (present at creation, the beginning of God's way, through whom all was made); no New Testament text quotes Prov 8 by formula; the relation is held as an observation. Prov 8 sets Wisdom before the works and not among them; the LXX ἔκτισέν με narrows קָנָנִי to "created". It sets רֵאשִׁית דַּרְכּוֹ (8:22) beside ἡ ἀρχὴ τῆς κτίσεως τοῦ θεοῦ (Rev 3:14) and πρωτότοκος πάσης κτίσεως (Col 1:15).
- **What would settle it.** The concept study of Wisdom and creation and of the Son, reading the New Testament ends together, with Wis 7:25-26 (εἰκών) read as a writing of the period, and a word study of קנה and κτίζω in this context.
- **Related.** R03-090 (Rev 3:14).

### R03-089. The practice opposed in Col 2:18

- **Books and records.** Colossians Col.ho.10; Col.ws.15, ws.16, ws.17, ws.18; Col.ref.22, ref.24.
- **Positions.** Undecided. Each of the three expressions (θέλων ἐν ταπεινοφροσύνῃ; θρησκεία τῶν ἀγγέλων; ἃ ἑόρακεν ἐμβατεύων) has more than one sense supported by evidence, and the combination admits either worship offered to angels or a claim to share in the angels' worship in visions. θέλω ἐν: 1 Kgdms 18:22; 2 Kgdms 15:26; 3 Kgdms 10:9. ἐμβατεύω: Josh 19:49; 2 Macc 2:30; LSJ (inscriptions of Notium and Iasus). θρησκεία with the genitive: no deciding parallel in the library.
- **What would settle it.** A concept study of angels in Paul's letters. **Citation needed:** sources on Jewish and Phrygian practice of the period.

### R03-090. Whether Rev 3:14 (ἡ ἀρχὴ τῆς κτίσεως τοῦ θεοῦ) takes up Col 1:15, 18

- **Books and records.** Colossians Col.ho.11 (the Revelation queue, Rev.3.14a candidate; Colossians readings).
- **Positions.** A candidate only, queued on Revelation. Rev 3:14 is addressed to Laodicea, which Col 2:1 and 4:13-16 name, and it combines ἀρχή with κτίσις; but the wording is short and the words are common (Col 1:15 πρωτότοκος πάσης κτίσεως; 1:18 ἀρχή).
- **What would settle it.** The Revelation analyst's evaluation from the later end.
- **Note of the register.** On branch pass3 as I read it (2026-12-29), `revelation/pass3/queue.jsonl` holds no entry that names Colossians or Rev 3:14. The Revelation running log (item 4) records links to New Testament letters removed where the wording is that of a saying of Jesus or of the Old Testament, with Col 1:18 among its examples; it does not say whether that removal answers this candidate. The candidate is therefore not yet shown to have reached the Revelation analyst.
- **Related.** R03-088.

### R03-091. Whether Acts 26:18 takes up Col 1:12-14

- **Books and records.** Colossians Col.ho.12 (the Acts queue, Acts.26.16a candidate; Col.rd.12; removed link Col.L.r2).
- **Positions.** A candidate only, queued on Acts. Five elements stand together in one sentence in each text: darkness, light, authority, forgiveness of sins, a lot among the holy (Acts: τοῖς ἡγιασμένοις). The order differs, but the cluster is more than shared words. Acts is later.
- **What would settle it.** The Acts analyst's evaluation from the later end.
- **Note of the register.** `acts/pass3/queue.jsonl` holds an entry proposing that the relation be recorded from Acts 26:18 to Ephesians and Colossians ("the closer far end is Col 1:12-14"), with the kind "parallel of the same speaker reported by another author, or observation". It awaits the re-reading of Acts.
- **Related.** R03-084.

## Philemon

### R03-092. Whether the passive ἐχωρίσθη with ἵνα (Phlm 1:15) states a purpose of God

- **Books and records.** Philemon H-03; Phlm.1.15a (subject field: Pass 1 "god_purposes", removed by Pass 2); Phlm.P3.ws.12.
- **Positions.** Open. The text offers a purpose (ἵνα αἰώνιον αὐτὸν ἀπέχῃς) that neither man set, and names no agent; τάχα makes it tentative. The analyst does not restore "god_purposes" as a stated subject. Pass 1 had it; Pass 2 removed it.
- **What would settle it.** The concept study of divine purpose in events, reading the passive with purpose clauses in Paul (Rom 8:28; Phil 1:12) and Gen 50:20 (ὁ δὲ θεὸς ἐβουλεύσατο περὶ ἐμοῦ εἰς ἀγαθά), without forcing a link.

### R03-093. "Even beyond what I say" (Phlm 1:21): freedom for Onesimus, or his return to Paul's service

- **Books and records.** Philemon H-04; Phlm.1.21a, Phlm.1.13a.
- **Positions.** Open; the text does not say. 1:13 (ὃν ἐγὼ ἐβουλόμην πρὸς ἐμαυτὸν κατέχειν, ἵνα ὑπὲρ σοῦ μοι διακονῇ) shows what Paul would have wished; 1:16 asks for a change in how Onesimus is had, not stated as release. Col 4:9 shows Onesimus travelling as Paul's messenger, which does not settle his status.
- **What would settle it.** Nothing in Scripture states the outcome.

### R03-094. πρεσβύτης (Phlm 1:9): "old man" or "envoy"

- **Books and records.** Philemon H-05; Phlm.P3.ws.09; Phlm.P3.title.10; the authorship record (unresolved).
- **Positions.** Undecided. 2 Macc 11:34 πρεσβῦται Ῥωμαίων (envoys, in a letter prescript); 4 Macc 5:6 ὦ πρεσβῦτα (old man); Eph 6:20 πρεσβεύω ἐν ἁλύσει with παρρησιάσωμαι beside Phlm 1:8-9.
- **What would settle it.** The word study of πρεσβύτης / πρεσβευτής across the Greek Old Testament, the Apocrypha and documentary usage. **Citation needed:** a study of the spelling interchange in Koine (for example Gignac, *Grammar of the Greek Papyri*, vol. 1).

### R03-095. Whose house is meant by κατ’ οἶκόν σου (Phlm 1:2)

- **Books and records.** Philemon H-06; the claim and addressee of Phlm.1.1a; Phlm.P3.ref.03, ref.06.
- **Positions.** Undecided, Philemon more probable: he is named first and is the singular addressee from 1:4, and the request concerns the one in whose house Onesimus belongs. Archippus is the nearest name. Col 4:17 names Archippus without a house.
- **What would settle it.** Nothing further in Scripture.

### R03-096. To whom the ὑπακοή of Phlm 1:21 is owed

- **Books and records.** Philemon H-07; Phlm.P3.ws.21; Phlm.P3.struct.05.
- **Positions.** Open. The analyst's reading: obedience to τὸ ἀνῆκον (1:8), what is fitting in Christ, given freely (1:14 κατὰ ἑκούσιον; 1:21 πεποιθὼς τῇ ὑπακοῇ σου; compare 2 Cor 7:15). The text does not state it.
- **What would settle it.** The concept study of obedience in Paul's letters.

### R03-097. Phlm 1:15-16 and the law of the brother who is not to serve as a slave (Lev 25:39-46), or of the slave "for ever" (Exod 21:5-6; Deut 15:12-17)

- **Books and records.** Philemon H-08; observation Phlm.1.15a>P3-O1; the Pass 2 notes to Exod.21.5a and Deut.15.16a.
- **Positions.** Not shown by the wording; the ideas meet. Recorded as an observation only (Lev 25:39-40, 46 LXX; Exod 21:5-6 LXX; Deut 15:12, 16-17 LXX).
- **What would settle it.** The concept study of slavery and brotherhood under the law and in the church, judging whether the authors connect these ideas.

### R03-098. ἡ κοινωνία τῆς πίστεώς σου (Phlm 1:6)

- **Books and records.** Philemon H-09; Phlm.P3.ws.05; Phlm.P3.corr.07.
- **Positions.** Undecided; partnership arising from faith is favoured by the return of κοινωνός at 1:17.
- **What would settle it.** The word study of κοινωνία.

### R03-099. αἰώνιον (Phlm 1:15): "permanently" or "eternally"

- **Books and records.** Philemon H-10; Phlm.P3.ws.13.
- **Positions.** Undecided; ἐν κυρίῳ (1:16) supports the fuller sense.
- **What would settle it.** The word study of αἰώνιος in Paul.

### R03-100. συναιχμάλωτος (Phlm 1:23): literal or figurative

- **Books and records.** Philemon H-13; Phlm.P3.image.04; Phlm.P3.title.09.
- **Positions.** Undecided. Col 4:10 gives the word to Aristarchus, Philemon to Epaphras (Phlm 1:23-24; Col 4:10, 12; Rom 16:7).
- **What would settle it.** The word study of συναιχμάλωτος / αἰχμάλωτος.

## Matthew

### R03-101. "This generation" and the time sayings (Matt 10:23; 16:28; 24:34; Mark 13:24-30; Luke 21:32)

- **Books and records.** Matthew H-03 (Matt.P3.reading.05, reading.06, reading.08; Matt.P3.expr.03; Matt.P3.ws.01); Mark Mark.P3.H-04 (Mark.13.24a>L0, L1, L2; Mark.P3.sense.06, sense.07). Outside my set, the same matter: Luke Luke.P3.H-06 (Luke 17:20-37; 21:5-36; ἡ γενεὰ αὕτη).
- **Positions.**
  1. *All three analysts:* ἡ γενεὰ αὕτη means the people then living (Matt.P3.ws.01; Mark.P3.sense.06; Luke 7:31; 11:29-32, 50-51; 17:25).
  2. *Matthew:* the parable of 24:32-33 places "all these things" before the coming ("when you see all these things, know that he is near"); 24:36 turns with περὶ δέ to "that day and hour", which only the Father knows. The book does not say whether 10:23 and 16:28 refer to the transfiguration, the resurrection and the authority of 28:18, the events of AD 70, or a coming not yet (16:28 followed by 17:1-9; 26:64 ἀπ’ ἄρτι ὄψεσθε).
  3. *Mark:* "all these things" takes up the disciples' question about the temple (13:4); whether it includes the heavenly signs and the coming of the Son of Man (13:24-27) is not settled; 13:32 sets "that day or hour" apart as known to the Father alone.
  4. *Luke:* 21:20-24 speaks of Jerusalem surrounded by armies and trodden by the nations; 21:25-28 of the Son of Man coming in a cloud. The text does not join or separate the two parts in so many words.
  5. *Outside reading:* J. Stuart Russell, *The Parousia* (1878, tier 8), reads the whole discourse as fulfilled in the generation of AD 70 (recorded by Mark and Luke as an outside reading, neither adopted nor rejected). Other readings take Mark 13:24-27 as still future. The Matthew analyst notes that Russell is not in the library and was not read.
- **What would settle it.** The concept study of the coming of the Son of Man (and of the day of the LORD) across the Gospels, Acts, the letters and Revelation, with its timeline, as the instructions direct; and the word studies of παρουσία, ἔρχομαι and γενεά. **Citation needed:** Russell, *The Parousia*, is not in the library (Mark, Matthew).
- **Related.** R03-102 (the cosmic signs); R03-138 (Mark 9:1 and the transfiguration); R03-115 (the coming of Jesus in John); R03-190 (the nearness in Revelation); R03-002 (1 Thess 2:16).

### R03-102. The darkened sun and falling stars (Matt 24:29; Mark 13:24-25): literal, or the prophets' figure for judgement in history

- **Books and records.** Matthew H-04 (Matt.P3.reading.07; Matt.P3.image.18; Matt.24.29a>P3-L1 to Isa 13:10; Matt.24.29a>L0 to Isa 34:4); Mark Mark.P3.H-04 (in part).
- **Positions.** *Both analysts:* the wording is that of Isa 13:10 (Babylon) and Isa 34:4 (Edom), where it describes judgement on nations in history; Matthew sets it "immediately after the tribulation of those days" and with the Son of Man's coming on the clouds (Dan 7:13). The wording alone does not settle whether it is figurative, as in Isaiah for the fall of kingdoms, or literal (Rev 6:12-13).
- **What would settle it.** The image study of the darkened sun and the falling stars across the Prophets and Revelation.

### R03-103. "The least of these my brothers" (Matt 25:40)

- **Books and records.** Matthew H-05; Matt.P3.ref.30; Matt.P3.ws.21; Matt.25.31b>L2, L9.
- **Positions.** The book's own usage favours the disciples: Jesus' brothers are those who do the Father's will (12:49-50) and the disciples (28:10); the "little ones" are disciples (10:42; 18:6, 10, 14); receiving a disciple with a cup of water is rewarded (10:40-42); the judged are "all the nations", distinct from the brothers. The text does not exclude a wider reference to all who are in need.
- **What would settle it.** The concept study of brotherhood in Jesus and of the judgement of the nations.

### R03-104. ταύτῃ τῇ πέτρᾳ (Matt 16:18)

- **Books and records.** Matthew H-06; Matt.P3.image.10; Matt.P3.ws.07; Matt.16.17a>L1.
- **Positions.** The wordplay Πέτρος / πέτρα is deliberate. The building image is that of 7:24-25, the house on the rock of Jesus' words. The wording does not decide whether the rock is Peter, his confession (16:16), or Jesus himself (21:42).
- **What would settle it.** The concept study of the church and its foundation, with 1 Cor 3:11, Eph 2:20 and 1 Pet 2:4-8.

### R03-105. The ἔθνος of Matt 21:43, and whether πάντα τὰ ἔθνη (24:14; 25:32; 28:19) includes Israel

- **Books and records.** Matthew H-07; Matt.P3.ws.18; Matt.P3.ref.23, ref.24; Matt.P3.struct.30.
- **Positions.** In 21:43 a people is defined by bearing the kingdom's fruit, set against the chief priests and Pharisees (21:45). The book limits the mission to Israel during the ministry (10:5-6; 15:24) and widens it to all nations after the resurrection (28:19). Whether "all the nations" includes Israel is not stated.
- **What would settle it.** The concept study of Israel and the nations across the New Testament.
- **Related.** R03-057; R03-152; R03-153.

### R03-106. Ναζωραῖος κληθήσεται (Matt 2:23)

- **Books and records.** Matthew H-08; Matt.P3.title.11; Matt.P3.ws.24; Matt.2.22a.
- **Positions.** No Old Testament text has the word. The plural "through the prophets" may point to a theme. The candidates are נֵצֶר (Isa 11:1), נָזִיר (Judg 13:5), and the despised one; none is settled (Matt 26:69-71, the Nazarene beside the Galilean).
- **What would settle it.** **Citation needed:** evidence of a first-century Hebrew or Aramaic wordplay on נֵצֶר or נָזִיר.

### R03-107. Matt 27:9-10: "Jeremiah the prophet" for words closest to Zech 11:12-13

- **Books and records.** Matthew H-09 (Matt.P3.reading.11; Matt.27.9a>L0 to Zech 11:13; Matt.27.9a>L1 to Jer 32:9; Matt.27.9a>L4 to Jer 18:2). Outside my set, the same matter: Jeremiah Jer.P3.H-16 (Jer.18.1b, Jer.19.1a, Jer.32.6b) and Zechariah H-Zech-06 (Zech.11.4b; Zech.P3.reading.6).
- **Positions.** All three analysts record the attribution and do not harmonise it. The quoted words are closest to Zech 11:12-13 (thirty pieces of silver, the price set on one, "cast it to the potter", the house of the LORD). The potter's house, the buying of a field and the valley that becomes a burial place come from Jeremiah (18:1-4; 19:1-13, with 19:6, 11; 32:6-15). Matthew and Jeremiah note that Matthew may be joining the two under the name of the greater prophet; the text does not say so.
- **What would settle it.** The link family of composite citations across the New Testament (compare Mark 1:2-3, R03-A13), and the council's decision on how a link records a citation that joins two books under one name.

### R03-108. "Zechariah son of Barachiah" (Matt 23:35)

- **Books and records.** Matthew H-10 (Matt.P3.ref.25; Matt.23.34a). Outside my set, the same matter: 2 Chronicles 2Chr.P3.handed.06 (2Chr.P3.reading.06; 2Chr.P3.ref.09) and Zechariah H-Zech-07 (Zech.1.1a; 2Chr.24.20a). Related: Ezra Ezra.ho.10 (Zechariah "son of Iddo" in Ezra 5:1; 6:14 and "son of Berechiah son of Iddo" in Zech 1:1).
- **Positions.** All three analysts record the difference and do not identify the two men. 2 Chr 24:20-22 tells of Zechariah son of Jehoiada, stoned in the court of the house of the LORD; the place, the killing in the house and the requiring of blood fit "between the sanctuary and the altar", and he is the last murder in the Hebrew canon's order. Zech 1:1 names the prophet Zechariah son of Berechiah (בֶּן־בֶּרֶכְיָה), whose patronymic Matthew gives. Luke 11:51 has no patronymic.
- **What would settle it.** The referent study of the persons named Zechariah, with the order of the Hebrew canon; the council's handling of a conflict between two books, recorded and not harmonised. **Citation needed** (2 Chronicles): the textual evidence of Matthew and its early readers.

### R03-109. Binding and loosing (Matt 16:19; 18:18) and the future perfect periphrasis

- **Books and records.** Matthew H-11; Matt.P3.expr.13; Matt.16.17a>L2; Matt.18.18a>L0.
- **Positions.** In 18:15-18 the context is a brother who sins and refuses correction, so binding and loosing there concern sin held or released in the gathered church. The grammar ἔσται δεδεμένον does not settle whether heaven has already decided or will ratify (16:19; 18:15-20; Isa 22:22).
- **What would settle it.** The word study of δέω / λύω with the Jewish usage of the period. **Citation needed:** a source on rabbinic usage of "bind" and "loose" for forbidding and permitting.

### R03-110. The third set of fourteen generations (Matt 1:17)

- **Books and records.** Matthew H-14; Matt.P3.struct.32; Matt.1.2b.
- **Positions.** The narrator states three fourteens. The third has thirteen names after Jechoniah if Jechoniah is counted in the second. The text does not settle the count, and no harmonisation is recorded (1:11-17).
- **What would settle it.** A structure study of the genealogy with 1 Chr 3.

### R03-111. ἐπιούσιος (Matt 6:11; Luke 11:3) and βιάζεται (Matt 11:12)

- **Books and records.** Matthew H-15 (Matt.P3.ws.02, ws.03; for ws.14, τοῦ πονηροῦ, see R03-014). Outside my set, the same word: Luke Luke.P3.H-16 (in part: ἐπιούσιος at 11:3, Luke.P3.ws.03).
- **Positions.** ἐπιούσιος: the derivation is undecided (Matthew); the evidence found in the library is stated in each record (Luke). βιάζεται: passive or middle is undecided, and the context leans hostile (LSJ; Abbott-Smith).
- **What would settle it.** The word studies. **Citation needed:** the Aramaic behind the Lord's Prayer for ἐπιούσιος (Matthew); papyri and writings of the period, for example Moulton-Milligan (Luke).

### R03-112. Matthew's agreement with the Alexandrian text of Zech 13:7 (Matt 26:31)

- **Books and records.** Matthew H-16; Matt.26.31b>L0; running log step 2, item 6.
- **Positions.** Rahlfs prints πατάξατε τοὺς ποιμένας (plural) and does not have the Alexandrian reading in its main text. Pass 2 reports that Alexandrinus reads πάταξον τὸν ποιμένα καὶ διασκορπισθήσονται τὰ πρόβατα τῆς ποίμνης, close to Matthew; that report is not verified from a library source. Matthew's first person πατάξω agrees with no form.
- **What would settle it.** **Citation needed:** the Göttingen Twelve Prophets apparatus, or a transcription of Codex Alexandrinus.
- **Related.** R03-130 (Mark's πατάξω and the agency of God).

## John

### R03-113. χάριν ἀντὶ χάριτος (John 1:16)

- **Books and records.** John H-01; John.1.16a; John expressions (1:16); John.P3.ws.06.
- **Positions.** Undecided between "grace in place of grace" (the grace through Jesus Christ succeeding the grace given in the law, 1:17) and "grace upon grace" (accumulation). ἀντί normally means "in place of"; 1:17 (ὅτι ὁ νόμος διὰ Μωϋσέως ἐδόθη, ἡ χάρις καὶ ἡ ἀλήθεια διὰ Ἰησοῦ Χριστοῦ ἐγένετο) sets the two gifts side by side without a word of opposition.
- **What would settle it.** A ruling of the concept council on grace and the law across John, Paul and Hebrews, with the lexicon entry for ἀντί.

### R03-114. The "gods" of Ps 82:6 cited at John 10:34-36

- **Books and records.** John H-04 (John.10.34a; referents θεοί, 10:34). Outside my set, the same matter from the earlier end: Psalms Ps.P3.H06 (Ps.P3.R07; Ps.P3.WS13; Ps.82.8a>N1; Ps.P3.RD11; it names Deut.ho.2).
- **Positions.**
  1. *John:* the text identifies them only as those "to whom the word of God came" (10:35). Outside readings: Heiser (tier 6) reads Ps 82 of the divine council (members of the heavenly host); other readers take them as Israel's judges, or Israel at Sinai. Not read from the library.
  2. *Psalms:* heavenly beings, the gods to whom the nations were allotted (Deut 32:8-9 in the reading of 4QDeutj and the LXX; Deut 4:19), judged for unjust rule and sentenced to die like man (82:1 בַּעֲדַת־אֵל; 82:6 בְּנֵי עֶלְיוֹן; 82:7 כְּאָדָם תְּמוּתוּן; 82:8; 89:6-8; Rahlfs θεῶν). Jesus' argument in John 10:34-36 is recorded beside this reading and does not settle the referent for the first hearers. Heiser's reading agrees and is recorded as illumination, not authority.
  3. *Human judges* (or Israel at Sinai): the other reading named by both records.
- **What would settle it.** The council's study of the divine council and the Deuteronomy 32 worldview across Scripture (Deut 32; Job 1-2; 1 Kgs 22:19; Ps 29; 89; Dan 7; 10), with Ps 82 read in its own context and the text of Deut 32:8 (R03-031). **Citation needed:** Heiser's work (not in the library; John), and an edition of 4QDeutj (R03-031).

### R03-115. The coming of Jesus in John (14:3; 14:18-23; 16:16-22; 21:22-23)

- **Books and records.** John H-06; John.14.1a, John.14.18a, John.16.16a, John.21.20a.
- **Positions.** The book distinguishes a coming that the disciples see after "a little while" (16:16, fulfilled in 20:19-20), a dwelling of the Father and the Son with the believer (14:23), and a coming "until I come" (21:22) left unexplained. 14:3 (πάλιν ἔρχομαι καὶ παραλήμψομαι ὑμᾶς) is not tied by the text to any one of these. Outside reading (tier 8): Russell, *The Parousia*, places the coming of 21:22 within the life of the disciple; not read from the library.
- **What would settle it.** The concept study of the coming of the Son across the Gospels, the letters and Revelation. **Citation needed:** Russell, *The Parousia*.
- **Related.** R03-101.

### R03-116. "The Father is greater than I" (John 14:28)

- **Books and records.** John H-07; John.14.28a.
- **Positions.** Within the book the Son is sent and the Father sends (5:23, 30; 13:16), and the Son is one with the Father (10:30) and is God (1:1; 20:28). The text does not state in what respect the Father is greater.
- **What would settle it.** The concept study of the Father and the Son.

### R03-117. The day and hour of the crucifixion (John 18:28; 19:14, 31) against Mark 14:12 and 15:25

- **Books and records.** John H-08; John.18.28a, John.19.13a; the links to Mark (parallel accounts).
- **Positions.** John places the trial before the Passover meal (18:28) on the day of Preparation of the Passover, "about the sixth hour" (19:14). Mark places the meal before the arrest and the crucifixion at the third hour (14:12; 15:25, 42). Not settled within John, and not harmonised.
- **What would settle it.** The synthesis of the Gospels, with the Mark and Luke analysts' records.

### R03-118. John 21 and the "we" of 21:24

- **Books and records.** John H-10; John.21.24a; structure (20:30-31; 21:24-25); the 3 John queue (3 John 1:12).
- **Positions.** 20:30-31 closes the book; chapter 21 opens with μετὰ ταῦτα and closes again (21:24-25). The "we" who attest the disciple's witness are not named. The text does not show whether chapter 21 is by the same hand (19:35; 3 John 12).
- **What would settle it.** The reference of facts and the authorship notes, with the 1-3 John analysts' records.
- **Related.** R03-A02 (John H-22, John 21:24 and 3 John 12).

### R03-119. The sequence at John 14:31 and chapters 15-17

- **Books and records.** John H-11; John.14.30a; John.S3.
- **Positions.** The text does not say where chapters 15-17 are spoken after ἐγείρεσθε, ἄγωμεν ἐντεῦθεν (14:31) and before 18:1. The matrix order is kept; no structural claim is made.
- **What would settle it.** No ruling is needed within the book; recorded so that the synthesis does not assume a setting.

### R03-120. The subject of "he has blinded their eyes" (John 12:40) and of "he saw his glory" (12:41)

- **Books and records.** John H-12; John.12.37a; John.12.37a>L1; added link John.12.37a>P3-L2 (Isa 6:1-3).
- **Positions.** In 12:40 the subject of τετύφλωκεν is God, by the sense of Isa 6:10 as John gives it; the text does not name him. In 12:41 αὐτοῦ refers to Jesus by the context (12:37, 42 εἰς αὐτόν). The link to Isa 6:1-3 is recorded on that reading.
- **What would settle it.** The concept study of the glory of God seen.

### R03-121. ἐκάθισεν (John 19:13): Pilate sat, or he seated Jesus

- **Books and records.** John H-13; John.19.13a; John.P3.ws.25; John.P3.corr.06.
- **Positions.** Undecided; both are grammatical. Outside reading: Justin and the Gospel of Peter tell of Jesus seated on a judgement seat; not read from the library.
- **What would settle it.** A lexical ruling, with the early readings read. **Citation needed:** Justin (First Apology) and the Gospel of Peter at the places concerned.

### R03-122. παρέδωκεν τὸ πνεῦμα (John 19:30)

- **Books and records.** John H-17; John.19.28a.
- **Positions.** Either "he gave up his spirit" (died) or "he handed over the Spirit". The verb is the book's word for handing over (18:30, 35; 19:16); 7:39 ties the giving of the Spirit to the glorification; 20:22 records the giving. The synopsis keeps "gave up his spirit".
- **What would settle it.** The concept study of the Spirit in John.

### R03-123. The construal of John 8:25 (Τὴν ἀρχὴν ὅ τι καὶ λαλῶ ὑμῖν;)

- **Books and records.** John H-18; John.8.25a.
- **Positions.** Undecided: "what I have told you from the beginning", or "why do I speak to you at all?". The edition prints it as a question, with a variant sign at ὅ τι.
- **What would settle it.** A lexical ruling on τὴν ἀρχήν as an adverb.

### R03-124. ἀγαπάω and φιλέω in John 21:15-17

- **Books and records.** John H-19; John.21.15a; John.P3.ws.15.
- **Positions.** The analyst leans to variation of style: both verbs are used of the Father's love for the Son (3:35; 5:20) and of Jesus' love for Lazarus (11:3, 5, 36); Peter is grieved at the third asking, not at a change of verb. The other reading (a difference of sense between the verbs) is the open alternative.
- **What would settle it.** The word study of love.

### R03-125. ἐμβριμάομαι (John 11:33, 38)

- **Books and records.** John H-20; John.11.33a, John.11.38a; John.P3.ws.16.
- **Positions.** Undecided between indignation and deep inward groaning. Elsewhere the verb denotes a stern charge or indignation (Mark 1:43; 14:5; Dan 11:30 LXX, Old Greek).
- **What would settle it.** The word study, with usage of the period read from the library.

### R03-126. κατέλαβεν (John 1:5)

- **Books and records.** John H-21; John.1.3a; John.P3.ws.02; John.P3.corr.04.
- **Positions.** Undecided between "overcame" and "grasped" (1:5; 1:10-11; 12:35).
- **What would settle it.** The word study.

### R03-127. The boundaries of the speeches in John 3:10-21 and 3:27-36

- **Books and records.** John H-23; John.3.16a, John.3.18a, John.3.19a, John.3.31a, John.3.34a.
- **Positions.** The text does not mark where Jesus' words to Nicodemus end, or where John's words end. The matrix gives the speaker with "or readers"; the synopses report the content without assigning a new speaker.
- **What would settle it.** No ruling is needed for meaning; the synthesis should not assume either boundary.

## Mark

### R03-128. One occasion or two (Mark 10:41-45 and Luke 22:24-27; Mark 11:15-17 and John 2:13-17)

- **Books and records.** Mark Mark.P3.H-02; Mark.10.41a>L1, Mark.11.15b>L4.
- **Positions.** Neither text shows whether Luke 22:24-27 tells the same occasion as Mark 10:41-45 (Luke sets the dispute at the supper), or whether John 2:13-17 tells the same clearing of the temple as Mark 11:15-17 (John sets it at the first Passover of the ministry, with other words). Both are kept as cross-references; Mark's own order is not changed.
- **What would settle it.** A reading of the four Gospels together by the council or the link families.
- **Related.** R03-A06.

### R03-129. The fuller sense of ἐγώ εἰμι (Mark 6:50; 14:62) and the name of Exod 3:14

- **Books and records.** Mark Mark.P3.H-07 (Mark.P3.sense.09; Mark.6.45b>P3-L1). Outside my set, the same matter from the earlier end: Exodus Exod.P3.H02 (Exod.P3.T01; Exod.P3.WS01; Exod.3.13b), which names the later use of ἐγώ εἰμι (John 8:58 and elsewhere).
- **Positions.**
  1. *Mark:* in 6:50 the plain sense is "it is I". The setting is God's walking on the sea and passing by (Job 9:8, 11), and the words are God's self-designation in the Greek of Isa 43:10 and 51:12 and Exod 3:14. Whether Mark means that fuller sense is perceived but not shown by the wording.
  2. *Exodus:* "I will be" and "I am" are both held for אהיה אשר אהיה: the context (3:12 "I will be with you"; Gen 26:3; 31:3) gives a presence promised; the Greek (ἐγώ εἰμι ὁ ὤν) takes it as being.
- **What would settle it.** A word study of ἐγώ εἰμι across the Greek Old Testament and the Gospels, and of היה in the first person with God as speaker.

### R03-130. The passive "handed over" and the agency of God (Mark 9:31; 10:33; 14:21, 41)

- **Books and records.** Mark Mark.P3.H-09; Mark.P3.sense.19; Mark.P3.struct.16.
- **Positions.** The passives of παραδίδωμι leave the agent unnamed; the narrative names human agents (Judas, the chief priests, Pilate). 14:21 ("goes as it is written"), 14:27 ("I will strike the shepherd") and 14:36 (the cup from the Father) show that God's purpose stands behind the handing over; they do not state that God is the agent of the passive. Zech 13:7 Hebrew has the imperative הַךְ; Mark has πατάξω, first person, God speaking.
- **What would settle it.** A concept study of handing over and of God's purpose in the death of the Son.
- **Related.** R03-112.

### R03-131. Abiathar at Mark 2:26

- **Books and records.** Mark Mark.P3.H-11 (Mark.2.23a>L0). Outside my set, the same matter: 1 Samuel 1Sam.ho.3 (the Mark links on 1Sam.21.5a; 1Sam.ref.25, ref.26; 1Sam.rd.10).
- **Positions.** Both analysts record the difference and do not harmonise it. Mark names the high priest Abiathar (ἐπὶ Ἀβιαθὰρ ἀρχιερέως); 1 Sam 21:2 names the priest Ahimelech, and Abiathar is his son (22:20; also 23:6; 30:7). Matthew and Luke do not name the priest. ἐπί with the genitive can mean "in the time of" or "at the passage about" (compare Mark 12:26 ἐπὶ τοῦ βάτου); both analysts record this as a possible reading with its basis.
- **What would settle it.** A ruling on how the matrix records a conflict between two texts of Scripture on a name, and the council's reading of Mark 2:26.

### R03-132. Herodias' first husband (Mark 6:17) and Josephus

- **Books and records.** Mark Mark.P3.H-12; Mark.6.17b; Josephus (outside source).
- **Positions.** Mark says Herodias was the wife of Herod's brother Philip. Josephus says she was married to Herod, son of Herod the Great by Mariamne the daughter of Simon, and that her daughter Salome married Philip the tetrarch; he also gives Herod's motive for John's death as fear of sedition, and names Machaerus as the place. The conflict is recorded, not harmonised: a lower tier does not overrule Scripture. Josephus was read in English only (Whiston, *Antiquities* 18.5.1-4, https://www.gutenberg.org/files/2848/2848-h/2848-h.htm); Whiston's "[Philip]" after "Herod" in 18.5.4 is the translator's bracket, not Josephus' word.
- **What would settle it.** The council's ruling on recording conflicts with historical writers. **Citation needed:** the Greek text of Josephus, *Antiquities* 18.5 (not in the library).

### R03-133. Mary the mother of James and Joses (Mark 15:40, 47; 16:1) and the brothers of Jesus (6:3)

- **Books and records.** Mark Mark.P3.H-13; Mark.15.40a, Mark.15.42b, Mark.16.1b, Mark.6.1b; Matthew; John.
- **Positions.** 15:40 "Mary the mother of James the younger and Joses", 15:47 "Mary of Joses" and 16:1 "Mary of James" are taken as one woman. 6:3 names Jesus' brothers James and Joses. Whether this Mary is the mother of those brothers is not shown and is left open in the referents; Mark does not say that the women at the cross include Jesus' mother.
- **What would settle it.** The register of referents across the Gospels (John 19:25).

### R03-134. Psalm 22 at Mark 15:34: the opening cry, or the whole psalm

- **Books and records.** Mark Mark.P3.H-16; Mark.15.33b>L0, Mark.15.21b>L0, Mark.15.29a>L1.
- **Positions.** Mark quotes the first verse; he also tells the division of garments (22:19) and the wagging heads (22:8) in the psalm's words. The psalm moves from forsakenness to deliverance and the praise of the nations (22:23-32). Whether Mark means the cry alone or the whole psalm to be heard is perceived, not stated.
- **What would settle it.** A concept study of the righteous sufferer across the Psalms and the Gospels.

### R03-135. The centurion's υἱὸς θεοῦ (Mark 15:39)

- **Books and records.** Mark Mark.P3.H-17; Mark.P3.sense.18.
- **Positions.** For the book the words confess Jesus as the Son of God, by the σχίζω frame (1:10-11; 15:38-39) and the voice at 1:11, with the anarthrous predicate before the verb. What the speaker himself meant is not stated.
- **What would settle it.** The concept study of the Son of God.

### R03-136. ἀπέχει (Mark 14:41) and ἐπιβαλών (14:72)

- **Books and records.** Mark Mark.P3.H-18; Mark.P3.sense.01, sense.02.
- **Positions.** Both senses are undecided (see the word-senses records); the meaning of each scene does not depend on the choice. Abbott-Smith s.vv.; papyrus receipts as reported there.
- **What would settle it.** The word study. **Citation needed:** the papyri (Moulton-Milligan) consulted from a local copy (see R03-A20).

### R03-137. The young man (νεανίσκος) of Mark 14:51-52 and 16:5

- **Books and records.** Mark Mark.P3.H-19; Mark.14.51a, Mark.16.1b.
- **Positions.** The same noun is used of the young man who flees naked, leaving his linen cloth, and of the young man in a white robe in the tomb (νεανίσκος only at 14:51 and 16:5; σινδών 14:51-52 and 15:46; στολὴ λευκή 16:5). A relation between them is perceived from the noun and the garments; it is not shown, and no claim is made.
- **What would settle it.** Nothing within the text; recorded so that the observation is not lost.

### R03-138. Mark 9:1 (Luke 9:27; Matt 16:28) and the transfiguration

- **Books and records.** Mark Mark.P3.H-20 (Mark.9.1b, Mark.9.2b; it names Matthew, Luke and 2 Peter). Outside my set, the same matter: Luke Luke.P3.H-04 (Luke.9.27a, Luke.9.28b). Matthew H-03 asks the same of Matt 16:28 (R03-101).
- **Positions.**
  1. *Mark:* Mark places "some standing here will not taste death until they see the kingdom of God having come with power" directly before "after six days" and the transfiguration. Whether the transfiguration is the seeing promised, or a foretaste of a later coming in power (13:26 "with great power and glory"), is not settled by the text.
  2. *Luke:* Luke joins the saying to the transfiguration "about eight days after these sayings"; the kingdom is also seen as present in Jesus (11:20; 17:21) and as coming (21:31). Not decided.
  3. *Matthew:* 16:28 is followed by 17:1-9; the book does not say whether it refers to the transfiguration, the resurrection and 28:18, the events of AD 70, or a coming not yet.
- **What would settle it.** The concept study of the kingdom of God, with its timeline.
- **Related.** R03-101; R03-A06 (2 Pet 1:16-18 and the transfiguration).

## Acts

### R03-139. What Saul's companions heard, and how they stood or fell (Acts 9:7; 22:9; 26:14)

- **Books and records.** Acts Acts.P3.H-01; Acts.9.7a, Acts.22.9a, Acts.26.12a; Acts.P3.struct.08.
- **Positions.** The three tellings differ: in 9:7 they stood speechless, hearing the voice and seeing no one (ἀκούοντες μὲν τῆς φωνῆς μηδένα δὲ θεωροῦντες); in 22:9 they saw the light and did not hear the voice of the one speaking (τὴν δὲ φωνὴν οὐκ ἤκουσαν τοῦ λαλοῦντός μοι); in 26:14 all fell to the ground. The text does not reconcile them, and the analyst does not. The explanation by the case of ἀκούω (genitive in 9:7, accusative in 22:9) is a grammarians' reading outside the text and is not adopted. The tellings are by different speakers to different hearers.
- **What would settle it.** A ruling of the concept council on how differing tellings of one event within one book are recorded.

### R03-140. ἀναστήσας Ἰησοῦν (Acts 13:33): raising from the dead, or raising up

- **Books and records.** Acts Acts.P3.H-02; Acts.13.30a; Acts.P3.reading.03; Acts.P3.ws.10.
- **Positions.** Open. 13:30 and 13:34 speak of raising from the dead, and 13:34 adds ἐκ νεκρῶν as if to mark a second sense; 3:22 and 7:37 use ἀνίστημι of God's raising up a prophet. Both readings fit Ps 2:7 as cited (uses in 2:24, 32; 3:22, 26; 7:37; 13:33, 34; 17:31).
- **What would settle it.** A study of transitive ἀνίστημι in the Lukan writings and the Septuagint by the word analysts.

### R03-141. The wording and text of Acts 20:28

- **Books and records.** Acts Acts.P3.H-03; Acts.20.28b; Acts.P3.ws.11.
- **Positions.** The edition reads τοῦ αἵματος τοῦ ἰδίου; "the blood of his own (Son)" is judged possible, but not settled against "his own blood". The variant κυρίου for θεοῦ bears on the same question and is recorded, not decided. ἴδιος is used substantivally of persons in 4:23 and 24:23.
- **What would settle it.** The textual record of the edition, and a ruling of the concept council on how a disputed text is carried into a concept (R03-A15). **Citation needed:** the papyrus usage of ὁ ἴδιος as a term of endearment (a lexicon such as Moulton-Milligan).

### R03-142. How Acts 15:21 grounds the four abstentions of 15:20

- **Books and records.** Acts Acts.P3.H-04; Acts.15.19a; Acts.P3.reading.08; Acts.P3.struct.14.
- **Positions.** Open. The γάρ ties the abstentions to Moses being read every sabbath in every city (Μωϋσῆς γὰρ ἐκ γενεῶν ἀρχαίων κατὰ πόλιν τοὺς κηρύσσοντας αὐτὸν ἔχει); whether this means that the Gentiles already know these demands, that Jewish neighbours must not be offended, or that the law is in no danger, the text does not say (15:20-21, 28-29; 21:25). Lev 17-18 as the place of the four things is an outside reading (tier 6), held as illumination only.
- **What would settle it.** A reading by the concept council of the decree with Lev 17-18.

### R03-143. "Through the Spirit not to go up" (Acts 21:4), "bound in the Spirit" (20:22), and "the will of the Lord be done" (21:14)

- **Books and records.** Acts Acts.P3.H-05; Acts.21.4a; Acts.P3.reading.05; Acts.20.22a; Acts.21.12a.
- **Positions.** Open. The text says both. The analyst's reading: the Spirit made known what awaited Paul (20:23; 21:11), and the disciples drew from it that he should not go; but 21:4 puts διὰ τοῦ πνεύματος on the telling itself, and the tension is not explained away.
- **What would settle it.** A study of prophecy and its interpretation in Acts by the concept council.

### R03-144. "None of you will see my face again" (Acts 20:25, 38), and the setting of 2 Timothy against the end of Acts

- **Books and records.** Acts Acts.P3.H-06 (Acts.20.25a; Acts.P3.reading.06; 1 Timothy, 2 Timothy, Philippians, Philemon); 2 Timothy 2Tim.P3.H15 (2Tim.4.19a, 2Tim.4.9b; Acts.20.25a; Acts.28.30a; the 2 Timothy authorship record and audit).
- **Positions.**
  1. *Acts:* open. Acts reports Paul's knowing (οἶδα) and does not tell the end. The letters, which the reference places overlapping or after Acts, may imply later travels in the East (1 Tim 1:3; 2 Tim 4:20; Phil 2:24; Phlm 22). No link is made, and no judgement is made whether the expectation was fulfilled.
  2. *2 Timothy:* not settled within the book. 2 Tim 4:13, 20 imply recent travel through Troas, Corinth and Miletus, which Acts does not narrate after Acts 20. Acts 20:25 reports an expectation, not a statement of what happened. No meaning in 2 Timothy depends on the answer.
- **What would settle it.** The concept council, with the analysts of the letters to Timothy and Titus, and the council's decision on the setting of those letters. **Citation needed:** Eusebius, *Church History* 2.22, and 1 Clement 5:7, for the tradition of a release (asked by the 2 Timothy authorship audit; not read).
- **Related.** R03-A05.

### R03-145. Why Stephen sees the Son of Man standing (Acts 7:55-56)

- **Books and records.** Acts Acts.P3.H-08; Acts.7.54a; titles (Son of Man).
- **Positions.** Open. The text gives no reason why he stands (ἑστῶτα) where Ps 110:1 and Acts 2:34 say "sit" (Luke 22:69). Readings that he stands as witness or advocate, or to receive Stephen, are outside readings and are not made part of the meaning.
- **What would settle it.** The concept council, on the exaltation of Jesus.

### R03-146. ἐν ὀλίγῳ (Acts 26:28-29)

- **Books and records.** Acts Acts.P3.H-09; Acts.26.27a; Acts.P3.ws.13.
- **Positions.** "With little (effort or argument)" is judged the better sense, because Paul's answer pairs ἐν ὀλίγῳ with ἐν μεγάλῳ; "in a short time" remains possible. Both are kept in the synopsis.
- **What would settle it.** The word analysts.

### R03-147. Which visit to Jerusalem in Acts is the visit of Gal 2:1-10

- **Books and records.** Acts Acts.P3.H-10 (Acts.15.1a-Acts.15.30a; Acts.11.27a; Acts.12.25a; the Galatians queue). Outside my set, the same matter: Galatians Gal.P3.H009 (Gal 1:18; 2:1; 4:13; Acts 9:26-30; 11:30; 12:25; 15:1-29; 16:6; 18:23; the reference of facts for Galatians; `authorship/Gal.json`).
- **Positions.**
  1. *Acts:* open. The issue and the persons agree best with Acts 15; the count of visits in Gal 1:18-2:1 agrees better with Acts 11:30. No parallel-account link was recorded between Acts 15 and Gal 2 for this reason; the links from Acts to Galatians stand on shared wording only.
  2. *Galatians:* undecided. The text gives intervals but no place or year; the reference of facts records both positions (Hemer AD 49-50; Lightfoot 52-57), and with it the addressees (north or south Galatia) and τὸ πρότερον in 4:13 (the first of two visits, or "formerly"). The conflicts between Gal 1:22 and Acts 26:20, and between Gal 1:17-19 and Acts 9:26-28, are recorded, not harmonised (Acts.9.26a>L0, Acts.15.1a>L0, Acts.26.19a>L3).
- **What would settle it.** A council decision on the correlation, with the Galatians and Acts analysts, which would also narrow the date of Galatians in the reference of facts.
- **Related.** R03-148.

### R03-148. Paul's preaching "throughout all the region of Judea" (Acts 26:20) and "unknown by face to the churches of Judea" (Gal 1:22)

- **Books and records.** Acts Acts.P3.H-11 (Acts.26.19a; Galatians). Galatians Gal.P3.H009 records the same conflict among others (R03-147).
- **Positions.** Open. The two say different things of different times or audiences; the text does not reconcile them, and neither analyst does (Acts 26:20 πᾶσάν τε τὴν χώραν τῆς Ἰουδαίας; 9:28-29; Gal 1:22).
- **What would settle it.** The concept council with the Galatians analyst.

### R03-149. Who watched the gates of Damascus: "the Jews" (Acts 9:23-24) or "the ethnarch of Aretas the king" (2 Cor 11:32)

- **Books and records.** Acts Acts.P3.H-12; Acts.9.23a and its link to 2 Cor 11:32-33 (parallel account).
- **Positions.** The two tell one escape and name different watchers; the text does not reconcile them, and the difference is recorded without harmonising (Acts 9:23-25 παρετηροῦντο δὲ καὶ τὰς πύλας; 2 Cor 11:32-33). The 2 Corinthians analyst holds that this Acts record is a relation of events, not a link (R03-A06).
- **What would settle it.** The concept council.

### R03-150. Timothy's movements (Acts 17:14-15; 18:5) and 1 Thess 3:1-2

- **Books and records.** Acts Acts.P3.H-13; Acts.17.13a, Acts.18.4a; the 1 Thessalonians queue.
- **Positions.** Acts does not tell of Timothy coming to Athens; 1 Thessalonians implies that he did, since Paul sent him from Athens to Thessalonica. The accounts can stand together, but Acts does not say so, and no claim is made beyond the two texts (Acts 17:14-16; 18:5; 1 Thess 3:1-6).
- **What would settle it.** The concept council with the 1 Thessalonians analyst.

### R03-151. ἀπερίτμητοι καρδίαις καὶ τοῖς ὠσίν (Acts 7:51) and Jer 6:10

- **Books and records.** Acts Acts.P3.H-15; Acts.7.51a>L1; the Jeremiah running log.
- **Positions.** 1. *Acts:* it takes up Jer 6:10 LXX: the pair "uncircumcised" and "ears" is Jeremiah's (ἀπερίτμητα τὰ ὦτα αὐτῶν), with Lev 26:41 and Jer 9:25 for the hearts. The link holds in Acts. 2. *The Jeremiah analyst disagrees* (as reported in the Acts record and the Jeremiah running log; the Jeremiah analyst did not hand the matter on).
- **What would settle it.** The link families.

### R03-152. "Restore the kingdom to Israel" (Acts 1:6)

- **Books and records.** Acts Acts.P3.H-17; Acts.1.6a; Acts.P3.reading.01.
- **Positions.** Jesus withholds the time (1:7) and gives the task (1:8); he neither denies nor affirms the restoration. 3:21 (the restoration of all things) and 26:6-7, 28:20 (the hope of Israel) bear on it. Whether he answers it as a true hope with its time withheld, or sets the question aside, is not settled.
- **What would settle it.** The concept council, on the hope of Israel.
- **Related.** R03-057; R03-153.

### R03-153. Whether the turn to the nations at Acts 28:25-28 is final for Israel

- **Books and records.** Acts Acts.P3.H-18; Acts.28.25a, Acts.28.28a; Acts.P3.reading.07; Acts.P3.struct.12.
- **Positions.** The same declaration is made at 13:46 and 18:6, and each time Paul goes again to the synagogue (14:1; 19:8); 28:30 says he welcomed all who came. The ending does not state finality, and the analyst does not read it in.
- **What would settle it.** The concept council, on Israel and the nations.

### R03-154. James's citation of Amos 9:11-12 after the Greek (Acts 15:16-18)

- **Books and records.** Acts Acts.P3.H-19; Acts.15.15a; Acts.P3.reading.04; its link to Amos 9:11-12.
- **Positions.** The citation agrees with the LXX in the point that matters to the argument (ὅπως ἂν ἐκζητήσωσιν οἱ κατάλοιποι τῶν ἀνθρώπων τὸν κύριον), where the Hebrew reads "possess the remnant of Edom". The difference is recorded, and the Greek as the form Acts uses; no judgement is made between the forms of Amos.
- **What would settle it.** The Amos analyst and the link families.

### R03-155. Stephen's citation of Amos 5:25-27 (Acts 7:42-43)

- **Books and records.** Acts Acts.P3.H-20 (Acts.7.42a and its link to Amos 5:25-27). Outside my set, the same passage from the earlier end: Amos H-Amos-09 (Amos.5.25a; Amos.P3.reading.5; Amos.P3.sense.12).
- **Positions.**
  1. *Acts:* the citation differs from the LXX: προσκυνεῖν αὐτοῖς is added; "beyond Babylon" stands for "beyond Damascus" (ἐπέκεινα Βαβυλῶνος); the god's name is Ῥαιφάν, marked as a variant. The reason is not stated by the text; "Babylon" answers the exile that came; no further claim is made.
  2. *Amos:* the Hebrew leaves open whether 5:26 is past (in the wilderness) or future (into exile); Acts reads it as past idolatry in the wilderness, following the Greek. The concept council should not build on either tense for Amos itself.
- **What would settle it.** The Amos analyst (for the changes), and the Acts analyst's record of how Acts reads it (as Amos asks).

### R03-156. "In the last days" (Acts 2:17) where Joel 3:1 LXX reads μετὰ ταῦτα

- **Books and records.** Acts Acts.P3.H-21; Acts.2.17a; Acts.P3.reading.02.
- **Positions.** The edition reads ἐν ταῖς ἐσχάταις ἡμέραις; the analyst takes it as Peter's reading of when Joel's word falls (Isa 2:2). Some manuscripts read μετὰ ταῦτα; the question is recorded.
- **What would settle it.** The textual record of the edition (R03-A15) and the Joel analyst.
- **Related.** Outside my set, Joel H-Joel-11 asks the scope of כָּל־בָּשָׂר (Joel 3:1) for the first hearers and what Acts 2:17, 39 and 10:45 disclose, a different question on the same citation.

### R03-157. The breaking of bread in the ship (Acts 27:35)

- **Books and records.** Acts Acts.P3.H-22; Acts.27.35a.
- **Positions.** The words take, give thanks, break are those of Luke 22:19 and 24:30, and the shared wording is recorded. Those present are mostly not believers, and the text says the meal was for their safety (27:34). The analyst does not call it the Lord's Supper (2:42, 46; 20:7, 11; 27:33-36).
- **What would settle it.** The concept council, on the breaking of bread.

### R03-158. "We have not even heard whether there is a Holy Spirit" (Acts 19:2)

- **Books and records.** Acts Acts.P3.H-24; Acts.19.1a; Acts.P3.ws.22.
- **Positions.** Open. As disciples of John they would know of the Spirit from the Scriptures and from John's word (Luke 3:16); the phrase may mean that they had not heard that the Spirit had been given (compare John 7:39 οὔπω γὰρ ἦν πνεῦμα). The text does not say which (19:2-6; 18:25).
- **What would settle it.** The word analysts, on the elliptic εἰ πνεῦμα ἅγιον ἔστιν.

## 1 Timothy

### R03-159. 1 Tim 5:18: does ἡ γραφή govern the saying in Luke's wording, and does the link bear on the date of Luke?

- **Books and records.** 1 Timothy 1Tim.ho.3 (1Tim.5.17a>L1; Luke.10.3a); 2 Timothy 2Tim.P3.H09 (2Tim.2.11a>P3.L1 to Luke 12:9; 1Tim.5.17a; Luke.10.3a). Outside my set, the same matter: Luke Luke.P3.H-03 (1Tim.5.17a>L1; Luke.10.3a; the reference of facts).
- **The wording.** 1 Tim 5:18 λέγει γὰρ ἡ γραφή· Βοῦν ἀλοῶντα οὐ φιμώσεις, καί· Ἄξιος ὁ ἐργάτης τοῦ μισθοῦ αὐτοῦ. Luke 10:7 ἄξιος γὰρ ὁ ἐργάτης τοῦ μισθοῦ αὐτοῦ. Matt 10:10 has τῆς τροφῆς. No Old Testament text has the second saying.
- **Positions.**
  1. *1 Timothy:* open. The formula is followed by two sayings joined by καί; the grammar allows the formula to govern both, and allows the second to be added as a further ground. Paul joins the law and the Lord's command in 1 Cor 9:9-14 without calling the Lord's word Scripture.
  2. *Luke:* the words agree exactly, and the formula governs both lines; the link is held from 1 Timothy and none is added from Luke. Whether the formula covers the second line is not settled by the Luke analyst.
  3. *2 Timothy:* Luke is probably earlier than 2 Timothy; the link from 2 Timothy to Luke is recorded with the doubt stated. If ἡ γραφή governs both, a written form with Luke's wording was known before 1 Timothy; whether it governs the second saying is not certain.
- **What would settle it.** A concept study of "Scripture" across the New Testament (compare 2 Pet 3:16, R03-021), and the council's decision on 1 Tim 5:18 together with the Luke and 1 Timothy analysts' records; this bears on the direction of 1 Timothy and Luke.

### R03-160. 1 Tim 2:15: who "will be saved", in what sense, and what "the childbearing" is

- **Books and records.** 1 Timothy 1Tim.ho.4; 1Tim.2.11b; 1Tim.2.11b>L4; 1Tim.rd.12; 1Tim.ws.6, ws.25.
- **Positions.** Undecided. The singular verb follows "the woman" of 2:14 (Eve); the plural μείνωσιν widens to women (or to the woman and her children); the article in τῆς τεκνογονίας may be generic or point to a particular birth (Gen 3:16 Greek ἐν λύπαις τέξῃ τέκνα; σῴζω in the letter, 1:15; 2:4; 4:16). An outside reading takes the childbearing as the birth of the promised seed (Gen 3:15).
- **What would settle it.** The concept study of salvation and the word studies of σῴζω and τεκνογονία, with the outside readings cited from sources. **Citation needed:** a source for the outside reading of the promised seed.

### R03-161. αὐθεντέω (1 Tim 2:12)

- **Books and records.** 1 Timothy 1Tim.ho.5; 1Tim.2.11b; 1Tim.ws.2.
- **Positions.** Undecided between "exercise authority over" and "domineer, act on one's own authority against". Wis 12:6 αὐθέντας (perpetrators); 3 Macc 2:29 αὐθεντία (authority, status) (CCAT). The verb's period uses are not in the library.
- **What would settle it.** **Citation needed:** the period uses of the verb (BGU 1208; Philodemus, *Rhetorica*; Ptolemy, *Tetrabiblos* 3.13), downloaded into the library and read.

### R03-162. μιᾶς γυναικὸς ἀνήρ / ἑνὸς ἀνδρὸς γυνή (1 Tim 3:2, 12; 5:9; Titus 1:6)

- **Books and records.** 1 Timothy 1Tim.ho.6 (1Tim.exp.12; 1Tim.3.1b, 1Tim.3.8b, 1Tim.5.9b; Titus 1:6); Titus Titus.handon.8 (in part: the expression μιᾶς γυναικὸς ἀνήρ at 1:6, which it asks the word study to read with 1 Tim 3:2, 12 and 5:9).
- **Positions.** *1 Timothy:* one whose marriage has been to one spouse in faithfulness; whether it excludes remarriage the text does not settle. 5:9, said of a widow, tells against a reference to polygamy only. *Titus:* the expression is recorded with the readings that remain open, none resolved by preference.
- **What would settle it.** The word study of the expression, reading every occurrence. **Citation needed:** period usage of the formula (funerary inscriptions using μόνανδρος / univira).

### R03-163. γυναῖκας at 1 Tim 3:11: women serving as deacons, or wives of deacons

- **Books and records.** 1 Timothy 1Tim.ho.7; 1Tim.3.8b; 1Tim.ws.20.
- **Positions.** Undecided. ὡσαύτως introduces a new group as at 3:8; the verse stands inside the deacons' list and has no possessive. Rom 16:1 calls Phoebe διάκονος of the church at Cenchreae.
- **What would settle it.** The word study of διάκονος and γυνή across the New Testament, and the council.

### R03-164. Whether ἐπίσκοπος and πρεσβύτερος name one office

- **Books and records.** 1 Timothy 1Tim.ho.8; 1Tim.3.1b, 1Tim.5.17a; 1Tim.tit.17, tit.19.
- **Positions.** The letter does not say. It gives the qualifications of "the overseer" (3:2) and speaks of elders who "rule well" (5:17). Titus 1:5-7 uses both of one group; Acts 20:17, 28 calls the Ephesian elders overseers.
- **What would settle it.** A concept study of the leadership of the church across Acts and the letters.

### R03-165. Whether Revelation takes up 1 Tim 6:15 in the double title of the Lamb (Rev 17:14; 19:16), or Deut 10:17 or the Old Greek of Dan 4:37

- **Books and records.** 1 Timothy 1Tim.ho.10; 1Tim.6.11b (former link L5 removed); Rev.17.12a; 1Tim.rd.7.
- **Positions.** Not shown from the 1 Timothy end. Revelation's form (κύριος κυρίων ... βασιλεὺς βασιλέων) is nearer the Old Greek of Dan 4:37 than the participles of 1 Tim 6:15. Revelation is later than 1 Timothy in the reference of facts. (For relations resting on the Old Greek of Daniel, see R03-A12.)
- **What would settle it.** The Revelation analyst's reading of Rev 17:14 and 19:16.

### R03-166. Which text of the Decalogue the vice list of 1 Tim 1:9-10 follows

- **Books and records.** 1 Timothy 1Tim.ho.12; 1Tim.1.8a>L1; 1Tim.rd.10.
- **Positions.** The order of 1 Tim 1:9-10 (murder, sexual sin, theft) agrees with the Hebrew of Exodus and Deuteronomy and with Matt 19:18 and Mark 10:19; it differs from the Greek of Exod 20 and Deut 5 and from Rom 13:9, Luke 18:20 and Jas 2:11, which put adultery first (CCAT Rahlfs Exod 20:13-15; Deut 5:17-19).
- **What would settle it.** The concept study of the law and its commandments, recording the two orders and where each is used.

### R03-167. μάλιστα at 1 Tim 4:10

- **Books and records.** 1 Timothy 1Tim.ho.13; 1Tim.4.6b; 1Tim.ws.5.
- **Positions.** *"Especially"* (the analyst), as at 5:8 and 5:17: God is "Saviour of all men, especially of believers". *"Namely"* (proposed by T. C. Skeat, not read): "of all men, that is, of believers".
- **What would settle it.** The word study of μάλιστα with period usage. **Citation needed:** T. C. Skeat's study of μάλιστα.

### R03-168. The laying on of hands at 1 Tim 5:22: appointment, or the restoration of a penitent

- **Books and records.** 1 Timothy 1Tim.ho.14; 1Tim.5.22a; 1Tim.exp.19.
- **Positions.** Undecided; the context of elders favours appointment (5:17-21; 5:22b sharing others' sins; 4:14 the act at Timothy's commissioning).
- **What would settle it.** The word study of ἐπίθεσις τῶν χειρῶν, and the council.

### R03-169. Hymenaeus and Alexander (1 Tim 1:20; 2 Tim 2:17; 4:14; Acts 19:33)

- **Books and records.** 1 Timothy 1Tim.ho.15 (1Tim.ref.7, ref.8; 1Tim.rd.1); 2 Timothy 2Tim.P3.H10 (2Tim.4.14a; 2Tim.P3.R29; 2Tim.P3.T22; 1Tim.1.18a; Acts.19.32a).
- **Positions.** *1 Timothy:* Hymenaeus probably the same (same writer and addressee; the rare name with the same matter, ἀστοχέω); Alexander open (a common name). *2 Timothy:* the identity of Alexander the coppersmith is not settled; an uncertain identification and no link. The descriptor ὁ χαλκεύς may be given to distinguish him from another Alexander; in 1 Tim 1:20 Alexander is handed over to Satan with Hymenaeus, who is still active in 2 Tim 2:17; Acts 19:33 names an Alexander put forward by the Jews at Ephesus. None of the texts states identity.
- **What would settle it.** The register of referents in the word studies, gathering every occurrence of the names.

### R03-170. 1 Tim 2:14 beside Rom 5:12-19

- **Books and records.** 1 Timothy 1Tim.ho.16; 1Tim.2.11b; 1Tim.rd.11.
- **Positions.** The woman deceived and come into transgression (1 Tim 2:14) and sin entering through one man, the transgression of Adam (Rom 5:12-19), are recorded side by side; each is said for its own purpose. Not harmonised.
- **What would settle it.** The concept study of the transgression of Genesis 3 as later Scripture takes it up (also 2 Cor 11:3).

### R03-171. What "the Spirit says expressly" (1 Tim 4:1) refers to

- **Books and records.** 1 Timothy 1Tim.ho.17; 1Tim.4.1b; 1Tim.rd.34.
- **Positions.** Undecided: a prophetic word in the churches, Paul's own word in the Spirit, a word of Jesus (Mark 13:22), or a word of Scripture. The text names no source (Acts 20:23, 29-30; 1 Tim 1:18; 4:14).
- **What would settle it.** The concept study of prophecy in the church.

## 2 Timothy

### R03-172. τὴν παραθήκην μου (2 Tim 1:12)

- **Books and records.** 2 Timothy 2Tim.P3.H01; 2Tim.1.8b, 2Tim.1.13a, 2Tim.2.1a; 1 Tim 6:20; 2Tim.P3.WS01; 2Tim.P3.I02.
- **Positions.** Open; the analyst leans to (a) without settling it. (a) *The gospel God entrusted to Paul, which God himself guards:* 1:14 τὴν καλὴν παραθήκην φύλαξον and 2:2 ταῦτα παράθου use the same word for the teaching entrusted, and 1 Tim 6:20 likewise. (b) *What Paul entrusted to God, his life and work:* in Lev 5:21, 23 LXX the keeper of a παραθήκη holds what another left with him, and in 1:12 God is the keeper; μου most naturally names the depositor.
- **What would settle it.** A study of παραθήκη and παρατίθημι across the Greek Bible and the writings of the period, with attention to the genitive with the noun.

### R03-173. The referents of ὑπ’ αὐτοῦ and ἐκείνου (2 Tim 2:26)

- **Books and records.** 2 Timothy 2Tim.P3.H02; 2Tim.2.23a; 2Tim.P3.WS20; 2Tim.P3.R17; 2Tim.P3.E18.
- **Positions.** Open between three readings: both the devil; αὐτοῦ the devil and ἐκείνου God; αὐτοῦ the Lord's servant and ἐκείνου God. The nearness of τῆς τοῦ διαβόλου παγίδος supports the devil for αὐτοῦ; the change from αὐτοῦ to ἐκείνου supports a change of referent; ζωγρέω in Luke 5:10, of catching men for life, supports the third.
- **What would settle it.** A study of αὐτός and ἐκεῖνος in the same sentence in Paul and in Greek of the period, and the concept study of captivity to the devil.

### R03-174. The fourth line of the faithful saying (2 Tim 2:13): assurance or warning

- **Books and records.** 2 Timothy 2Tim.P3.H05; 2Tim.2.11a; 2Tim.2.11a>P3.L2 (Rom 3:3); 2Tim.P3.WS10, WS11.
- **Positions.** Open. (a) *Assurance:* Christ remains faithful to his people even when they fail; the line breaks the symmetry of the first three; the verb is ἀπιστέω, not ἀρνέομαι; Rom 3:3. (b) *Warning:* Christ remains true to his word, so the denier will be denied (line 3); ἀρνήσασθαι ἑαυτὸν οὐ δύναται grounds his faithfulness in his own nature and word.
- **What would settle it.** The concept study of the faithfulness of God, reading 2:13 with Rom 3:3-4, Deut 7:9-10 and Num 23:19.

### R03-175. ἀπὸ τούτων (2 Tim 2:21)

- **Books and records.** 2 Timothy 2Tim.P3.H06; 2Tim.2.20a, 2Tim.2.16a, 2Tim.2.19a; 2Tim.P3.WS17; 2Tim.P3.I10.
- **Positions.** Open. The analyst leans to the dishonourable vessels, the persons and their teaching together, because 2:19 commands separation in the words of the Korah account, where the people separate from men and their tents; the nearest antecedent is the vessels εἰς ἀτιμίαν (2:20), and Hymenaeus and Philetus are named in 2:17. The other reading, the profane talk of 2:16 only, leaves the image unapplied to persons.
- **What would settle it.** The concept study of separation from unrighteousness, reading 2:19-21 with Num 16:26-27 and Isa 52:11.
- **Related.** R03-176.

### R03-176. Whether 2 Tim 2:19-21 takes up Isa 52:11

- **Books and records.** 2 Timothy 2Tim.P3.H11; 2Tim.2.19a>P3.O1; Isa.52.11a; 2Tim.P3.WS15.
- **Positions.** An observation, not a link. Isa 52:11 LXX joins ἀπόστητε ἀπόστητε and ἀκαθάρτου μὴ ἅπτεσθε with οἱ φέροντες τὰ σκεύη κυρίου; 2 Tim 2:19-21 joins ἀποστήτω, cleansing and σκεύη. The three together are suggestive, but the second inscription follows the Korah account, and Isaiah's vessels are the Lord's temple vessels, not persons. 2 Cor 6:17 takes up Isa 52:11, which shows that Paul used the verse of separation from unbelievers.
- **What would settle it.** The concept study of separation from unrighteousness.

### R03-177. Γαλατία in 2 Tim 4:10: Galatia in Asia Minor, or Gaul

- **Books and records.** 2 Timothy 2Tim.P3.H13; 2Tim.4.9b; 2Tim.P3.WS36; 2Tim.P3.R21; 2Tim.P3.C10.
- **Positions.** Open; no claim either way.
- **What would settle it.** **Citation needed:** a Greek writer of the period using Γαλατία of Gaul, and a critical apparatus reporting the manuscripts that read Γαλλίαν.

### R03-178. The genitive in ὁ τῆς δικαιοσύνης στέφανος (2 Tim 4:8)

- **Books and records.** 2 Timothy 2Tim.P3.H14; 2Tim.4.6a; 2Tim.P3.WS32; 2Tim.P3.E28; 2Tim.P3.I06.
- **Positions.** Open: the crown that is righteousness, or the crown due to righteousness and given by the righteous judge. The crown completes the athlete's crown of 2:5; the judge is ὁ δίκαιος κριτής; salvation is "not according to our works" (1:9); the crown is given to "all who have loved his appearing".
- **What would settle it.** The concept study of the crown (Jas 1:12; 1 Pet 5:4; Rev 2:10; 1 Cor 9:25), and the word study of στέφανος with the genitive.

## Titus

### R03-179. λαὸς περιούσιος at Deut 26:18: in Rahlfs, absent in Swete

- **Books and records.** Titus Titus.handon.5; Deut.26.16b and the Deuteronomy analyst's notes on λαὸς περιούσιος; Titus.2.11a>N1.
- **Positions.** Rahlfs, the edition named in the specification, has the phrase (γενέσθαι σε αὐτῷ λαὸν περιούσιον καθάπερ εἶπέν σοι ...), so 26:18 is an occurrence; Abbott-Smith also lists Deut 26:18 among the Septuagint occurrences. Pass 2 reported that Swete lacks the word.
- **What would settle it.** The Deuteronomy analyst's reading, and confirmation of Swete's text if Swete is to be cited at all. **Citation needed:** Swete's edition at Deut 26:18, if it is to be cited.
- **Related.** R03-182.

### R03-180. Senses left undecided in Titus

- **Books and records.** Titus Titus.handon.8; word-senses προΐστημι (3:8, 14), πιστός (1:6), καθαρός / πάντα (1:15), λουτρόν (3:5; see R03-070); expressions μιᾶς γυναικὸς ἀνήρ (1:6; see R03-162) and καλῶν ἔργων προΐστασθαι.
- **Positions.** Each is recorded with the readings that remain open and the reasons; none was resolved by preference.
- **What would settle it.** The word studies, reading every occurrence. **Citation needed:** the papyrus usage of προΐστημι with the genitive.

### R03-181. The Cretan prophet and the Greek of the Cretan line (Titus 1:12)

- **Books and records.** Titus Titus.handon.9; Titus.1.12a; Titus.title.16; Titus.ref.CretanProphet.
- **Positions.** Clement of Alexandria (*Stromata* 1.14, tier 4) identifies the prophet as Epimenides; the identification is marked uncertain. The line's first words in Callimachus, *Hymn to Zeus* 8, are reported, not verified in Greek. The library's copy of Stromata 1.14 is the ANF English; its copy of Callimachus (Dodd, 1755) is OCR whose Greek is unreadable.
- **What would settle it.** **Citation needed:** a readable Greek edition of Callimachus' *Hymns*, and the Greek of Clement, *Stromata* 1.14.

### R03-182. "A people for his own possession" (Titus 2:14; 1 Pet 2:9; Mal 3:17)

- **Books and records.** Titus Titus.handon.10 (Titus.2.11a; links to Exod 19:5, Deut 7:6, 14:2, 26:18; 1 Pet 2:9 λαὸς εἰς περιποίησιν; Mal 3:17 Rahlfs ... εἰς περιποίησιν, rendering סְגֻלָּה; concepts.jsonl "God's own people"). Outside my set, the same relation from the earlier end: Malachi Mal.ho.9 (in part: 1 Pet 2:9 εἰς περιποίησιν and Mal 3:17 Rahlfs).
- **Positions.**
  1. *Titus:* the concept runs from Exodus through Deuteronomy to Titus and 1 Peter; how far 1 Pet 2:9 and Mal 3:17 belong to it is for the concept study to judge.
  2. *Malachi:* an observation only. 1 Peter draws openly on Exod 19:6 and Isa 43:20-21; the shared wording is too slight to show that 1 Peter takes up Malachi.
- **What would settle it.** The concept study, with the 1 Peter analyst's judgement of 1 Pet 2:9 (as Malachi asks).
- **Note of the register.** This record names a concept for the concept council's list ("God's own people", in Titus concepts.jsonl). Its inclusion and extent belong to the members who merge the concept records; this register records the matter only.
- **Related.** R03-065; R03-179.

## Revelation

### R03-183. The date of Revelation in the reference of facts

- **Books and records.** Revelation Rev.P3.H01; `facts/order-of-writing.md` (Revelation, no. 66); Rev.P3.links.hold.
- **Positions.** The date AD 81-96 (tradition) is kept as given. No link runs between Revelation and the books that overlap it (Mark, 1-3 John, Jude) that needs a direction, so none was decided on date alone. Irenaeus, *Against Heresies* 5.30.3 (library copy), places the vision at the end of Domitian's reign; Eusebius, *Church History* 3.18.1 (library copy), follows him. The text itself names Patmos (1:9) but no ruler.
- **What would settle it.** A finding in the reference of facts; nothing in the text can settle it. (The fact's signatures are the matter of R03-A01.)
- **Related.** R03-195.

### R03-184. Whether Rev 1:7 takes up Matt 24:30, or both take up Dan 7:13 and Zech 12:10

- **Books and records.** Revelation Rev.P3.H03; Rev.1.7a>L1 (completed); Rev.1.7a>P3-L1 (added, Dan 7:13).
- **Positions.** The link to Matt 24:30 was completed, because κόψονται πᾶσαι αἱ φυλαὶ τῆς γῆς is shared word for word and the same two prophets are joined. Whether Revelation depends on the Gospel saying or on a common tradition is open.
- **What would settle it.** Nothing in the two texts; the matter is recorded, not settled.
- **Related.** R03-A08 (letters and Gospels carrying the words of Jesus).

### R03-185. The kings from the east and the drying of the Euphrates (Rev 16:12)

- **Books and records.** Revelation Rev.P3.H04; Rev.16.12a>L1 (held); Rev.16.12a>L2 (removed).
- **Positions.** The river is dried to prepare the way of the kings from the rising of the sun. The link to Jer 51:36 (Babylon's waters dried; Rahlfs 28:36) is held; Isa 44:27 is removed. Who the kings are is not said.
- **What would settle it.** Nothing further in the text.

### R03-186. The place of Rev 19:11-21:8 in the structure: one sequence after the fall of Babylon, or a new vision that recapitulates

- **Books and records.** Revelation Rev.P3.H05; the structure records Rev.P3.S; synopses of Rev.S3.7, Rev.S3.8.
- **Positions.** The sections follow the matrix (19:11-20:15; 21:1-22:5). The text joins the scenes with καὶ εἶδον, which marks a new sight, not a time order; 20:7-10 has a gathering for war worded as 16:14 and 19:19 (the repeated wording of the gathering at 16:14; 19:19; 20:8).
- **What would settle it.** A reading of the structure across the whole book; no one verse settles it.
- **Related.** R03-189.

### R03-187. Where the third woe is (Rev 11:14)

- **Books and records.** Revelation Rev.P3.H06; Rev.11.14a, Rev.12.10a.
- **Positions.** 11:14 says the third woe is coming soon, and the text never says "the third woe has passed". 12:12 says "woe to the earth and the sea" because the devil has come down. The analyst does not identify the third woe (8:13; 9:12; 11:14; 12:12).
- **What would settle it.** Nothing further in the text.

### R03-188. The 144,000 and the great multitude; the tribes without Dan (Rev 7)

- **Books and records.** Revelation Rev.P3.H07; Rev.7.4a, Rev.7.9a, Rev.14.1b; log step 2, item 10.
- **Positions.** John hears the number and then sees a multitude (7:4, 9), the same move as hearing of the Lion and seeing the Lamb (5:5-6). This is recorded as a parallel, not an identification. Why Dan is absent and Joseph and Manasseh both named is not said (14:1-5).
- **What would settle it.** Nothing further in the text.

### R03-189. The first resurrection and the thousand years (Rev 20:4-6)

- **Books and records.** Revelation Rev.P3.H08; Rev.20.4a; Rev.20.4a>P3-L1 (Dan 7:9, 22).
- **Positions.** The text says that those beheaded who did not worship the beast came to life and reigned with Christ a thousand years, and calls this the first resurrection. Whether ἔζησαν is bodily resurrection or life with Christ before the general resurrection, and how the thousand years relate to the rest of the book, the text does not decide (20:4-6; 2:11; 3:21; Dan 7:22).
- **What would settle it.** A reading of the book's structure (R03-186), and of ἔζησαν against 2:8 and 13:14, where the same verb is used of rising from death.

### R03-190. What the nearness of ἐν τάχει and ἐγγύς covers (Rev 1:1, 3; 22:6, 7, 10, 12, 20)

- **Books and records.** Revelation Rev.P3.H09; Rev.P3.WS02; Rev.P3.E31.
- **Positions.** The words mean soon and near in time, and 22:10 sets them against Daniel's sealing. How much of what the book shows is meant to be near is not said.
- **What would settle it.** Nothing in the text beyond these verses.
- **Related.** R03-101 (the time sayings in the Gospels); outside my set, James H-Jas-20 asks the time of "the coming of the Lord has drawn near" (Jas 5:8-9).

### R03-191. The angels of the seven churches (Rev 1:20)

- **Books and records.** Revelation Rev.P3.H10; Rev.P3.E30; Rev.1.17b.
- **Positions.** The text explains the stars as angels of the churches. Elsewhere in the book ἄγγελος always means a heavenly angel, but the messages speak to the church itself in the second person (1:20; 2:1-3:22).
- **What would settle it.** Nothing further in the text.

### R03-192. The great city of Rev 11:8, and Babylon and any historical city

- **Books and records.** Revelation Rev.P3.H12; Rev.11.7a; Rev.P3.WS06; Rev.17.15a, Rev.17.9a.
- **Positions.** The great city is where their Lord was crucified and is called spiritually Sodom and Egypt (11:8). Babylon is the great city that rules the kings of the earth (17:18) and sits on seven mountains (17:9). The text does not name Rome, and sources that do were not read and are not cited (14:8; 16:19; 17:5, 9, 18; 18:10).
- **What would settle it.** A reading that the text itself supports; no outside source was read for it.

### R03-193. The two witnesses (Rev 11:3-6)

- **Books and records.** Revelation Rev.P3.H13; Rev.11.3a; Rev.P3.C02; Rev.11.3a>P3-L1 (1 Kgs 17:1).
- **Positions.** The text calls them two olive trees and two lampstands (Zech 4:3, 14), and gives them the signs of Elijah and Moses (1 Kgs 17:1; Exod 7:20). It does not name them.
- **What would settle it.** Nothing further in the text.

### R03-194. The grain harvest of Rev 14:14-16: a gathering of the saints, or a judgement like the vintage

- **Books and records.** Revelation Rev.P3.H14; Rev.14.14a, Rev.14.17a.
- **Positions.** The one like a son of man reaps the earth; the angel's vintage goes into the winepress of wrath. The text states the outcome of the vintage only (14:14-20; Joel 4:13).
- **What would settle it.** Nothing further in the text.

### R03-195. The identity of John (Rev 1:1, 4, 9; 22:8-9)

- **Books and records.** Revelation Rev.P3.H15; Rev.1.9a; log step 2, item 11.
- **Positions.** The text calls him John, brother of the churches and fellow servant of the prophets; it does not call him an apostle. Justin, *Dialogue* 81.4 (library copy), calls him "one of the apostles of Christ" (tier 4).
- **What would settle it.** A finding in the reference of facts.
- **Related.** R03-183; R03-118 (John 21 and the "we" of 21:24).

### R03-196. The seven spirits (Rev 1:4; 3:1; 4:5; 5:6)

- **Books and records.** Revelation Rev.P3.H16; Rev.1.4a, Rev.5.6a.
- **Positions.** The seven spirits stand before the throne, are the seven torches, and are the Lamb's seven eyes sent into all the earth (Zech 4:10). Grace comes from them beside God and Christ (1:4). The text does not say more.
- **What would settle it.** Nothing further in the text.

### R03-197. The beast and the number 666 (Rev 13:18)

- **Books and records.** Revelation Rev.P3.H17; Rev.P3.WS09; Rev.13.18a, Rev.17.9a.
- **Positions.** The number is a human number to be counted (13:18; 21:17). The text gives no name. Irenaeus (*Against Heresies* 5.30.3) declined to assert a name.
- **What would settle it.** Nothing in the text; any name would be brought from outside it.

### R03-198. The background of the Lamb (ἀρνίον)

- **Books and records.** Revelation Rev.P3.H18; Rev.P3.WS04; Rev.5.6a.
- **Positions.** ἀρνίον is the word of Rahlfs Jer 11:19, not the ἀμνός of Isa 53:7; the Lamb's blood buys and frees (1:5; 5:9) as at the Passover (Exod 12). The analyst does not choose one background (5:6, 9, 12; 7:14; 13:8).
- **What would settle it.** Nothing further in the text.

---

# Summary of the register

- **Handed-on records of my books:** 300 (1 Thessalonians 13, 2 Thessalonians 11, 2 Peter 16, 1 Corinthians 21, 2 Corinthians 16, Romans 18, Ephesians 19, Philippians 13, Colossians 12, Philemon 13, Matthew 18, John 23, Mark 22, Acts 24, 1 Timothy 17, 2 Timothy 15, Titus 10, Revelation 19). Every record is accounted for in `r03-accounting.jsonl`.
- **Entries:** 21 in Part A (R03-A01 to R03-A21) and 198 in Part B (R03-001 to R03-198): 219 in all.
- **Entries that gather records of more than one book of my set** (counting records gathered in part, listed under `also` in the accounting): R03-A01 to R03-A10, R03-A12 to R03-A18, R03-A20, R03-A21, R03-004, R03-006, R03-011, R03-014, R03-018, R03-021, R03-030, R03-053, R03-070, R03-081, R03-101, R03-102, R03-144, R03-159, R03-162, R03-169.
- **Entries that gather records of books outside my set (same matter):** R03-A01, R03-A02, R03-A03, R03-A06, R03-A08, R03-A09, R03-A11, R03-A14, R03-A16, R03-A18, R03-A19, R03-013, R03-016, R03-018, R03-019, R03-022, R03-029, R03-031, R03-035, R03-036, R03-053, R03-061, R03-076, R03-088, R03-101, R03-107, R03-108, R03-111, R03-114, R03-129, R03-131, R03-138, R03-147, R03-155, R03-159, R03-182.
- **Marked citation needed:** the entries whose "What would settle it" names a source not in the library are marked in place. The register adds no source to the library.
