# Notes of s-U0273: concept study of U0273, Zion holy, YHWH's holy mountain

Analyst: s-U0273 (concept analyst, Pass 3, phase 4; analyst A08 in `facts/analysts-of-the-concept-studies.md`, where my earlier identifiers are s-U0157, s-U0156, s-U0627, s-U0628, s-U0639, s-U0541, s-U0476, s-U0458 and s-U0040). Clone: /home/user/analysts/study-09, branch pass3. Begun and finished 2027-01-02. Status: finished.

## Why this concept was taken up

I took up U0273 directly after finishing U0040 (Zion and the place YHWH chose for his name). U0273 stands beneath U0040 in the list [agreed; decided narrower by the standing council, d05, question 9]. In the U0040 study I read every "holy mountain" and "holy city" passage and counted Obad 11-17, Joel 2:1-11 and Joel 4:18-21 apart under U0273 by d01 rule 5, and I linked the other "my holy mountain" passages to U0040, handing on whether U0273 is read by its limit or by its name (U0040.H10). U0273 stood waiting at rank 2 (order of studies, item 163). I recommended it in my report on U0040, and the agent that assigns the work assigned it to me (study-09, s-U0273). It is a study of its own, from its own entry (concept list 42.7, with the cross-references 20.3 beneath U0039 and 28.8 beneath U0064), its two merged records and its open disagreements; every passage is read again for this concept, and nothing from the U0040 record is carried over unread. U0040.H10 stays with the council and is not closed here: this study applies the entry as it stands and hands its bound on.

## Prayer at the start

I prayed that God's name be hallowed in this study of his holy mountain, that his kingdom come and his will be done in the work, that he give me wisdom in faith, guide the reading by his Spirit so that it brings no error into his word and alters nothing in it, forgive my errors and deliver me from evil, asking in the name of Jesus, with thanksgiving.

## Read for this study (the reading stage)

