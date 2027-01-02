# Notes of s-U0180: concept study of U0180, the prophet like Moses, and the testing of prophets

Analyst: s-U0180 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-08, branch pass3. Begun 2027-01-02.

## Why this study was taken up

I took up U0180 directly after finishing U0336 (true and false prophecy), in the same clone. The reason: U0336 counted Deut 13:2-6 and 18:15-22, which the merged records of U0180 hold. It handed on, as U0336.H2, whether the testing of prophets belongs to U0336, to U0180, or is a concept of its own. The entry of U0180 leaves that same matter open ("raised by no member and is not decided"). I named U0180 in my U0336 report as the closely related waiting concept, and the assigning agent assigned it to me. I study it as a study of its own, from its own entry (concept-list.md §79.3, line 5718, repeated at §79.6.2) and the two records it merges (Deut.concept.27; Acts.P3.concept.24).

The pull before the study brought nothing that changed my earlier records. Any review corrections to them are left in place, as instructed.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and His will be done in it, that He give me wisdom in faith to read His word as its authors meant it, guided by His Spirit, that I add nothing to it and alter nothing in it, that He forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## State of the work (kept so the study can be resumed exactly)

- Stage 0. Pulled. Read U0180.md in full, with the points from the first review. Read the entry and the two merged records in deuteronomy/pass3/concepts.jsonl and acts/pass3/concepts.jsonl.
- Stage 1 (facts). I checked the signatures of every book the study cites: Exod, Lev, Num, Deut, 1Sam, Hos, Isa, Jer, 1Kgs, Zech, Mal, Luke, Heb, Matt, John, Mark, Acts, Rev. Every one has 10 signatures except Malachi (7), which I signed earlier as s-U0037. I signed no fact.
- Stage 2 (reading).
  - I read every candidate in its passage: show.py (WLC and SBLGNT from plain.md), lxx.py (CCAT Rahlfs), Swete in `working-directory/sources/texts/swete-pass2/`, and the SBLGNT apparatus in the library.
  - pid.py mapped verses to passages.
  - I set the tests T1-T5 in record.md section 1 before counting and judged each passage by reading against them. No script judged anything.
- Stage 3 (links). For every link I call held, removed or missing, I looked in three places: the matrix (`pass3/prep/matrix.md`), the book's `pass3/links.jsonl` and its `queue.jsonl`. lk180.py searches the full records, including the bulk holds lists, and the queue.
  - The two links I first thought missing are already added in Pass 3:
    - Deut 34:10 → Exod 33:11 (Deut.L.new.65);
    - Deut 18:17 → Deut 5:28 (Deut.L.new.67).
  - Deut 18:16 → Exod 20:19 (Deut.L.new.46) and Deut 34:10 → Deut 18:15 (Deut.L.new.77) are added too.
  - Removed in Pass 3, though the matrix still shows them:
    - Hos.12.13a>L3 and L4 (Hos.P3.link.r15, r16);
    - John.5.45a>L1;
    - 1Sam.9.6a>L1;
    - 2Pet.2.1a>L1;
    - Deut.34.10a>L3;
    - Luke.24.13b>L5.
  - Three Deuteronomy matrix links read "unchanged" and have no Pass 3 record: Deut.18.15b>L0, Deut.18.20b>L0 and Deut.18.20b>L1. Deut.18.15b>L0 and Deut.18.20b>L1 point into their own passages. I queued a completion for Deut.18.20b>L0, following the form other studies used for Deut.23.10b>L0, and a note on the two others.
  - One missing link was queued: Jer 14:14 → Deut 18:20.
- Stage 4 (same-period usage). I read Sir 45:5; 46:13, 15 and 1 Macc 4:46; 14:41 in the CCAT Greek.
  - 4Q175 (Testimonia) is in neither the library's INDEX.md nor the repository's `working-directory/sources/`: "citation needed" (DJD V).
  - Philo and Josephus on the passage were not read: "citation needed".
  - I fetched nothing from the web.
- Stage 5 (writing). Wrote record.md, handed-on.jsonl and the queue lines. The scripts q180.py and chk180.py are in /home/user/scratch/study-08/.
  - chk180.py checks each span against the edition's text.
  - The lines were appended to each book's queue.jsonl.
  - Checks after appending: `git diff --numstat` shows no deletions, and every queue file parses.
- Stage 6 (result).
  - 36 passages counted (20 OT, 16 NT; 6 held, 30 not held).
  - 7 matters handed on (H1-H7).
  - 34 queue lines in 14 books: 30 concept links, 1 added link (Jer.14.13a → Deut.18.20b), 1 completion (Deut.18.20b>L0) and 2 notes (Deut.18.15b>L0, Deut.18.20b>L1).
  - No fact signed. No tool or permission check refused an action.
- Closely related waiting concepts:
  - U0336's overlap is handed on (H2), and U0336 itself is finished.
  - Of the units the entry names, U0571 (the prophets sent and rejected) is the one to which the disputed placement (H6) points.

## Prayer at the close

I gave thanks to the Father for His word and for the work given to finish, asked Him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve His people, in the name of Jesus.
