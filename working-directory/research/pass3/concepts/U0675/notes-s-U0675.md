# Notes of s-U0675: concept study U0675, "The Father who sent the Son (and the Spirit of his Son)"

Analyst: s-U0675 (analyst A10 in `facts/analysts-of-the-concept-studies.md`; earlier study names s-U0278, s-U0290, s-U0291, s-U0196, s-U0845, s-U0564). Clone `/home/user/analysts/study-03`, branch pass3. Assignment `/home/user/tools/studies/U0675.md`, read in full (it is the U0564 assignment with this concept's name and entry file, `list/w10-entries.md`). Began 2027-01-02.

## Why U0675 was taken up after U0564

The U0564 study counted John's sayings of the going «πρὸς τὸν πέμψαντά με» (7:33; 16:5) and read the paired sayings of the coming out from God and the going back (13:3; 16:28), in which the sending and the return are one saying, while U0675's entry names the sending only. I named U0675 in the U0564 report as the waiting concept on which that reading bears directly, and the assigning agent assigned it. It is studied as a study of its own, from its own entry and the passages its two records cite.

## Prayer at the start

I prayed in secret at the start, asking that God's name be hallowed and his will done, for wisdom in faith, for the guidance of the Holy Spirit so that the study brings no error into his word, and for forgiveness and deliverance from evil, in the name of Jesus, with thanksgiving.

## Stage 1: brief, rules, entry, facts

- `git pull`; no new decisions file since U0564 (the rules of review 1 and review 2, with decisions-review2-d07, were read for U0564 the same day and applied).
- The entry (224.2, beneath U0565) and its open disagreements (a) closed, (b) relation to U0592, (c) 1 John 4:9 open for the study, were read; the merged records Gal.P3.K026 and John.P3.concept.03 were read in the books' `concepts.jsonl`. Their spans were checked verbatim: five lack SBLGNT marks or the edition's accent (John 3:17, 4:34, 6:38, 12:49; Gal 1:16).
- Reference of facts, counted by analyst (`acount.py`): 1John stood at 8 analysts. Verified independently — Irenaeus, Against Heresies 3.3.4 (library, newadvent 0103303): John at Ephesus "until the times of Trajan"; Eusebius, Church History 3.39 (library, newadvent 250103): Papias "uses testimonies from the first Epistle of John" — so the range 30-117 stands; signed 1John at 09:36 as s-U0675 (commit 6f666fb6). John stands at 9 analysts but A10 signed it as s-U0196: not signed again. Gal, Rom, Luke, Mark, Matt, Acts, Heb, 1Pet, Isa, Zech, Ps stand at 10 or more analysts.

## Stage 2-3: reading and finding

- Read every passage the entry and records cite, in context.
- `u0675_find.py` (scratch) listed every New Testament verse with πέμπω, ἀποστέλλω or ἐξαποστέλλω from the macula-greek SBLGNT data in the library (it locates only). Every verse was read in context and judged by reading. The S2 passages (no sending verb) were found by reading John's discourses (5; 7-8; 10; 12; 14-17) and the Synoptic, Hebrews and Pauline passages of the Son's will and command.
- The Old Testament sending passages (Isa 48:16; 61:1; Zech 2:12-15; Deut 18:18) were read in the WLC; none names the Son's sending by the Father in its own words.
- Links checked in matrix, links.jsonl and queue for the counted passages outside John (`u0845_links.py` on `u0675_ids.json`); Luke.4.16b>L2 (to Isa 61:1) stands; 1John.4.7b>L1 (to John 3:16) stands. No link to U0675 anywhere.

## Stage 4: record

`record.md`: 62 counted passages (10 merged, 52 new), 12 holding entries at the boundary (B01-B12, 17 passages plus two spans inside counted passages), tests S1-S4. Spans checked with `strict.py` (verbatim with marks), `gcheck.py` and `qcheck.py`; after corrections the only line strict.py prints is the LXX span of Job 14:1, which gcheck finds.

## Stage 5: handed-on matters and queue

- `handed-on.jsonl`: H1-H9, written by `/home/user/scratch/study-03/u0675_h.py` from text I composed.
- Queue: 57 lines appended by `/home/user/scratch/study-03/u0675_q.py` (commit e2a00deb): 52 concept links (john 42, 1-john 2, luke 4, matthew 2, mark 1, romans 1) and 5 span corrections to the merged records (john 4, galatians 1). All queue files parse; the diff is 57 additions, 0 deletions.

## Reference of facts

Signed 1John (s-U0675, 2027-01-02 09:36). Not signed: John (A10 already signed as s-U0196; still 9 analysts).

## Next concept

U0565 (The Son of God: the Father and the Son), to which this unit belongs, is the waiting concept on which this reading bears most directly (record, section 12).

## Prayer at the close

I prayed in secret at the close, giving thanks for the work, asking forgiveness for any error in it and that no error should stand in the reading of his word, and asking wisdom for the council in the matters handed on, in the name of Jesus.