- The assignment `/home/user/tools/studies/U0273.md` in full, with the points of the first and second reviews (a concept link for every counted passage not held, with the two exceptions for a contained concept and an open reading; links beyond the Books; a passage within an account or a retelling counted for its own words; a later text counted for its own words).
- The rules at the head of the council's decisions: review 1, d01 rules 1-6, d04 R1-R8, d07 R1-R5, d10 rules 1-11; review 2, d02 rules 1-9, d05 rules 1-7, d08 rules 1-7, d11 S1-S9.
- The brief (BRIEF-concept-study.md), the Pass 3 instructions (phase 4, "The order of the concept studies", "Review of the concept studies") and the specification of meaning: read in full earlier today for U0040; I checked that none has been changed since (no commit to `instructions/pass3/` or to `facts/order-of-writing.md` since then).
- The reference of facts, `order-of-writing.md` and `.json`, and `facts/analysts-of-the-concept-studies.md`.
- The entry: concept list 42.7 (U0273) in full; 20.3 and 28.8 (the cross-references); the places where other entries name it: 20 (U0039, Contains, disputed), 28 (U0064, Contains, disputed, with its open disagreement), 42 (U0040, Contains, agreed, with g01-041 and d05 section 9), 42.x U0430 (adjacent, d05 question 10), and g04.55 (the Joel record's containment).
- The two merged records: Obad.P3.CON07 (g03-zion) and Joel.P3.concept.16 (g04.44.3), with their neighbours Obad.P3.CON06, CON09; Joel.P3.concept.9, 11, 15; Joel.P3.reading.13; H-Joel-04; Obad.P3.RD05.
- The records of the studies that name U0273: U0040 (H10), U0039 (H3), U0064 (section 2a item 1, H08, H12).
- The order of studies (`council/order/order-of-studies.md`, item 163).

## Stages and commits

1. Reading: commit 2c11431e ("s-U0273: reading stage; notes begun").
2. Locating and judging: scripts in /home/user/scratch/study-09 (u040_loc.py with the patterns named in the record's header, output in u273_ot1.txt (130 verses), u273_ot2.txt (28 with the second set) and u273_nt1.txt (19); u273_apoc.py for the saved copies of the Apocrypha branch files in u273_apoc/; lxx.py for Rahlfs and the Psalms of Solomon; u040_span.py prints the exact words of a typed phrase; u273_exact.py checks every «» span of a file for an exact pointed occurrence in plain.md, since checkquotes.py compares consonants only). Every located verse was read in its context.
3. Record: commit 0bbeec8d ("s-U0273: concept study U0273 record ..."). Every Hebrew and New Testament span was checked exactly; the spans not in the corpus are the three Qere forms named in section 9 and the Greek of Rahlfs, the Psalms of Solomon and the Apocrypha, copied from the printed texts.
4. Queue and handed-on: commit 074ec32d ("s-U0273: queue (3 concept links), handed-on H1-H10"). The diff was checked append-only (3 lines added, none deleted), and every line of the three queue files and of handed-on.jsonl parses as JSON.
5. Notes closed: this commit.

## Judgements to resume from

- Tests T1 (profaned) and T2 (made holy), drawn from the Description and the decided limit (d05, question 9), as in record section 1. T2 admits a passage that makes, declares or calls Zion, Jerusalem or YHWH's mountain holy in his restoring, with or without the strangers' exclusion stated (Obad 17 has none in its own verse).
- Links outside the Books (Isa 52:1; Jer 31:40; Zech 8:3) stand because each passage meets the Description in its own words; the Books are handed on (H8).
- Held at the boundary, with no link: the bare epithets (C1, H1, with U0040.H10 left open); the sanctuary entered by the nations and the holy city laid waste (C2, H2); the exclusion of the unclean and Israel's own defilement, and the new Jerusalem (C3, H3); and the open readings (C4, H5-H7). Obad 16 is counted with its reading open (H4), because the merged record holds it.
- Judgements changed during the reading, before the record was written: Rev 21:27 was first to be linked under T2 and is held (H3), because the excluded there are the unclean and liars, not strangers, while the nations walk in the city's light (21:24), the same bound as Ezek 43:7 and Zeph 3:11; Isa 64:9 was first to be counted under T1 and is held with Dan 9:16 (H2), because the two are alike (the holy city desolate in a prayer with the sanctuary trampled or desolate) and their place turns on the same bound; Jer 31:23 is held with the epithets (C1) and set beside Zech 8:3 for the council, because 31:23 addresses the mountain as holy in the renewed blessing while Zech 8:3 calls it holy (the study's reason for the difference is in record section 2, part C1).
- Obad 21 and Joel 4:20 are counted with their prophecies (d05 rule 2), not dropped (d08 rule 6(a)); recommended for jim (H9).

## Counts

- Part A: 10 passages on 10 ids: 6 held by the merged records (Obad.1.10a, Obad.1.15a, Obad.1.17b; Joel.2.1b, Joel.4.15b, Joel.4.18b), 3 with a concept link queued (Isa.52.1a, Jer.31.38a, Zech.8.1a), 1 counted with its prophecy with no link (Obad.1.19a).
- Part B: none.
- Part C: 52 passage ids held at the boundary (24 in C1, 16 in C2, 7 more in C3, 5 in C4).
- Queue: 3 lines in 3 books (isaiah, jeremiah, zechariah). Handed on: 10 (H1-H10), two of them for jim (H8, H9).

## Facts

The positions used are listed in the record's header. Every book whose position is used has ten or more signatures except Obadiah (4), which I signed earlier today as s-U0040 and do not sign again, as the reference of facts directs. Nahum (7) and 2 Peter (9) have fewer than ten, but no position of theirs is used here (Nah 2:1 and 2 Pet 1:18 are only in section 12), so I did not sign them.

## Refusals

No tool or permission check refused an action in this study.

## What may be taken up next

U0430 (Living waters going out from YHWH's house and from Jerusalem; rank 1, waiting) is the closest waiting concept. The entry names it as adjacent to U0273 (d05, question 10), its Joel passage stands in the same passage id as Joel 4:20-21 (Joel.4.18b), and this study has read its boundary. U0444 (The defiled sanctuary and land; rank 2, waiting) bears directly on U0273.H2, the sanctuary entered by the nations.

## Prayer at the close

I thanked God for his word and for the work of this day, and prayed that his name be hallowed in it, that what is written here bring no error into the reading of his word, that he forgive what I have done amiss in it, and that his kingdom come and his will be done, in the name of Jesus.
