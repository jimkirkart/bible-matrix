# Notes of s-U0634 (concept study U0634: Judgment written of beforehand)

Analyst A18 (identifiers s-U0744, s-U0700, s-U0443, s-U0634, as `facts/analysts-of-the-concept-studies.md` lists them). Clone study-04, branch pass3. Date 2027-01-02.

## Prayer at the start

I prayed for a faithful and humble reading of the words of judgement written beforehand, and for honesty to leave open what the text leaves open.

## Why U0634 was taken up after U0443

U0634 was taken up after U0443 because U0443 (Sodom set forth as the measure and example of sin and of overthrow) is one of the four units U0634 contains (g08.E53), with U0063, U0635 and U0620. The U0443 study had just read Jude 5-8 and 2 Pet 2:4-9 with their examples, their construal and the outside lists of examples, and that reading bears directly on U0634. The U0443 record named U0634 for that reason, and the coordinator assigned it to this clone.

## Corrections made at the start of this study

- Before this study, this analyst had wrongly taken s-U0921, s-U0471, s-U0106, s-U0484, s-U0512, s-U0533 and s-U0801 as its own earlier identifiers. `facts/analysts-of-the-concept-studies.md` shows that s-U0106, s-U0801, s-U0533 and s-U0512 belong to A06, and s-U0921, s-U0471 and s-U0484 to A20.
- As a result, U0700 left 1 Thessalonians unsigned, and U0443 counted signatures and not analysts. This was corrected:
  - commit 11883f65: the facts of Amos, Hosea, Lamentations, 1 Thessalonians, Romans, Matthew and Revelation verified and signed as s-U0634 (bases in the commit message);
  - commit fb7f0bd8: dated corrections appended to U0700/record.md, U0700/notes-s-U0700.md, U0443/record.md and U0443/notes-s-U0443.md. Nothing already written was changed.
- The U0443 queue lines quote the Greek New Testament without the SBLGNT variation marks. The new point of the review asks that the marks be kept. Those lines are not changed here (append only); this study keeps the marks.

## Instructions read in full for this study

- `instructions/pass3/BRIEF-concept-study.md`, `instructions/pass3/pass-3-instructions.md` (phase 4, the order of the studies, the review) and `instructions/pass3/specification-of-meaning.md`. The brief and the instructions last changed 2027-01-02 01:58 (3e7ee0ec).
- `facts/order-of-writing.md` (the rule, the ranges, the order, and the entries of the books used) and `facts/order-of-writing.json`.
- `/home/user/tools/studies/U0634.md`, with the source hierarchy and the points from the reviews.
- The entry at 217.4.1.9 of `research/pass3/council/concept-list.md`, and the entries of U0612, U0620, U0635, U0637, U0116, U0117, U0285, U0286, U0355, U0559, U0611 and U0710-U0711.

## Signatures in the reference of facts

Counted by analyst (script sigcount.py, which counts only):
- Signed in this study, after verifying the basis (commit 85f47bf6, signed 08:18 UTC; pulled before and pushed at once):
  - Joshua: Josh 24:26, 29-31; 6:25; 15:63 with 2 Sam 5:6-7; 1 Kgs 6:1 (WLC).
  - Zechariah: Zech 1:1, 7; 7:1; 9:1; 12:1 (WLC). The passage used (1:2-6) is in the dated chapters 1-8.
  - 2 Corinthians: 2 Cor 1:1; 2:12-13; 7:5-8; Acts 20:1-2 (SBLGNT).
  - Galatians: Gal 1:1-2, 18; 2:1; 4:13 (SBLGNT).
  - 2 Thessalonians: 2 Thess 1:1; 2:15; 3:17; Acts 18:5 (SBLGNT), with the Gallio inscription (library copy, read for 1 Thessalonians).
  - 1 John: 1 John 1:1-4; 5:13 (SBLGNT); Irenaeus AH 3.3.4 ("John remaining among them permanently until the times of Trajan") and Eusebius EH 3.39 (Papias "uses testimonies from the first Epistle of John") in the library. Irenaeus AH 2.22.5 is not in the library and was not read.
