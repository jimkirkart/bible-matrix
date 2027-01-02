# Notes of s-U0565: concept study U0565, "The Son of God: the Father and the Son"

Analyst: s-U0565 (analyst A10 in `facts/analysts-of-the-concept-studies.md`; earlier study names s-U0278, s-U0290, s-U0291, s-U0196, s-U0845, s-U0564, s-U0675). Clone `/home/user/analysts/study-03`, branch pass3. Assignment `/home/user/tools/studies/U0565.md`, read in full (it is the U0675 assignment with this concept's name and entry file, `list/w08-entries.md`). Began 2027-01-02.

## Why U0565 was taken up after U0675

U0675 (The Father who sent the Son) stands beneath U0565 in the list [recorded: g11.047]. The U0675 study read John's sending discourses (5:19-30; 8:16-29; 12:44-50; 17), in which the sending is joined to the Father's love for the Son, the Son's knowledge of the Father and the Father's giving to the Son, which is the relation this entry names. I named U0565 in the U0675 report as the waiting concept on which that reading bears most directly, and the assigning agent assigned it. It is studied as a study of its own, from its own entry, its four merged records and the passages their words name.

## Prayer at the start

I prayed in secret at the start, asking that God's name be hallowed and his will done in this work, for wisdom and the guidance of the Holy Spirit so that nothing false is added to his word, and for forgiveness, in the name of Jesus, with thanksgiving.

## Review 3 on the earlier studies of this analyst

Pulled first; the review 3 corrections stand and were not touched: U0675 (d01: the Q-numbers of section 5 corrected), U0845 (d04: John 11:40 span mark, Heb 5:5 reading added), U0196 (d01: Rev 14:7 and Acts 5:41 marks, the Targum held in the library), U0564 (d03: none; register entries on applying T3 alike). The lapses they name are guarded against here: every span checked with its marks; the library index checked before calling a source not held; a test applied alike to like passages; passages outside the Books, or at a bound still open, handed on.

## Stage 1: brief, rules, entry, facts

- No decisions-review3 file yet; the rules of review 1 and review 2 (decisions-review2-d07 rules 1-7) govern, as in U0564 and U0675. Rule 1 (d07): a passage showing only a contained concept gets no second link unless its own words show what the broader adds; where a containment is only disputed (here U0815), the list as it stands governs and the passage is linked by what its own words show.
- The entry (224, at the top of the list) read in full, with its open disagreements (a)-(h): (a) and (d) decided; (e1) decided (one concept, the John records of the Father and the Son beneath this entry); (e2) Mark 15:39 (Mark.P3.H-17) and (e3) John 14:28 (John H-07) open; (b), (c), (h) the disputed U0815; (f) the titles file; (g) U0851.
- The four merged records read in the books' `concepts.jsonl`: Luke.P3.concept.19 (15 verses), Heb.P3.C.003 (8 verses; passage_ids 9), Matt.P3.concept.05 (8 verses), Mark.P3.concept.son-of-god (10 verses, 9 passages).
- Reference of facts, counted by analyst (`acount.py`): Luke 10, Heb 10, Matt 10, Mark 10, Acts 11, Rom 10, Gal 10, 1Cor 10, 2Cor 10, Eph 10, 2Pet 10, Rev 11, Ps 10, 2Sam 10, 1Chr 10 analysts. John 9 (A10 signed as s-U0196; not signed again), 1John 9 (A10 signed as s-U0675). Below 10 and needed: 2John (2), Col (7), 1Thess (8). 2John verified from the library: Irenaeus, Against Heresies 3.16.8 (newadvent 0103316) quotes 2 John 7-8 as the words of "His disciple, in his Epistle already mentioned", John; the end of the range rests on Against Heresies 3.3.4 (newadvent 0103303, verified for 1John): to be signed at the close, pulling first. Col (57-62, on the sequence of Acts) and 1Thess (50-51, on Acts with the Gallio inscription) rest on a chronology of Acts whose years I have no source for in the library: not verified, not signed, and their positions are not used (the passages are listed without a position).

## Stage 2-3: reading and finding

- `/home/user/scratch/study-03/u0565_find.py` (locates only) listed from the macula-greek SBLGNT data in the library every New Testament verse where υἱός stands within a few words of θεός, ὕψιστος or εὐλογητός, where πατήρ stands beside a first-person pronoun, where υἱός and πατήρ stand in one verse, where αββα stands, and where υἱός and ἀγαπητός stand in one verse. `u0675_find.py` listed every verse with υἱός outside the Gospels, every verse with πατήρ in John and the letters, and every verse with μονογενής or πρωτότοκος. Every listed verse was read in its context and judged by reading; the passages of the Father and the Son in John were read through the discourses (3; 5; 6; 8; 10; 12; 14-17) and the prayer of John 17 as a whole. The Old Testament passages of the king as God's son (Ps 2:7; 2 Sam 7:14; 1 Chr 17:13; Ps 89:27-28), Prov 30:4, Dan 3:25, Exod 4:22 and Hos 11:1 were read in the WLC and, where the New Testament takes them up, in the CCAT LXX.
- Tests fixed before counting (record, section 1): T1 the name; T2 the Father of Jesus (his own word "my Father", his prayer to the Father, the authors' "his Father" and "the God and Father of our Lord Jesus Christ"); T3 the relation in act (knowing, seeing and making known, loving, glorifying and honouring, giving to the Son, being with the Son, the Son's asking). A passage that shows only a contained concept (U0675, U0851, U0712, U0786, U0590, U0639) is counted through it and gets no second link (d07 rule 1); U0815 is disputed, so its passages are linked by their own words.
- The passage data is `/home/user/scratch/study-03/u0565_data.py` (201 entries: 41 merged, 27 new in the Books, 108 new outside the Books field, 25 counted through a contained concept only). Every span was checked verbatim against the edition's text of its own verses by `u0565_check.py` (0 failures); the checker was tested on a changed accent and caught it.
- The spans of the merged records were checked against their own verses: 8 differ from the edition (Luke 1:32, 1:35, 4:41, 9:35, 23:46; Matt 17:5, 27:40, 27:54), and 2 quotations in the Mark record's account (9:7, 12:6) lack the edition's marks: 10 span corrections to queue.
- No link to U0565 stands in any book's matrix, `links.jsonl` or `queue.jsonl`; the one mention is the U0828 study's divergent reading on John 9:35 (D06), which names U0565 for the other reading.
- The apparatus (SBLGNT apparatus files in the library) was read for Mark 1:1, John 1:18, 1:34, 9:35, Luke 23:34, Acts 8:36-37, Eph 3:14 and 1 John 5:18.

## Stage 4: record

`record.md` is assembled from `u0565_head.md`, `u0565_sec2.md` (written by `u0565_gen.py` from the data) and `u0565_tail.md` (scratch). It holds 176 passages counted in their own right (Q001-Q176: 41 merged, 27 new in the Books, 108 new outside the Books field), 25 passages counted through a contained concept only (K01-K25), 9 holding entries (B01-B09: 14 passages, one of them a span inside a counted passage), the passages read and not counted (3b), and one counted passage outside the tests (3c, Luke 3:38, held by the merged record and named in the Includes). The spans were checked: `strict.py` flags only the LXX quotations (which `gcheck.py` finds), 1 Clement, and the apparatus readings; `qcheck.py` finds every Hebrew span. The plainest passages' Q-numbers in section 5 were checked against section 2 one by one (the review 3 lapse in U0675).

## Stage 5: handed-on matters and queue

- `handed-on.jsonl`: H1-H11, written by `/home/user/scratch/study-03/u0565_h.py` from text I composed; every line parses; its Greek spans pass `strict.py`.
- Queue: 145 lines appended by `/home/user/scratch/study-03/u0565_q.py` to 16 books' `queue.jsonl`: 135 concept links (27 in the Books: Luke 5, Matthew 21, Mark 1; 108 outside the field: John 65, 1 John 13, Romans 6, Revelation 6, Acts 3, 2 Corinthians 3, 1 Corinthians 2, Ephesians 2, Galatians 2, 2 John 2, Colossians 2, 1 Peter 1, 1 Thessalonians 1, each naming H1) and 10 span corrections to the merged records (Luke 5, Matthew 3, Mark 2). The diff is 145 additions, 0 deletions; every queue file parses; the only spans `strict.py` flags in the added lines are the earlier wordings being corrected.

## Reference of facts

Signed 2John (s-U0565, 2027-01-02 11:10; commit dcb84e87), after verifying it from the library: Irenaeus, Against Heresies 3.16.8 (newadvent 0103316) quotes 2 John 7-8 as the words of the Lord's disciple "in his Epistle already mentioned", and Against Heresies 3.3.4 (newadvent 0103303) gives John at Ephesus until the times of Trajan, the end of the range 30-117. The fact now stands at 3 analysts. Not signed: John (A10 signed as s-U0196), 1John (A10 signed as s-U0675), Col and 1Thess (not verified; their positions are not used in the record). The other books used stand at 10 or more analysts.

## Next concept

U0851 (I and the Father are one; the Father is in me and I in the Father), number 83, waiting, beneath this entry: it is the waiting concept on which this reading bears most directly (record, section 12).

## Prayer at the close

I prayed in secret at the close, giving thanks for the work and for the Son whom the Father has given, asking forgiveness for any error in it and that none should stand in the reading of his word, and asking wisdom for the council in the matters handed on, in the name of Jesus.
