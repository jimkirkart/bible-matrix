# Notes of s-U0548: concept study U0548

Analyst: s-U0548, in clone `/home/user/analysts/study-05`, branch pass3. Assignment: `/home/user/tools/studies/U0548.md`, read in full, with "Points from the first review of the concept studies". Date: 2027-01-02.

## Why U0548 follows U0093

- I took up U0548 after U0093 because the U0093 entry leaves open whether U0548 stands beneath it (same idea, narrower, or related), and my reading of the kingdom passages of the New Testament counted in U0093 (1 Cor 15:24-28; Rev 11:15; 12:10; 3:21; 22:1, 3) bears directly on that question. The coordinator assigned it to me next, as I advised.
- At the same time I added, as permitted, a dated correction to the U0342 record, section 10 (j), keeping the earlier wording: the SBLGNT apparatus reads at John 12:13 «καὶ ὁ WH Treg NA28 ] – RP».

## Prayer at the start

- I prayed in secret, asking that God's name be hallowed in this work, that I read what the text says of his kingdom without bringing anything to it, and for wisdom and the Spirit's guidance in the name of Jesus, with thanksgiving.

## What was read first

- The brief `instructions/pass3/BRIEF-concept-study.md` and the Pass 3 instructions (no commit has touched `instructions/` since v4, 3e7ee0ec, which I read in full in my earlier studies this session; I read both again now), the specification of meaning, and the reference of facts.
- The entry of U0548 (concept-list.md, section 217, and the stub at 43.9), with open disagreements (a)-(k).

## Method

- Located by script (`/home/user/scratch/study-05/ffind.py`; the variant marks ⸀⸂⸃ of the edition had first hidden six verses, so the search was run again allowing for them): every New Testament verse with βασιλεία, βασιλεύω or συμβασιλεύω (170 verses). Each verse was read in its context; 30 were set aside by reading (record, section 9), and 5 verses without the words were added by reading (Mark 9:43, 45; 10:37; Matt 19:28; 1 Cor 15:28).
- The counted verses fall in 122 matrix passages; each is one P entry. The span of every entry was checked by script against the printed text (`p548.py` data, all 122 found).
- The merged records were read in each book's `pass3/concepts.jsonl`. Five hold passage ids (21 counted here); Luke, Matthew and Acts hold references only.
- Links were looked up in the matrix, `pass3/links.jsonl` and `queue.jsonl` (`ls.py`, `lk.py`) before being called held, completed or added.
- The SBLGNT apparatus was read for every verse with a variant bearing on the kingdom (`app.py`); Rahlfs and Theodotion's Daniel (CCAT) for the Greek Old Testament. Swete was not needed. No outside reading was used.
- Hebrew quotations were put in the edition's order of marks with `heb_order.py`.

## Decisions

- The Old Testament kingdom passages of YHWH (U0093) and Daniel's everlasting kingdom (U0389) are not counted here, because whether they are this concept is the open matter (a) and (b); counting them would close it. The Old Testament passages taken up are read in section 5.
- Heb 12:28 is not counted while matter (b) is open, as the council directed (d02, section 68). Jas 2:5 is not counted, as the entry states, and is handed on.
- John 3:3, 5 and 18:36 are counted because they meet test (a), and are handed on so the council sees it.
- 1 Cor 4:8 is counted as the false form, as the entry directs.
- Matt 19:28, Mark 10:37 and Mark 9:43, 45 meet test (d) only through the same saying or the parallel; said so in their entries.
- Queue: 101 concept links and 6 reading lines. No link lines: the Daniel likenesses (Heb 12:28; 2 Pet 1:11; Luke 1:33; 12:32; 22:29) are recorded as observations and handed on with matter (b).
- Reference of facts: I verified 2 Peter (2 Pet 1:1, 14; 3:1, 15-16; Jerome, De viris illustribus 1, in the library, on Peter's death in Nero's fourteenth year) and signed it as s-U0548 (now 9). I did not sign 1 Thessalonians, 2 Thessalonians or Colossians: their years rest on the Gallio inscription or the Acts chronology of Felix and Festus, for which the library holds no source by its index, so I could not verify them independently. James, Galatians and 2 Timothy carry my earlier signatures (s-U0535, s-U0096) and were not signed again.
- Also done: a dated correction in the U0342 record (section 10 (j)), as the coordinator allowed; and a dated note in the U0093 record (section 13), on the meaning of "not held" for records that cite references only.

## Result

- Record: `record.md`, sections 1-13; 122 passages.
- Handed on: `handed-on.jsonl`, HO-U0548-01 to 08.
- Queued: 107 lines in 13 books.
- Waiting concept on which this reading bears most directly: U0389 (the everlasting kingdom), whose relation to this unit is open (HO-U0548-02), and whose Daniel passages the New Testament wording takes up (Matt 21:44; Heb 12:28; 2 Pet 1:11).

## Prayer at the close

- I prayed in secret at the close, giving thanks for the reading of his kingdom, asking forgiveness for any error in it, and committing the open matters to the council, in the name of Jesus.