- Mark, 1 Corinthians and Hebrews: a first attempt at 08:17 would have signed them too, but the count showed that each had reached ten distinct analysts since the earlier count. The file was restored before commit and they were not signed. Their bases were read all the same: Mark 1:1; 1 Pet 5:13; Irenaeus AH 3.1.1; Eusebius EH 3.39 (Papias on Mark). 1 Cor 1:1; 5:9; 16:8; Acts 18-19. Heb 1:1-2; 2:3; 13:23; Eusebius EH 6.14.2-4 (Clement and "the blessed presbyter").
- Already signed by this analyst under earlier names, and not signed again: Jude (s-U0443); 2 Peter, 1 Timothy, 1 Peter, Joel, Jonah, Nahum, Habakkuk (s-U0744).
- Ten distinct analysts: Deuteronomy, Isaiah, Daniel, Jeremiah, 2 Kings, 2 Chronicles, Psalms, Luke, Acts.
  - *Review 3, d04, 2027-01-02 (a note of review 3 withdrawn):* a note first entered here in review 3 said that 2 Chronicles, Luke and Acts stood at nine analysts and that Amos, Hosea and Zechariah were signed beyond ten. It rested on a wrong reading of the list of analysts, and it is withdrawn. By the list as it stood when this study was done (`facts/analysts-of-the-concept-studies.md` at 21c14c84, 08:06), the counts above are right. Amos, Hosea and Zechariah stood at nine analysts each (s-U0096 and s-U0343 are both A05), so they needed the signature. 2 Chronicles, Luke and Acts stood at ten, with s-U0535 then under A15. *Under the later list* (b5b671c0, 08:48: s-U0535 belongs to A05), 2 Chronicles, Luke and Acts stand at ten signatures by nine analysts. What this study places by them is then unverified in that measure until an analyst verifies them (decisions-review2-d07; d04 R7). The earlier wording above is unchanged.
- The file's trailing newline was checked: order-of-writing.json has none, and none was added.

## How the passages were found (scripts in /home/user/scratch/study-04/, locating only)

- u744/grlem.py over the SBLGNT macula data for the lemmas προγράφω, προλέγω, προεῖπον, προφητεύω: 28 verses. For ὑπομιμνῄσκω, ὑπόμνησις, ἀνάμνησις: 14 verses.
- u700/hsn.py over the macula-hebrew data for כתב (3789) in a verse with evil, curse, judgement, destruction or end (7451, 423, 7045, 4941, 5359, 7999, 5707, 7621, 6, 8045, 3615, 5763): 20 verses.
- A phrase search of plain.md for "by the hand of his servants the prophets", "all that is written", "as YHWH spoke" and "from days of old": the verses listed in u634/ (ot.txt, otq.txt).
- pid.py for the matrix passage of each verse; lk.py for each passage's matrix links, `links.jsonl` records (every form: id as link, `link` and `link_id` fields, hold and parallel lists) and queue lines: u634/lk.txt.
- Texts printed with u744/pv.py (plain.md), u744/lxx.py (CCAT Rahlfs), and the library and branch texts named in the record.

## Table of the tests (T1 the ungodly and their condemnation, or their coming foretold; T2 written, spoken or foretold beforehand; T3 pointed to for present hearers)

