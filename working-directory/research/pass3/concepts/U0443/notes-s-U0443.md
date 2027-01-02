# Notes of s-U0443: concept study U0443, "Sodom set forth as the measure and example of sin and of overthrow"

Analyst: s-U0443. Date: 2027-01-02. Clone: /home/user/analysts/study-04, branch pass3. Assignment: /home/user/tools/studies/U0443.md. It was checked with diff against U0700.md and is the same apart from the names. The order of studies (line 222) records it as "assigned 2027-01-02, study-04, taken up by s-U0700".

## Why this concept was taken up after U0700

This analyst took up U0443 directly after finishing U0700 (The measure of sins filled before judgement). U0700's reading bore directly on it, for three reasons:
- U0700 read Gen 18:21 «עָשׂוּ כָּלָה» two ways (its D7). It queued that reading on Gen.18.20a with the note "Bears on U0443".
- U0700 read the Amorites of 1 Kgs 21:26 and 2 Kgs 21:11 as a standard against which Judah's sin is measured, in the same way as Sodom is in this entry.
- U0700's record named U0443 under "Concepts that bear on this study".

The assigning agent then assigned U0443 to this analyst. It was studied as a study of its own, from its own entry, its two merged records and every passage that names Sodom, Gomorrah, Admah, Zeboiim or their overthrow. The work of U0700 was used only where this record names it (U0700's D7, and the relation in H8).

Earlier names of this analyst: s-U0921, s-U0471, s-U0106, s-U0484, s-U0512, s-U0533, s-U0801, s-U0744, s-U0700. No fact was signed again under a new name.

## Prayer at the start

I prayed at the start of this study, in secret, that God would give me to read truly what his word says of Sodom's sin and overthrow, to keep open what it leaves open, and to add nothing to it and take nothing from it.

## What was read first

- BRIEF-concept-study.md, pass-3-instructions.md and specification-of-meaning.md.
  - They were read in full today for U0700.
  - `git log` shows that the brief and the instructions last changed at 01:58:11 UTC today (3e7ee0ec), before that reading, and that the specification last changed on 2026-12-28. So the texts read for U0700 are the texts now in force.
  - The brief's "What you hand in" was read again for this study.
  - facts/order-of-writing.json was read for every book used.
- The assignment in full, with its points from the first review. Each point is applied:
  - Every link discussed was looked up in the matrix, in `pass3/links.jsonl` and in `queue.jsonl` with lk.py before it was called held, removed or missing. The output for the 26 matrix passages is saved in /home/user/scratch/study-04/u443/lk.txt. Jer.20.14a was looked up the same way afterwards, and Judg.19.22a in its matrix and links.jsonl; every queue.jsonl was searched for U0443. Deut.29.21a>L0 stands in the matrix, and no Deuteronomy Pass 3 link record names it. This was checked with grep on links.jsonl.
  - INDEX.md and the library were checked before any source was used. These were already held:
    - the SBLGNT apparatus (Jude, 2 Peter, Luke, Matthew, Romans, Revelation);
    - macula-hebrew;
    - CCAT Rahlfs;
    - Charles's Greek Testaments (INDEX line 20);
    - Whiston's Josephus, Antiquities (line 215);
    - Eusebius, Church History 3 (line 244).
    No text of Philo on Sodom is held; the Philo lines of INDEX.md were read. Nothing was downloaded, and no web request was made.
  - Every open matter is recorded with each reading and handed on (H1-H12). This includes H1, where the study's reading inclines to one option.
  - A concept link is queued on every matrix passage of every counted passage that the two merged records do not hold: 25 links. Lam.4.6a and Jude.1.5a are held by the merged records. Jude 8 lies in Jude.1.8b, which Jude.P3.concept.11 does not hold, so a link is queued there.
  - The tests T1-T3 were applied to every counted passage (table below). Three passages meet a test only with a qualification: Deut 32:32, Hos 11:8 and Jer 20:16. This is stated in the record at each place and handed on (H5, H6, H1).
  - Hebrew and Greek are quoted as the edition prints them. heb_fix.py put every Hebrew word into the edition's code-point order. qchk.py found every Hebrew and SBLGNT quotation in plain.md. bchk.py found every Rahlfs quotation in CCAT. Those not found by the checks are:
    - the Testaments, which come from Charles's OCR;
    - the RP and WH readings, which come from the apparatus.
  - Ketiv forms are quoted unpointed and marked. Each Qere was read in the macula-hebrew TSV:
    - Deut 29:22 «וצביים» (Qere וּצְבוֹיִם);
    - Zeph 2:9 «גוי» (Qere גוֹיִי);
    - Ezek 16:47 «עשיתי» (Qere עָשִׂית);
    - Ezek 16:51 «אחותך» (Qere אֲחוֹתַיִךְ) and «עשיתי» (Qere עָשִׂית);
    - Ezek 16:53 «שבית» twice (Qere שְׁבוּת) and «ושבית» (Qere וּשְׁבוּת).
    Omissions are marked "...". SBLGNT sigla are left out.
- The entry U0443 (concept-list.md 161.5, with 217.4.1.9.2 and 224.1.1.4), and the withdrawn U0636 (line 16258).
- d08-decisions.md, Group 7, and notes/2026-12-29-d08.md, item 4 (the Greek of Jude 7 in place of "sexual immorality").
- The merged records and the book records listed in the record's header. The entries of U0440, U0634, U0191, U0294, U0918, U0011 and U0345, which hold or lie near the passages.
- The Apocrypha and Pseudepigrapha branch, read only by `git fetch origin apocrypha-pseudepigrapha` and `git show FETCH_HEAD:site/data/text/Jub.js`. The saved copy in /home/user/scratch/study-04/u700/Jub.js was searched for "Sodom". Nothing was written to that branch.

## How passages were found

By reading, and with locating scripts in /home/user/scratch/study-04/. The scripts locate and print only; they judge nothing.
- u700/hsn.py (WLC by Strong number, macula-hebrew) was run for Sodom, Gomorrah, Admah, Zeboiim and מַהְפֵּכָה. It gave 40 verses, all read:
  - Gen 10:19; 13:10-13; 14 (the war of the kings); 18:16-26; 19:1, 4, 24, 28;
  - Deut 29:22; 32:32;
  - Isa 1:7, 9, 10; 3:9; 13:19;
  - Jer 23:14; 49:18; 50:40;
  - Lam 4:6;
  - Ezek 16:46, 48, 49, 53, 55, 56;
  - Hos 11:8; Amos 4:11; Zeph 2:9.
  Admah occurs at Gen 10:19; 14:2, 8; Deut 29:22 and Hos 11:8 (macula, Strong 0126). Zeboiim occurs at the same five places (Strong 6636).
- u744/grlem.py (SBLGNT lemmas) was run for Σόδομα, Γόμορρα and Λώτ. It gave 12 verses, all read: Matt 10:15; 11:23, 24; Luke 10:12; 17:28, 29, 32; Rom 9:29; 2 Pet 2:6, 7; Jude 7; Rev 11:8.
- The book records were searched for "Sodom" and "סְדֹם" across all books (grep). This found:
  - Judg.P3.CON15 and the link Judg.19.22a>L0;
  - Jonah.P3.L.obs.05;
  - the Deuteronomy, Isaiah, Jeremiah, Lamentations, Ezekiel, Hosea, Luke, Job and Genesis records.
- Found by reading the context and the book records:
  - Jer 20:16 (Jer.P3.L.075), the cities overthrown without the name;
  - Ps 11:6, Ezek 38:22 and Isa 34:9, fire and brimstone without the name;
  - Jonah 3:4;
  - Jude 22-23.
- u744/pv.py prints verses of plain.md. u744/lxx.py prints CCAT Rahlfs; the keys JudgA and JudgB were added to it for this study. pid.py gives the matrix passage id of a verse.
- The outside texts:
  - CCAT Rahlfs Wis 10:6-8, 19:13-17, Sir 16:6-10 and 3 Macc 2:4-7;
  - Jub.js, searched for "Sodom": 13:17-28; 16:5-9; 20:5-6; 22:22; 36:10;
  - Charles's OCR, searched for the Greek forms of the name: T. Levi 14:6; T. Naph 3:4; T. Ash 7:1; T. Benj 9:1;
  - Whiston's Josephus, searched for "Sodomites": Antiquities 1.9-11.

## The tests applied to every counted passage

| P | Passage | Matrix passage(s) | T1 named or plainly meant | T2 set as a standard | T3 applied by the text |
|---|---|---|---|---|---|
| P01 | Deut 29:21-27 | Deut.29.21a | named | כְּמַהְפֵּכַת | Israel's land, seen by the later generation and nations |
| P02 | Deut 32:32 | Deut.32.32a | named | מִגֶּפֶן סְדֹם | "they": the referent is open (D2) |
| P03 | Amos 4:11 | Amos.4.6a | named | כְּמַהְפֵּכַת | Israel |
| P04 | Hos 11:8 | Hos.11.8a | Admah, Zeboiim | כְּ / כִּ | Ephraim: named and refused (D6) |
| P05 | Isa 1:9-10 | Isa.1.4a, Isa.1.10a | named | כִּסְדֹם; the name given | Judah, Jerusalem's rulers |
| P06 | Isa 3:9 | Isa.3.8a | named | כִּסְדֹם | Jerusalem and Judah |
| P07 | Isa 13:19 | Isa.13.19a | named | כְּמַהְפֵּכַת | Babylon |
| P08 | Zeph 2:9 | Zeph.2.8a | named | כִּסְדֹם | Moab, Ammon |
| P09 | Jer 20:16 | Jer.20.14a | plainly meant (הֶעָרִים ... הָפַךְ), not named | כֶּעָרִים | one man |
| P10 | Jer 23:14 | Jer.23.13a | named | כִּסְדֹם | Jerusalem's prophets |
| P11 | Jer 49:18 | Jer.49.17a | named | כְּמַהְפֵּכַת | Edom |
| P12 | Jer 50:40 | Jer.50.39a | named | כְּמַהְפֵּכַת | Babylon |
| P13 | Ezek 16:44-58 | Ezek.16.44a, .47b, .53b | named | the sister; מִן; כַּאֲשֶׁר | Jerusalem |
| P14 | Lam 4:6 | Lam.4.6a (held) | named | מִן | Jerusalem |
| P15 | Luke 10:12 | Luke.10.10a | named | ἀνεκτότερον ... ἤ | the refusing town |
| P16 | Luke 17:28-32 | Luke.17.26b, Luke.17.31a | named | καθὼς ... κατὰ τὰ αὐτά | the day of the Son of Man |
| P17 | Jude 7-8 | Jude.1.5a (held), Jude.1.8b | named | ὡς; δεῖγμα | the intruders (Ὁμοίως) |
| P18 | 2 Pet 2:6-9 | 2Pet.2.4b | named | ὑπόδειγμα | the ungodly to come |
| P19 | Rom 9:29 | Rom.9.27a | named | ὡς | Israel in Paul's day |
| P20 | Matt 10:15 | Matt.10.11a | named | ἀνεκτότερον ... ἤ | the refusing town |
| P21 | Matt 11:23-24 | Matt.11.23a | named | εἰ ... ἔμεινεν ἄν; ἀνεκτότερον ... ἤ | Capernaum |
| P22 | Rev 11:8 | Rev.11.7a | named | the name given | the great city |

Passages that fail a test: Gen 18-19 (T2, T3), Judg 19:22-25 (T1, T2), Jude 23 (T1), Ps 11:6, Ezek 38:22 and Isa 34:9 (T1, T2), Isa 1:7 on its own, Jonah 3:4 (T2), and places named in lists. The record gives each, under "Read and not counted".

Count: 22 passages, in 14 books: Deuteronomy 2, Amos 1, Hosea 1, Isaiah 3, Zephaniah 1, Jeremiah 4, Ezekiel 1, Lamentations 1, Luke 2, Jude 1, 2 Peter 1, Romans 1, Matthew 2, Revelation 1.

## The signing of the reference of facts

Every book used was checked in facts/order-of-writing.json. Genesis, Deuteronomy, Judges, Amos, Hosea, Isaiah, Zephaniah, Jeremiah, Ezekiel, Lamentations, Luke, Romans, Matthew and Revelation have ten signatures. 2 Peter has nine, and this analyst signed it as s-U0744, so it is not signed again. Jude had six, none of them under this analyst's names.

Jude's basis was verified against the texts:
- «Ἰούδας Ἰησοῦ Χριστοῦ δοῦλος, ἀδελφὸς δὲ Ἰακώβου» (Jude 1);
- Jude 17-18;
- «ἀδελφὸς Ἰακώβου καὶ Ἰωσῆτος καὶ Ἰούδα καὶ Σίμωνος» (Mark 6:3);
- Eusebius, Church History 3.19-20 (NPNF, library copy, INDEX line 244): "Hegesippus relates these facts", and "the grandchildren of Jude, who is said to have been the Lord's brother according to the flesh ... were brought to the Emperor Domitian".
Its position (from AD 30, with no upper bound from the tradition) rests on that basis as stated. It was signed as s-U0443 at 07:24 UTC, in its own commit (5e7efe54), pushed before the study's files. With this signature Jude has seven.

## The queue lines (35, in 15 books)

They were built by /home/user/scratch/study-04/u443/q443.py into u443/q443-preview.jsonl, then checked with heb_fix.py, qchk.py and bchk.py. They were appended once by u443/qapp443.py after `git pull`. The diff shows 35 insertions and no deletion, and every queue file parses as JSON lines.
- Concept links (25):
  - Deut.29.21a, Deut.32.32a (deuteronomy);
  - Amos.4.6a (amos);
  - Hos.11.8a (hosea);
  - Isa.1.4a, Isa.1.10a, Isa.3.8a, Isa.13.19a (isaiah);
  - Zeph.2.8a (zephaniah);
  - Jer.20.14a, Jer.23.13a, Jer.49.17a, Jer.50.39a (jeremiah);
  - Ezek.16.44a, Ezek.16.47b, Ezek.16.53b (ezekiel);
  - Luke.10.10a, Luke.17.26b, Luke.17.31a (luke);
  - Jude.1.8b (jude);
  - 2Pet.2.4b (2-peter);
  - Rom.9.27a (romans);
  - Matt.10.11a, Matt.11.23a (matthew);
  - Rev.11.7a (revelation).
- Divergent readings and observations (10):
  - Jude.1.5a (merged record; D1, D10, D11);
  - Lam.4.6a (merged record; D4);
  - Deut.32.32a (D2);
  - Isa.1.4a (D3);
  - Ezek.16.53b (D5);
  - Matt.11.23a (D7);
  - Rev.11.7a (D8);
  - 2Pet.2.4b (D9);
  - Judg.19.22a (D12);
  - Jude.1.22b (Jude 23).
- The handed-on file was written by u443/ho443.py. It was checked in the same way: all 12 lines parse, and no word mixes Hebrew with Greek or Latin letters. One stray Hebrew letter was found in a Greek word of the draft (in «δεῖγμα») and corrected before the file was written.

## Refusals and slips

No tool or permission check refused an action. An earlier check for a trailing newline in each queue file used `xxd`, which is not installed. So it printed false "NO NEWLINE" lines, and the append was run after it. The diff afterwards showed 35 insertions and no changed line, so every file had ended with a newline, and nothing was joined.

## To resume

All files are written. If the work must be resumed:
- read record.md sections 12-13 and this note;
- check `git log` for the commit "s-U0443: concept study U0443";
- if it is not pushed, run `git pull --rebase origin pass3`, keeping both sides of any queue.jsonl conflict (u744/unconf.py), and then `git push origin pass3`.

## Prayer at the close

At the close I prayed, in secret, giving thanks, asking forgiveness for whatever in this record is mistaken, and asking that what is written here serve the right reading of God's word and not stand in its place.

## Dated correction (2027-01-02, by the same analyst, writing as s-U0634)

The list of "earlier names" in these notes is wrong, and it is kept as it was written. `facts/analysts-of-the-concept-studies.md` shows that this analyst (A18) has the identifiers s-U0744, s-U0700, s-U0443 and s-U0634 only. s-U0106, s-U0801, s-U0533 and s-U0512 belong to A06, and s-U0921, s-U0471 and s-U0484 belong to A20. Facts with fewer than ten distinct analysts that this study used were verified and signed as s-U0634 (commit 11883f65); the record's dated correction names them.
