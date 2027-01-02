# Notes of concept analyst s-U0100

Clone study-06, branch pass3. Date: 2027-01-02.

## Prayer at the start

I prayed that the Father's name be hallowed in this study of the confession of sin and of his forgiveness, asked for wisdom and the guidance of the Holy Spirit so that nothing be added to or taken from his word, and asked it in the name of Jesus, with thanksgiving.

## Why this concept, and after which

I took up U0100 after U0394 (Confession of sin, the people's and the fathers', with God declared righteous). In the U0394 handback I named it as the closest related waiting concept, and the coordinator assigned it to me.

The reason is the list's own and the text's. The council set U0394 beneath U0100 (d08, "U0100 and U0394"): U0394 is the exile form of the confession that U0100 holds as such. The U0394 study set apart to U0100 every confession that lacks the fathers, the verdict and the shame: Num 14:40; 21:7; Judg 10:10, 15; 1 Sam 7:6; 12:10; Jer 8:14; 14:7-9; Lam 3:42; Isa 59:12-13; 64:4-6; the individual confessions Lev 5:5; Num 5:7; Ps 32:5; 51; 2 Sam 12:13; and the rite of Lev 16:21. I had those passages read and in hand.

Before starting I pulled review 3, which corrected some of my earlier records (rv3-d02-003 on U0517, rv3-d08-007 on U0394, rv3-d07-003 and rv3-d07-005 to 007 on U0055, and the d08 entry on U0056). I left those corrections in place. Three lessons from them are applied here:
- each passage's ground is stated by the test its own words meet, and no test is given that the wording lacks;
- every test is applied alike to every passage;
- every span is copied from `plain.md` in the edition's own order of marks, not typed and not normalised.

## What I read, and in what order

1. The assignment (`tools/studies/U0100.md`). It is the U0394 assignment with this concept's name and list file (`list/w02-entries.md`), and I read it in full.
2. The entry U0100 (concept-list §242.1, with the pointers §242.1.1 to U0052 and §242.1.2 to U0394), with its three open disagreements.
3. The entries near it: U0603 (broader, agreed), U0052, U0394, U0554, U0605, U0411, U0074, U0432, U0398 and U0161.
4. The decisions that name it: d02 question 40, d08 "U0100 and U0394" and "U0100 and U0515", d05 question 45 (U0315 joined into U0052), with the rules at the head of the decisions of review 1 and review 2, and the review 3 registers on my own studies.
5. The merged records: Ps.P3.CON11 (19 occurrences), Lev.P3.concept.22 (3) and 2Sam.concept.8 (4), with 2Sam.concept.7 and 2Sam.concept.13 beside it.
6. The finished records that speak of U0100: U0052 (H6, the placement left open, favouring an overlap), U0185 and U0409 (Ps 51:12, its H3), and my own U0394.
7. Every passage in context, in `plain.md`, with its block in `matrix.md`: the 94 of record section 2, and the passages set apart in section 1.
8. LXX (Rahlfs, CCAT) at Gen 4:13; Lev 5:5; 16:21; 26:40; Num 5:7; Josh 7:19 (B); 2 Chr 30:22; 2 Esdr 19:2; Ps 31:1, 5; 37:19; 129:4; Job 7:20-21; 14:16-17; Hos 5:15; Dan 9:4, 9, 20 (Theodotion). For usage only: Odes 12 (the Prayer of Manasseh) and Sir 4:26.

## How the passages were found

The scripts in `/home/user/scratch/study-06/` locate words and print text; they judge nothing.
- `s100.py` searched every Old Testament `plain.md` for the hitpael of ידה, the first person of חטא and its companions, and the verbs of forgiveness (סלח, נשא with עון/פשע/חטא, כפר, מחה, כבס, טהר, העביר, כסה, זכר, השליך). It searched every New Testament `plain.md` for ἐξομολογέομαι, ὁμολογέω with ἁμαρτία, ἥμαρτον, ἱλάσκομαι and ἀφίημι with sin.
- A second search found the first-person nouns of sin (עֲוֺנִי, חַטָּאתִי, פְּשָׁעַי, עֲוֺנֹתֵינוּ and the like). It added Ps 31:11, Gen 4:13 and Job 14:16-17.
- Every hit was read in its context.
- `bm.py` gave the blocks, and `lk100.py` looked up the links of every block in `matrix.md`, `pass3/links.jsonl` and `queue.jsonl` (output `lk100.txt`). Each passage's records were looked up in every `concepts.jsonl`, and the concept of each record in the concept-list's Merged records.
- `b100.py` cuts every span from `plain.md` by word index, so that no Hebrew is typed by hand. `render100.py` does the same for the quotations of the prose, and takes qere from Macula Hebrew.