| P | Passage | Matrix | T1 | T2 | T3 | Note |
|---|---|---|---|---|---|---|
| P01 | Deut 28:58-61 | Deut.28.58a | yes | written | warning | |
| P02 | Deut 29:18-20 | Deut.29.15b | yes | written | warning | |
| P03 | Deut 29:21-27 | Deut.29.21a | yes | written | explained to later generation | |
| P04 | Deut 31:16-22 | Deut.31.19b | yes | written | witness | |
| P05 | Deut 31:24-29 | Deut.31.24b | yes | written | witness | |
| P06 | Josh 23:14-16 | Josh.23.14b | yes | spoken | warning | |
| P07 | Amos 3:7 | Amos.3.3b | yes | revealed | principle to hearers | |
| P08 | Isa 30:8-14 | Isa.30.8a | yes | written | for a latter day | |
| P09 | Dan 9:11-14 | Dan.9.11b | yes | written | fulfilment | Ketiv 9:12 |
| P10 | Jer 25:12-13 | Jer.25.12a | yes | written, prophesied | measure | Ketiv 25:13 |
| P11 | Jer 28:8-9 | Jer.28.5a | yes | prophesied of old | set against Hananiah | |
| P12 | Jer 36:1-3 | Jer.36.1a | yes | written | read to hearers | |
| P13 | Jer 36:27-31 | Jer.36.27a | yes | written | rewritten, judgement on king | |
| P14 | Jer 51:59-64 | Jer.51.59a | yes | written | read and sunk | |
| P15 | Lam 2:17 | Lam.2.17a | yes | commanded of old | fulfilment | |
| P16 | 2 Kgs 17:13-18 | 2Kgs.17.13a | yes | warned by prophets | reason for judgement | Ketiv 17:13 |
| P17 | 2 Kgs 17:21-23 | 2Kgs.17.21a | yes | spoken | fulfilment | |
| P18 | 2 Kgs 21:10-15 | 2Kgs.21.10a | yes | spoken | pointed back at 24:2-3 | Ketiv 21:12 |
| P19 | 2 Kgs 22:11-13 | 2Kgs.22.11a | yes | written | heard as against the generation | |
| P20 | 2 Kgs 22:14-20 | 2Kgs.22.14a | yes | the words of the book | announced | |
| P21 | 2 Kgs 24:2-4 | 2Kgs.24.2a | yes | spoken | fulfilment | |
| P22 | 2 Chr 34:19-21 | 2Chr.34.19a | yes | written | as P19 | |
| P23 | 2 Chr 34:22-28 | 2Chr.34.22a | yes | curses written | announced | |
| P24 | 2 Chr 36:14-16 | 2Chr.36.14a | yes | the prophets' words | mocked, wrath | |
| P25 | 2 Chr 36:20-21 | 2Chr.36.20a | yes | spoken by Jeremiah | fulfilment | |
| P26 | Zech 1:2-6 | Zech.1.2b | yes | the former prophets | fulfilment and warning | Ketiv 1:4 |
| P27 | Luke 21:20-24 | Luke.21.20b | yes | written | foretold fulfilment | |
| P28 | 1 Pet 2:6-8 | 1Pet.2.6a | yes | in Scripture | applied | D1 |
| P29 | 1 John 2:18-19 | 1John.2.18a | coming foretold | heard | fulfilment | qualified T1 |
| P30 | Jude 4 | Jude.1.3b | yes | written beforehand | named | held |
| P31 | Jude 5-7 | Jude.1.5a | yes | known Scripture | reminder | held |
| P32 | Jude 11 | Jude.1.11a | yes | through 5 | through 5 | qualified T2, T3 |
| P33 | Jude 14-16 | Jude.1.14b | yes | prophesied | fulfilment | held |
| P34 | Jude 17-19 | Jude.1.17a | yes | spoken beforehand | remember | held |
| P35 | Gal 1:8-9 | Gal.1.6b | yes | said before | repeated | |
| P36 | Gal 5:19-21 | Gal.5.19a | yes | said before | repeated | |
| P37 | Heb 3:7-11 | Heb.3.7a | yes | the Spirit's word | warning | |
| P38 | Heb 10:26-31 | Heb.10.26b | yes | the word spoken | warning | |
| P39 | 1 Thess 4:3-8 | 1Thess.4.3b | yes | said before | repeated | |
| P40 | 2 Thess 2:3-12 | 2Thess.2.5b, 2Thess.2.9b | yes | said before | remember | |
| P41 | 2 Pet 3:1-7 | 2Pet.3.1a, 2Pet.3.3a, 2Pet.3.5a | yes | spoken beforehand | reminder | |
| P42 | 1 Cor 10:5-12 | 1Cor.10.6a, 1Cor.10.11a | yes | written | admonition | |
| P43 | 2 Cor 13:2 | 2Cor.13.1b | apostle's discipline | said before | repeated | qualified T1 |
| P44 | Rom 9:29 | Rom.9.27a | yes | foretold | applied | |
| P45 | Matt 24:23-25 | Matt.24.23a | coming foretold | foretold | told beforehand | qualified T1 |
| P46 | Mark 13:21-23 | Mark.13.21a | coming foretold | foretold | told beforehand | qualified T1 |
| P47 | Acts 13:40-41 | Acts.13.40a | yes | said in the prophets | warning | |
| P48 | Acts 20:29-31 | Acts.20.28b | yes | foretold | remember | |
| P49 | 1 Tim 4:1-3 | 1Tim.4.1b | yes | the Spirit says | put before the brothers | |
| P50 | Rev 22:18-19 | Rev.22.18a | yes | written | warning | |
| P51 | Ps 149:6-9 | Ps.149.5a | yes | written | to be carried out | not placed |

Read and not counted (record section 2): 2 Pet 2:1-3 (T3; D6); 2 Tim 3:1-5 and 4:3-4 (T3; D5); Isa 65:6-7 (rests on open reading D7); Rom 15:4 (T1); Gal 3:1 (T1); 1 Thess 3:4 (T1); the hardening passages (T1 as stated; D9); the prophecies of Judas and of named persons (Excludes; D10); Jude 8-10, 12-13 (T2); Rev 20:12; Dan 7:10 (T2); 2 Kgs 19:25 with Isa 37:26 (T2); Zech 5:1-4 (T3); Josh 23:6, 1 Kgs 2:3, 2 Kgs 23:3, 24 (T1); Jer 7:25, 44:4, 2 Kgs 9:7 (T2).

