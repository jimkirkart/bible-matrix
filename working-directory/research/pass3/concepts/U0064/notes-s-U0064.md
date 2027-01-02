# Notes of s-U0064: concept study U0064, Holiness: the holiness of YHWH, the Holy One, and "Holy to YHWH"

Analyst: s-U0064 (Claude Opus 5.5). Date: 2027-01-02. Clone: /home/user/analysts/study-11, branch pass3. Scratch (outside the repository): /home/user/scratch/study-11/ and its folder u64/.

## Why U0064 was taken up after U0280

This analyst finished U0280 ("God and not man, the Holy One in your midst", Hos 11:9) as s-U0280 and, in its final message, named U0064 as the concept still waiting on which that reading bears directly: the concept list places U0280 beneath U0064 on the judgement of one member only (g04.28), and U0064 keeps that relation open among its open disagreements; the U0280 record handed the relation on as its H1, with the reading "related but distinct". The coordinator then assigned U0064 to this analyst in clone study-11, to be studied as a study of its own. This study starts from the entry of U0064 and its eight merged records, not from the U0280 record; where it uses the reading done for U0280 (Isa 10:17; 12:6; 31:1; 33:14; 57:15; Hab 1:12; Josh 24:19; 1 Sam 6:20; Hos 11:9; 12:1) each passage was read again here for this concept.

## Prayer at the start

I prayed at the start of the study that God's name be hallowed in it, for wisdom asked in faith to read what Scripture says of his holiness as its authors meant it, that the work be guided by the Holy Spirit and done with reverence and without error or any change to his word, asking in the name of Jesus and with thanksgiving.

## What was read first

