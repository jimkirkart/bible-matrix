# Notes of s-U0870: concept study U0870 (Remembering and understanding after the glorification)

Analyst: s-U0870. I am A14 in facts/analysts-of-the-concept-studies.md, and my earlier names are s-U0425, s-U0424, s-U0426, s-U0417, s-U0117, s-U0252, s-U0350, s-U0467, s-U0058, s-U0355 and s-U0576. Clone study-10, branch pass3, 2027-01-02.

## Why U0870, after U0576

I took up U0870 after finishing U0576 (Hidden from them, and given to understand). The list places U0870 beneath U0576 as narrower (d10, question 5). My study of U0576 held back the passages of John (2:22; 12:16; 13:7; 14:26; 20:9), and Luke 24:8, which reach U0576 only through U0870. It also handed on U0576.H6, whether John 16:25 belongs to U0576 or to U0870. So I advised that U0870 be studied next, while I still held that reading, and the coordinator assigned it to me. As the coordinator directed, U0576.H6 stays with the council: this study records its reading of John 16:25 and does not close H6.

## Prayer

- At the start I prayed that, as the disciples were reminded and given to understand, I would be kept from reading into the text an understanding it does not give.

## Read for this study

- The assignment (tools/studies/U0870.md), in full.
- The brief, the Pass 3 instructions, the specification of meaning and order-of-writing.md. I read them in full today (for U0350 and after), and git log shows no change to instructions/ since 3e7ee0ec1. facts/ was last changed in ef1adf446, a commit to the order of studies.
- The rules at the head of decisions-review1-d01, -d04, -d07 and -d10, and of decisions-review2-d02, -d05, -d08 and -d11. I also read, new for this study, the rules of decisions-review2-d07 (rules 1-7, which collect the rules where three or more members agree). Rule 1 bears here: U0870 is the contained concept, so its passages are linked to U0870, and to U0576 only where their own words show what U0576 adds. Rule 3 bears too: a passage that rests on an open reading gets a held link.
- The entry (concept-list.md 217.7.1) in full, with (a)-(c). (a) is closed by d12 question 31 (overlap with U0850), and (b)-(c) by d10 question 5. The entry leaves Luke 24:8, 45 for the study to record as "its nearest places". I also read the U0850 entry (336), which names John 13:19; 14:29; 16:4 for the concept study to test, and the U0576 entry (217.7).
- The merged record John.P3.concept.32, in full: passages John.2.21a, 12.14a, 13.6a, 14.25a, 20.8a; elsewhere "Luke 24:6-8, 45 (not a link)".
- The order of studies: U0870 is assigned to study-10; U0559 (to which U0870 belongs, recorded) is waiting; U0850 is not in the order.

## Stage 1: facts

- The books used, with their dates (facts/order-of-writing.json):
  - New Testament: Luke AD 30-64; Matthew AD 60-68; John AD 60-117; Mark from AD 60, open; Acts AD 62-64; 1 John AD 30-117.
  - Old Testament: the Psalms (Ps 69, placed by its heading «לְדָוִד» with David; the book's range begins 1446 BC) and Zechariah 520-518 BC. Both are cited only as what was written and remembered (John 2:17; 12:15-16). Every Old Testament book stands before every New Testament book.
- I counted the signatures once for each analyst, by the analysts file, in which A14 now lists s-U0870. John, Luke, Matthew, Psalms and 2 Peter have 10 analysts each, Acts, Mark and Zechariah 11 each.
  - 1 John has 8. I signed it under an earlier name, so I do not sign it again. The study uses it only for an observation on which no direction is drawn.
  - The dates of Jude (8, not signed by me) and 2 Thessalonians (4) are not used: their passages are set apart, with no order stated.
- No fact is signed in this study.
- The apocrypha-pseudepigrapha branch was fetched again today, and git show FETCH_HEAD:site/data/text/{2Esd,Sir,Wis}.js was written to /home/user/scratch/study-10/u0870/apo/. The files are identical to the U0576 copies.

## Stage 2: passages

- Tests T1 and T2 are in record section 1.
- Counted: 10 passages, 8 in John, 1 in Luke (24:6-8) and 1 in Acts (11:16). The merged record holds 5 (John 2:22; 12:16; 13:7; 14:26; 20:8-9).
- At the boundary:
  - B1 John 2:17 and B2 John 13:19 rest on open readings;
  - B3 John 8:28 rests on a widening;
  - B4-B6 (Luke 24:25-27, 32, 44-45) rest on the bound of Luke's form;
  - B7 John 16:25 waits on U0576.H6, which I do not close.
- M1, Mark 14:72, is named by the entry but fails T2.
- Set apart: O1-O9.
- The search: every New Testament book was searched for the verbs of remembering and the time-words (μνησθ-, μνημονε-, ὑπομν-, ἀναμν-, μετὰ ταῦτα, οὐδέπω, οὔπω, τὸ πρῶτον, ἄρτι, γνώσεσθε, ἐν ἐκείνῃ τῇ ἡμέρᾳ), and each hit was read. No Old Testament passage can meet T2.
- Checks, by scripts in /home/user/scratch/study-10/u0870/, which locate and print only:
  - canon.py found every span: 10 of 10 counted and 6 of 6 at the boundary;
  - checkq.py on the record reports 3 misses, all explained: they are spans that run over a verse boundary (John 20:8-9; 16:12-13; Luke 24:6-8), and canon.py found each whole;
  - markq.py, new for this study, compares the SBLGNT marks: 0 differences in the record.
- markq.py, run on my U0576 record, finds one quotation without its marks. Passage 11 quotes Luke 24:27 as «διερμήνευσεν ... ἑαυτοῦ», where the edition has «⸀διερμήνευσεν ... ⸀ἑαυτοῦ». That study is recorded as finished, so I have not changed it, and I report this to the coordinator.

## Stage 3: writings and sources

- 2 Esdras 14:22, 40; Sir 39:6-7; Wis 9:17. They come from the branch, by git show, and are used for usage only.
- 1QpHab is not in the library (INDEX.md was searched for Qumran, pesher, Habakkuk and the Dead Sea Scrolls, with no entry). It is marked citation needed. Nothing was downloaded.
- The commentaries on John 2:17, 2:22 and 20:9 are marked citation needed.

## Stage 4: matrix and queue

- 11 lines were queued in 3 queues (John 6, Luke 4, Acts 1):
  - 5 concept links: John.14.28a, John.16.1a, John.16.12a, Luke.24.1b and Acts.11.15a. The Luke and Acts links are subject to H1;
  - 6 held concept links for B1-B6, on H2, H3, H4 and H9.
- No link between passages was queued. The links that already hold (record section 7) were looked up in the matrix, in links.jsonl and in the queue.
- git diff shows additions only (0 deletions), and every line reads as JSON.
- handed-on.jsonl: H1-H9. H8 records the U0870 side of U0576.H6 and does not close it.
- There were no refusals by a tool or by a permission check.

## Next

- U0559 (The Scriptures of the prophets: spoken from God, written for those to whom the good news comes, and fulfilled in the Christ) is waiting, and U0870 belongs to it (recorded). My reading of what the disciples remembered of what was written bears directly on it: John 2:17; 12:16; 2:22 and 20:9 (H7), and Luke 24:25-27, 44-45 (H9). So I advise U0559 next.
- U0850 is not in the order of studies. Its entry names John 13:19; 14:29; 16:4 for its own study (H3).

## Close

- At the close I prayed in thanks for the promise that the Spirit would remind of all that was said, and that where I have only held and handed on, others would be given to understand.
