# Notes of s-U0571: concept study of U0571, the prophets sent and rejected, killed by their own people

Analyst: s-U0571 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-08, branch pass3. Begun 2027-01-02.

## Why this study was taken up

I took up U0571 directly after finishing U0180 (the prophet like Moses, and the testing of prophets), in the same clone.

The reason: U0180 is placed beneath U0571 only by a disputed placement (g11.094 with g07.E84; U0571 (i)). My U0180 study handed that placement on as U0180.H6. It rests on Stephen's speech, which sets the promise of the prophet like Moses (Acts 7:37) inside the history of the Moses whom Israel refused (7:35) and of the prophets their fathers killed (7:52). I named U0571 in my U0180 report as the closely related waiting concept, and the assigning agent assigned it to me. The order of studies records the same reason.

I study U0571 as a study of its own, from its own entry (concept-list.md §79.6) and the four records it merges:
- Luke.P3.concept.33;
- 1Thess.P3.concept.28;
- Matt.P3.concept.10;
- Acts.P3.concept.12.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and His will be done in it, that He give me wisdom in faith to read His word as its authors meant it, guided by His Spirit, that I add nothing to it and alter nothing in it, that He forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## State of the work (kept so the study can be resumed exactly)

- Stage 0. Pulled. Read U0571.md in full, with the points from the first review. Read the entry (concept-list.md §79.6, with 79.6.1-79.6.4) and its open disagreements (a)-(i). Read the four merged records in the books' pass3/concepts.jsonl. The brief, the Pass 3 instructions, the specification of meaning and the reference of facts were read for my earlier studies in this clone; I went back to them for the points used here.
- Stage 1 (facts). I checked the signatures of every book the study cites. All have 10 except:
  - 1 Thessalonians (5), which I signed earlier as s-U0336;
  - James (8), not signed by any of my names. I verified its basis and signed it as s-U0571 (commit 4b31fb6c). The basis: James 1:1, Gal 1:19 and Acts 15:13-23 in SBLGNT; Josephus, Ant. 20.200 (Whiston, in the library); Eusebius, EH 2.23.3-25 and Jerome, De vir. ill. 2 (New Advent, in the library).
- Stage 2 (reading).
  - I surveyed by word forms only (locate39.py) for «הרג/נביא», «רגם/סקל», «מלעבים», and Greek «ἀποκτείν-/διώκ-/λιθοβολ-/φονεύ-» with «προφήτ-», «αἷμα … προφητ-», «ἄτιμος», «δεκτός».
  - I read every candidate in its passage (show.py, lxx.py, the SBLGNT apparatus) and judged each by reading against the tests T1-T5, set down in record.md section 1 before counting.
  - pid.py mapped verses to passages.
- Stage 3 (links). I wrote lk571.py, which prints each passage's matrix links and every Pass 3 record (including the bulk holds lists) and queue line that names them. I looked each link up in the matrix, the book's pass3/links.jsonl and its queue.jsonl.
  - Findings: Acts 7:9 has no link to Gen 37:11 or 45:4, though the Acts record names Gen 37:11, 28 as cited in substance. Two links are queued for it.
  - Heb.11.35a>L0 → 2 Chr 24:21 was removed in Pass 3.
  - Matt.21.33b>P3-L1 and Mark.12.1b>P3-L1 → Gen 37:20 were added in Pass 3.
  - Mark.9.11a>P3-L1 → 1 Kgs 19:2 was added in Pass 3.
- Stage 4 (same-period usage).
  - Josephus, Ant. 10.3.1 (Whiston's division), on Manasseh: "nor would he spare the prophets, for he every day slew some of them". Scripture (2 Kgs 21:16) says «דָּם נָקִי» and does not name prophets.
  - Josephus, War 4.5.4 (Whiston's division), on Zacharias son of Baruch, slain in the temple.
  - Russell, The Parousia (library), on Rev 11:8 and 18:24.
  - Not read: the Lives of the Prophets, the Martyrdom of Isaiah and Jubilees 1:12: "citation needed". The Greek of Josephus was not read.
- Stage 5 (writing).
  - Wrote record.md, handed-on.jsonl (ho571.py) and the queue lines. The queue lines were built by q571.py and checked by chk571.py, which checks each span against the edition and writes it in the edition's own form.
  - chk571.py marked Matt 23:37 as a partial match only because the edition prints «αὐτήν—» with the dash joined to the word. Its rewrite put a "PART:" marker into the span of that line. I removed the marker from my own uncommitted line in matthew/queue.jsonl before committing, and I changed no other line.
  - Checks after appending: `git diff --numstat` shows no deletions, and every queue file parses.
- Stage 6 (result).
  - 69 passages counted: 30 in the Old Testament and 39 in the New; 21 held and 48 not held.
  - 2 held passages fail the tests: Luke 1:76 and 7:16.
  - 9 matters handed on (H1-H9).
  - 50 queue lines in 14 books: 48 concept links, and 2 added links from Acts.7.9a to Gen.37.9a and Gen.45.4a.
  - 1 fact signed (James). No tool or permission check refused an action.
- Closely related waiting concepts:
  - U0572 ("this generation" under judgement), which this unit contains by agreement. The blood of the prophets coming on this generation (Luke 11:50-51; Matt 23:35-36) is read here.
  - U0104 (the stone rejected), which this unit contains by a disputed placement (H9).

## Prayer at the close

I gave thanks to the Father for His word and for the work given to finish, asked Him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve His people, in the name of Jesus.