1. The assignment (/home/user/tools/studies/U0064.md) in full, with its section "Points from the first review of the concept studies"; the brief, the Pass 3 instructions, the specification of meaning and the reference of facts had been read in full for U0280 the same day and were read again where they bear on the hand-in (the brief's method and "What you hand in").
2. The entry U0064 at 28 of the concept list (line 2824), with its Contains field (U0053, U0128, U0065, U0069, U0070, U0489, U0061, U0107, U0273, U0280) and its nine open disagreements.
3. The eight merged records: Exod.P3.CON15, Josh.P3.concept.24, 1Sam.concept.20, 2Sam.concept.5, Isa.P3.CON01, Hab.P3.concept.22, Zech.P3.concept.26, Ezra.concept.11 (each book's pass3/concepts.jsonl).
4. The finished records of the related concepts: U0053 (profaning and sanctifying the holy name, its bounds and its 49 passages), U0162 (a jealous God, a consuming fire), U0039 (YHWH dwelling in the midst), U0280 (this analyst's own). The order of studies: U0128, U0070 (rank 1) and U0065 (rank 2) still waiting; U0069 (9), U0107 (16), U0387 (58) and U0489 (83) waiting at rank 1, and U0061 (155) and U0273 (163) waiting at rank 2 (corrected: an earlier line of these notes said wrongly that they were not in the order).

## How the passages were found

- Locating scripts (in /home/user/scratch/study-11/u64/, outside the repository; they locate and print, and judge nothing):
  - `rx.py`: a regular expression over the unpointed text of the macula-hebrew table (library), used to list every verse with the root קדשׁ (the lemmas קָדוֹשׁ, קֹדֶשׁ, קָדַשׁ, מִקְדָּשׁ) and the verses where «קָדוֹשׁ» or «קֹדֶשׁ» stands within a few words of a name of God; `qadosh.txt` holds the 106 Old Testament verses with the lemma קָדוֹשׁ.
  - `rxp.py`: the same over each book's plain.md; `sp.py`: prints a verse with word numbers.
  - `../lem.py`: the SBLGNT lemmas ἅγιος, ἁγιάζω, ἁγιασμός, ἁγιότης, ἁγιωσύνη, ὅσιος.
  - `pids.py`: resolves a reference to the matrix passage ids; `linkdump.py`: prints, for the ids, the matrix links, the latest Pass 3 link records (pass3/links.jsonl) and the lines of both queues (queue.jsonl and pass3/queue.jsonl). Every "later Scripture and links" statement in section 2 was written from this print, not from the matrix alone.
- Every verse located was read in its context, in the order of writing, and counted or set in section 2a by reading.
- Record assembly: section 2 was drafted in parts (parts/p2a-p2f.md) and assembled by `assemble.py`, which only renumbers the entries and replaces cross-reference placeholders. `../u280/fixquotes.py` (Hebrew) and `grk.py` (Greek) check every quoted span against the edition and replace Hebrew spans with the edition's code points; the Qere forms (from macula-hebrew), the Aramaic of the Targum, and the LXX, Sirach and 1 Clement quotations were checked against their own files.

## The tests applied

The tests T1 (holiness predicated of YHWH), T2 (holiness set on a person, time, place or thing and derived in the same passage from YHWH) and T3 (the limit of the narrower units) are stated in section 1 of the record. Each of the 206 counted entries names the test it meets after its basis. Tally: T1 78 entries; T2 117; T1 and T2 8; T1 on one reading 1 (Hos 12:1); T1 "described" 1 (Isa 33:14); T1 "shown" 1 (2 Sam 6:2-11). After drafting, every entry was read again against the tests. The three that do not meet them as stated (2 Sam 6:2-11 and Isa 33:14, which name no holiness, and Hos 12:1, on one reading) are recorded in section 1 and handed on (H06), with 2 Sam 15:25-26, held by 2Sam.concept.5 and not counted. The first draft of section 1 named Isa 33:14 as an example of a passage whose context names the holiness; on reading it again that was not so, and the test was restated and the passage recorded as failing.

## Decisions made in the work

- Both kinds of holiness are counted, each by its own test, so that the one-or-two question (H01) is not decided by what is counted.
- ὅσιος (Rev 15:4; 16:5; Heb 7:26; Acts 2:27; 13:35) is left at the boundary (D11).
- Lev 27:9-33 is one entry; lines are queued on Lev.27.14a, 27.28a and 27.30a, where "holy to YHWH" stands. Isa 41:14 and 41:16 are two entries on one passage (one line). No line on Lev.10.1a and Num.16.1a.
- 1 Sam 7:1 stands in 1Sam.6.19b, held by 1Sam.concept.20: a span addition is queued, not a new link.
- John 12:41 → Isa 6:1 already stands (John.12.37a>P3-L2, added in Pass 3), so no link is proposed; the passage is not counted, for it does not name holiness.
- Matt 23:19 → Exod 29:37: no link stands anywhere; proposed to the Matthew analyst without a judgement of demonstration.
- Queue lines: 181 in 41 books (180 concept-link lines, one proposed link). Before queuing, every queue (queue.jsonl and pass3/queue.jsonl) was searched for U0064: no line named it.

## Sources downloaded

- Targum Jonathan on Isaiah 6 (Sefaria API), downloaded straight into the library at sources/www.sefaria.org/api/texts/Targum_Jonathan_on_Isaiah.6/index.json, entered in INDEX.md and read back after ten seconds. No request was refused.

## The reference of facts

- Verified and signed (s-U0064): Joel (Joel 1:1; Seder Olam Rabbah 20, read in the library: «יואל ונחום וחבקוק נתנבאו בימי מנשה»), Habakkuk (Hab 1:1; 3:1; the same place in Seder Olam), Malachi (Mal 1:1; Targum Jonathan on Malachi 1:1, read in the library: «דְיִתְקְרֵי שְׁמֵיהּ עֶזְרָא סַפְרָא»), 1 John (1 John 1:1-4; Irenaeus, Against Heresies 3.3.4, John at Ephesus "until the times of Trajan", and 3.16.5, 8, the Epistle quoted as John's, both in the library; 2.22.5 is not held and was not read), 1 Timothy (1 Tim 1:1, 3; Jerome, De viris illustribus 5, in the library: Paul "dismissed by Nero" and beheaded "in the fourteenth year of Nero").
- Not signed: Job and 2 Peter (signed by this analyst as s-U0280); 1 and 2 Thessalonians, whose years rest on the Gallio inscription, which no source held gives (the Scripture of their bases was not in doubt, but the years could not be verified); Ezra and Ephesians (ten signatures or more). The headings of section 2 use the reference as it stands.
- A slip: the signing commit rewrote the file without its final newline, which the file had. A following commit restored it; nothing else in the file was changed.

## Prayer at the close

I prayed at the close of the study, with thanksgiving, that what has been recorded of God's holiness be true to his word and that any error in it be found and corrected, that his name be hallowed in the work and in those who read it, in the name of Jesus.