## Ketiv and Qere checked in the macula-hebrew data

- Jer 25:13 «והבאיתי»: Qere וְהֵבֵאתִי.
- Dan 9:12 «דבריו»: Qere דְּבָרוֹ.
- 2 Kgs 17:13 «נביאו»: Qere נְבִיאֵי.
- 2 Kgs 21:12 «שמעיו»: Qere שֹׁמְעָהּ.
- Zech 1:4 «ומעליליכם»: Qere וּמַעַלְלֵיכֶם.

## Outside texts read

- Charles 1912 (1 Enoch), OCR: 1:9 Greek (App. I, pp. 274-275); 81:1-2; 108:7.
- Charles 1908 (Testaments), OCR: T. Levi 14:1 (p. 55, β text); T. Naph 4:1; T. Levi 10:5 seen («καθὼς περιέχει ἡ βίβλος Ἐνὼχ τοῦ δικαίου», not used).
- Jubilees (Charles translation, apocrypha branch, read with `git fetch origin apocrypha-pseudepigrapha` and `git show FETCH_HEAD:site/data/text/Jub.js`; nothing written to the branch): 5:13-14; 16:9; 24:28, 33.
- 1 Clement (First1KGreek): 7:1 (ὑπομιμνήσκοντες); 57-58:1 («τὰς προειρημένας διὰ τῆς σοφίας τοῖς ἀπειθοῦσιν ἀπειλάς»).
- Abbott-Smith: προγράφω, πάλαι, ἔκπαλαι, προλέγω. LSJ: προγράφω.
- Not held and not read: the Qumran texts (Damascus Document, Community Rule); Irenaeus AH 2.22.5. No download was made in this study.

## Queue lines appended (56, in 29 books; preview u634/q634-preview.jsonl, appended once with u634/qapp634.py)

- 51 concept links: Deut.28.58a, Deut.29.15b, Deut.29.21a, Deut.31.19b, Deut.31.24b; Josh.23.14b; Amos.3.3b; Isa.30.8a; Dan.9.11b; Jer.25.12a, Jer.28.5a, Jer.36.1a, Jer.36.27a, Jer.51.59a; Lam.2.17a; 2Kgs.17.13a, 2Kgs.17.21a, 2Kgs.21.10a, 2Kgs.22.11a, 2Kgs.22.14a, 2Kgs.24.2a; 2Chr.34.19a, 2Chr.34.22a, 2Chr.36.14a, 2Chr.36.20a; Zech.1.2b; Luke.21.20b; 1Pet.2.6a; 1John.2.18a; Jude.1.11a; Gal.1.6b, Gal.5.19a; Heb.3.7a, Heb.10.26b; 1Thess.4.3b; 2Thess.2.5b, 2Thess.2.9b; 2Pet.3.1a, 2Pet.3.3a, 2Pet.3.5a; 1Cor.10.6a, 1Cor.10.11a; 2Cor.13.1b; Rom.9.27a; Matt.24.23a; Mark.13.21a; Acts.13.40a, Acts.20.28b; 1Tim.4.1b; Rev.22.18a; Ps.149.5a.
- 5 lines of readings and observations: Jude.1.3b (for the merged record), 2Pet.2.1a (D6), Isa.65.1a (D7), 2Tim.3.1a (D5), Ps.149.5a (D8 and the Rahlfs observation).
- Checks before appending: heb_fix.py (code-point order), u634/qchk2.py (every Hebrew and Greek span found in plain.md with the SBLGNT marks as printed), bchk.py (Rahlfs), a mixed-script check, the trailing newline of each queue.jsonl, and that no queue held a line of this study. After appending: the diff has insertions only and every queue.jsonl parses.
- No new link between passages is queued.

## Handed on (handed-on.jsonl): H1-H8, as record section 13 lists them.

## Related concepts still waiting

U0635 (The angels who sinned, kept for judgment), rank 1, contained in U0634; U0637 (Darkness kept for ever), rank 1, beneath U0634; U0559, rank 1.

## Prayer at the close

I prayed in thanksgiving for the work, asking that what is recorded here be true to the text and that the matters left open be weighed rightly by those who receive them.
