# Notes of s-U0583: concept study of U0583, the temple of God and the spiritual house

Analyst: s-U0583 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-07, branch pass3. Begun 2027-01-02. Assigned as item 21 of the first group in the order of studies.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and his will be done in it, that he give me wisdom in faith to read his word as its authors meant it, guided by his Spirit, adding nothing to it and altering nothing in it, that he forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## State of the work (kept so the study can be resumed exactly)

**Stage 1, the reference of facts.** I read order-of-writing.json and .md. The facts I use with fewer than ten signatures were 1Pet, 1Cor, 2Cor, Eph, John, 1Tim, 2Tim and Rev. I verified each against its basis text in plain.md and, where it rests on tradition, against the library copies: Jerome, De viris illustribus 1 and 5 (newadvent 2708); Eusebius, Church History 2.22 (newadvent 250102); Irenaeus, Against Heresies 3.1.1, 3.3.4, 5.30.3 (newadvent 0103301, 0103303, 0103530); and Acts 18:11-12; 19:1, 10; 20:1-2; 28:30. The Gallio inscription, on which the years of 1 and 2 Corinthians rest, is not in the library; the relative order of Acts holds by the text. After pulling, John and Rev already had ten signatures, so I signed the other six: {"date":"2027-01-02","time":"03:58","analyst":"s-U0583"}. Committed and pushed in 493186f1.

**Stage 2, the reading.**
- I read the entry (concept list 20.5, and 48.5), its four merged records (1Pet.P3.concept.11; 1Cor.P3.CON06; 2Cor.CO13; Eph.P3.C015), the neighbouring units (U0039, U0128, U0622, U0708, U0569, U0104, U0357, U0691, U0827, U0923, U0687), the U0039 record and notes, and the matters H-1Pet-03, H-1Pet-06 and 2Thess H-04.
- I read every passage in SBLGNT or WLC, with the LXX (CCAT Rahlfs) for every Old Testament passage that the New Testament quotes.
- Further passages were found by reading the books where the concept's words occur. A script located occurrences only, of: ναός, οἶκος θεοῦ, οἰκοδομ-, θεμέλ-, κατοικητήριον, οἰκέω/ἐνοικέω/κατοικέω ἐν, μονή, στῦλος, ἱεράτευμα/ἱερεῖς, σκηνή/σκηνόω; Hebrew בַּיִת with YHWH's suffix, קֹדֶשׁ with suffix of a people, מַמְלֶכֶת כֹּהֲנִים. Each hit was read in context and judged by reading.
- Result: 26 passages (7 OT, 19 NT), in the order of the reference. Read and not counted: about forty places, listed in record section 12, among them Rev 1:6; 5:10; 20:6; 7:15; 11:1-2; 2 Thess 2:4; Gal 2:9; Isa 56:5-7; 57:15; 61:6; 66:1-2; Hos 8:1; Jer 12:7; Ezek 11:16; John 2:19-22; Matt 16:18; Acts 7:48; 15:16; 2 Cor 5:1; 2 Tim 2:19-21; 1 John 4:12-16; Jas 4:5.
- Same-period writings read for usage only (record section 10): 2 Macc 5:19; 14:35; Wis 9:8; Tob 13:11, 17; 14:5 (CCAT); 1 Enoch 90:28-29 (branch apocrypha-pseudepigrapha, git fetch and git show FETCH_HEAD:site/data/text/1En.js, English only); Philo, Legum Allegoriae 3 (library, First1KGreek); Josephus, Jewish War 5.193-194; 6.124-126 (library, Gutenberg 2850, English only). Qumran 1QS 8 is not in the library: marked citation needed. Nothing was fetched from the web.
- The SBLGNT apparatus in the library (LogosBible sblgntapp) was read for 1 Pet 2:5; 1 Cor 3:16; 2 Cor 6:16; Eph 2:21; Heb 3:6; Rev 13:6.

**Stage 3, the matrix.** I printed the matrix links of each passage (ml.py) and the pass3 links.jsonl records of 1 Peter, and tested them against the wording. The links that hold are listed in record section 11. Two within-book links of Ephesians are missing (4:16 to 2:21; 3:17 to 2:20, 22) and are queued as probable. The pair 1Pet.2.4a>L0 / Eph.2.19a>L3 joins the same spans in both directions; it is already handed on (H-1Pet-03) and was not queued again.

**Stage 4, writing.**
- record.md in 13 sections.
- handed-on.jsonl with U0583.H1 to H7: H1 the extent of the entry (New Testament places outside the four books); H2 the Old Testament places (Ps 114:2 and the passages taken up); H3 Eph 4:29; H4 the temple of God in 2 Thess 2:4 and Rev 11:1-2; H5 the priesthood and U0128, U0923; H6 overlaps with U0622, U0891, U0708; H7 John 14:23 with U0039.
- The queue: 26 lines, phase "concept study U0583": 2 link changes (ephesians) and 24 concept-link lines, one per passage id not carried by a merged record. By book: exodus 1, psalms 1, leviticus 1, numbers 1, isaiah 1, ezekiel 2, hebrews 2, 1-corinthians 3, romans 1, ephesians 2, john 3, 1-timothy 1, 2-timothy 1, revelation 6. Every span was checked against the book's plain.md (apparatus signs removed, NFC) before writing; every line parses as JSON; the queue files were only appended to.
- The Greek and Hebrew quotations in record.md were checked against plain.md (chk583.py); those that did not match are LXX, same-period writings, variant readings or lemma forms, each checked by hand against its source.

**Decisions of method recorded here**
- The Old Testament passages are counted only where a later text quotes or takes them up as the ground of this concept, or (Ps 114:2) where the text itself names a people as YHWH's קֹדֶשׁ. U0039 holds the dwelling in the sanctuary; this unit does not repeat its passages.
- The stone texts (Isa 28:16; Ps 118:22; Isa 8:14) are read as the foundation of the house and left to U0104 and U0357; Isa 28:16 is not counted, because the entry excludes the stone and the take-up names the stone, not the house.
- Revelation's "kingdom, priests" (1:6; 5:10; 20:6) are not counted: Revelation joins the title to the reign and names no house with it. This is stated as H5.
- Described passages (Rom 8:9-11; 2 Tim 1:14; 1 Cor 14:25; John 14) are counted because they use the verbs of indwelling that the named passages use; each overlap is stated, and the question is handed on (H1, H6, H7).

**Scripts** (in /home/user/scratch/study-07/, outside the repository; they locate, print and check only): v.py, find.py, lxx.py, ml.py (extended with more books), q583.py (builds and appends the queue lines), ho583.py (writes handed-on.jsonl), chk583.py (checks quoted spans).

**No refusal** by a tool or a permission check was met.

**Closely related waiting concept**: U0569 (The temple: God's house and house of prayer, judged, and the temple not made with hands), item 190 of the order, rank 2. This reading has read John 2:16-22; Matt 12:6; 26:61; Mark 14:58; 15:29; Acts 7:44-50; 17:24; 2 Cor 5:1 and the decision of d09 sections 22-23 on the house of God; those passages are its own. U0128 (item 22) is also near, at 1 Pet 2:9 and Exod 19:6.

State: finished 2027-01-02.

## Prayer at the close

I gave thanks to the Father for his word and for the work given to finish, asked him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve his people, in the name of Jesus.
