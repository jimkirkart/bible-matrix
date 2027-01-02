# Notes of s-U0336: concept study of U0336, true and false prophecy

Analyst: s-U0336 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-08, branch pass3. Begun 2027-01-02.

## Why this study was taken up

I took up U0336 directly after finishing U0490 (the one sent by YHWH of hosts), in the same clone. The reason is that U0490 sits beneath U0336 only by a disputed placement (g06.75 with G05-032). That study found the refrain of Zechariah, "you shall know that YHWH of hosts sent me", in the same verbs as the test of U0336 (Deut 18:21-22; Jer 28:9). It handed the placement, and whether those test passages belong to both units, to the council as U0490.H2. I named U0336 in my U0490 report as the closely related waiting concept. The assigning agent assigned it to me after the council's first review of the studies. I study it as a study of its own, from its own entry (concept-list.md 131) and the six records it merges.

The pull before the study brought review corrections to records I wrote earlier (U0490, review d01: a correction and a reading D6; U0037, review d01; U0036, U0039 and U0413). I left them in place, as instructed.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and His will be done in it, that He give me wisdom in faith to read His word as its authors meant it, guided by His Spirit, that I add nothing to it and alter nothing in it, that He forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## State of the work (kept so the study can be resumed exactly)

- Stage 0. Pulled. Read U0336.md in full, with the points from the first review. Read the entry (concept-list.md 131 and 131.1-131.6) and the neighbouring entries that bound it: U0180 (the prophet like Moses and the testing of prophets), U0612 (false prophets, teachers and apostles in the church), U0285, U0571 and U0117, as named in the entry or found beside it. Read the six merged records in the books' concepts.jsonl.
- Stage 1 (facts). I verified the bases of 1 Thessalonians (1:1; 3:1-6; Acts 18:5, in SBLGNT) and 2 Peter (1:1, 14; 3:1, 15-16, in SBLGNT; Jerome, De viris illustribus 1, in the library, New Advent 2708.htm: Peter martyred "in the fourteenth year of Nero"). Both had fewer than 10 signatures and neither was signed by me, so I signed both. Commit 6b6b4d45.
- Stage 2 (reading).
  - I surveyed by word forms only (locate39.py), for «נביא/נבא» with «שקר/שוא/כזב/תפל/תרמית», for the denials of sending, and for Greek «ψευδοπροφ-», «δοκιμάζετε», «διάκρισ-» and «προφήτ-».
  - I read every candidate in its passage (show.py, lxx.py, the SBLGNT apparatus) and judged each by reading against the tests T1-T5, which I set down in record.md section 1 before counting.
  - pid.py mapped verses to passages.
  - held336.py listed the 45 passages the six merged records hold. Ezek.concept.31 names chapter 13 and 14:9-11 in its how_the_author_takes_it_up field but lists only three passages, so the other Ezekiel 13-14 passages are counted as not held.
- Stage 3 (links). Following the first review, I looked up every link I call held, removed or missing, or touch in a queued change, in three places: the matrix, the book's pass3/links.jsonl and its queue.jsonl.
  - links39.py cuts its J lines at 600 characters, so for this I wrote lk336.py, which searches the full records (including the bulk "holds" lists) and the queue.
  - Findings:
    - The Nehemiah record's "link held at Neh.6.14a>L0" is a link to Neh 5:19, not to Jeremiah.
    - 1John.4.1b>L2 runs from 1 John to Matthew, whose ranges overlap in the reference of facts; I left it as the book analyst stated it.
    - Several links the matrix shows were removed in Pass 3, and section 7 gives each with its record id: 2Pet.2.1a>L1, 1Sam.9.6a>L1, Zech.10.1a>L0, Ezek.14.9a>L0, Lam.4.13a>L4, 2Chr.18.12a>L1 and Zech.13.2b>L4.
- Stage 4 (same-period usage). I searched the CCAT Greek of the books outside the Hebrew canon for «ψευδοπροφήτ-» and found nothing. I read Sir 34:1-8 and 1 Macc 4:46; 9:27; 14:41. I fetched nothing from the web. Josephus was not read ("citation needed").
- Stage 5 (writing).
  - record.md: 114 passages, 95 OT and 19 NT, 45 held; D1-D9.
  - handed-on.jsonl: U0336.H1-H6 (ho336.py).
  - Quotations were copied from the edition's printed text. Ketiv forms are marked, with no qere supplied.
  - I checked the verses I had first quoted from memory (Jer 4:9; 23:13; 27:18; 1 Kgs 22:22; Josh 13:22; Deut 23:5; Neh 13:2; Ezek 13:16) against the edition, and corrected Jer 4:9 and Jer 23:13.
- Stage 6 (queue).
  - q336.py built 71 lines: 2 links and 69 concept links, one for every counted passage that no merged record holds, as the review directs.
  - chk336.py found every span in the edition (0 bad) and put the spans into the edition's own form.
  - I appended the lines to 24 books' queue.jsonl. git diff --numstat shows no deletion, and every queue file parses.
- Decisions:
  - Passages shared with U0180, U0117, U0612, U0252 and U0571 are linked here and handed on (H2), not held back. This follows the review point that every counted passage not held by a merged record gets a concept link.
  - The five held passages that meet none of the tests are counted and listed (H5).
  - Matters the entry or records leave open (Balaam; prophets of other gods; the speaker of Hos 9:7 and Jer 5:13; YHWH's part in the lying spirit) are recorded with every reading and handed on or left in D#. None is closed.
- Refusals: none. No tool or permission check refused an action.
- Closely related waiting concept: U0180 (the prophet like Moses, and the testing of prophets). It holds Deut 13:2-6 and 18:15-22, the test passages this study reads with Jer 28:9 and 1 Kgs 22:28. Its entry leaves open whether the testing of prophets is a concept of its own (H2). Also U0612 (false prophets and teachers in the church), by 2 Pet 2:1.

## Prayer at the close

I gave thanks to the Father for His word and for the work given to finish, asked Him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve His people, in the name of Jesus.