## The tests, and how they were applied

The tests (a) confession, (b) forgiveness and (c) forgiveness in answer to confession are stated in record section 1, with the word lists. They were applied to every passage, and the test column of section 2 gives the test each passage's own words meet.

While checking the tests against every counted row, I found that my first draft gave (c) to six passages whose forgiveness is not in the verbs of (b). They are Lev 5:5-6 (the priest's atonement), Lev 26:40-42 (the covenant remembered), Job 33:26-28 (redemption from the pit), Prov 28:13 (mercy), Jer 3:12-13 (mercy) and Luke 18:13-14 (justification). I corrected them to (a), or to (a, b) for Luke 18, before the record was committed. The rule is now stated in section 1.

Ps 143:2 was a candidate under (a), but it has no word of sin. It was dropped to section 8.

## Checks

- **Quotations against the editions:**
  - `chkq.py` (NFD) found 0 unmatched Hebrew fragments in the record, the handed-on file and the queue lines.
  - `chkx.py` checks without normalisation, byte for byte against `plain.md`, against the order of marks noted in rv3-d07-003. It found 0 in each of them, after six hand-typed fragments in the first draft were replaced by exact cuts.
  - `chkg100.py`, run from the scratch folder, found 0 unmatched Greek fragments. Its corpus is the LXX ranges above plus the New Testament books quoted. It found one LXX omission (τῷ in 2 Chr 30:22), which was corrected.
- **Spans within their blocks:** `spanblk.py` (NFD) and an exact check found 0 outside.
- **Queue lines:** 60 lines, each valid JSON, with 60 insertions and 0 deletions in 25 files.

## Facts

The books of record section 2 are Gen, Exod, Job, Ps, Lev, Num, Deut, Josh, Judg, 1Sam, 2Sam, Prov, Hos, Mic, Isa, Dan, Jer, Lam, 1Kgs, 1Chr, 2Chr, Jas, Luke, 1John, Rom, Matt, Mark and Acts, with the canon fact. I counted distinct analysts through `analysts-of-the-concept-studies.md`, where A07 includes s-U0100.
- Job and 1John had nine distinct analysts, without A07. I verified both independently from the library:
  - Job: Bava Batra 14b (Sefaria), "Moses wrote his own book ... and the book of Job"; the book itself names no author.
  - 1 John: Irenaeus, Against Heresies 3.3.4 (New Advent), John at Ephesus "until the times of Trajan"; Eusebius, Church History 3.39.16, Papias' use of the first epistle of John; the letter itself names no author.
  I signed both (11:14 UTC), pulling first and pushing at once.
- Every other fact has ten or more distinct analysts. A07 has signed Exod, Lev, Num, Deut, Josh, Judg, 2Sam, Hos, Mic, Jer, 1Kgs, 2Chr and the canon fact. No other signature was added.

## Changes queued

60 lines in 25 books, phase "concept study U0100":
- 55 concept lines (record section 9);
- 5 reading lines (Gen.4.13a, Job.7.17a, Job.14.13a, Hos.5.13a, 2Chr.30.21a).

## Handed on

H01-H13 in `handed-on.jsonl`: the Books (H01), U0052's placement (H02), the bounds B1 and B2 (H03, H04), the contrast (H05, for jim), the Includes-named failures (H06, for jim), the readings D01-D05 (H07-H11), the bound of forgiveness without confession (H12), and the entry's first open disagreement (H13).

## The closely related waiting concept

U0554 (The forgiveness of sins, ἄφεσις ἁμαρτιῶν), item 96, rank 1, waiting. This study sets apart to it the New Testament forgiveness through Christ's blood and by Jesus' word (H12), and links to U0100 the passages that overlap with it: Matt 6:12, Luke 11:4 and Mark 1:5. The bound of H12 and these overlaps bear directly on its study. U0432 (item 182) is related too, at 1 Kgs 8, but less closely.

## Prayer at the close

I gave thanks to the Father for his word on the confession of sin and his forgiveness, asked that what was recorded be kept from error and corrected where it errs, and prayed in the name of Jesus.
