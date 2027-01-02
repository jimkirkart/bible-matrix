# Notes of s-U0063: concept study of U0063, "The oath, the forty years and the death of the unbelieving generation"

Analyst: s-U0063 (concept analyst, Pass 3, phase 4; analyst A13 in `facts/analysts-of-the-concept-studies.md`). Clone: /home/user/analysts/study-08, branch pass3. Begun 2027-01-02.

## Why this study was taken up

I took up U0063 directly after finishing U0572 ("this generation" under judgement), in the same clone. In U0572 I counted the wilderness generation in its own words: Num 32:13 «עַד־תֹּם כָּל־הַדּוֹר», Deut 1:35 «הַדּוֹר הָרָע הַזֶּה», Deut 2:14-16 and Ps 95:10 with Heb 3:10. I handed on whether those passages belong to U0572 or only to U0063 (U0572.H5), and that question can be settled only with U0063. I named U0063 as the closely related waiting concept in my U0572 report, and the assigning agent assigned it to me while it was still waiting.

I study it as a study of its own, from its entry (concept-list.md §5.2) and the two records it merges: Num.P3.C.008 and Jude.P3.concept.9.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and His will be done in it, that He give me wisdom in faith to read His word as its authors meant it, guided by His Spirit, that I add nothing to it and alter nothing in it, that He forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## Before the study: the direction after review 2

- **The direction.** The assigning agent relayed that review 2 held back the concept links that U0180 and U0571 queued beyond their entries' Books. Each such line is to stand or fall with the hand-on that applies.
- **U0180 and U0571.** Review 2 (review-2-d04) had already appended hold lines for them. I left those in place.
- **U0572.** For U0572, not yet reviewed, I appended 22 hold lines in the same form (commit 0c4a7a0a).
- **Rule for this study.** Any concept link beyond the entry's Books (Numbers, Jude) and Includes is queued together with a hold line naming its hand-on.

## State of the work
- **Stage 0.** Pulled, and read U0063.md in full. It is identical to U0572.md apart from the concept name and its grown section of review points. The new points are:
  - analysts' identities in the reference of facts;
  - psalms placed by heading or content;
  - direction only on a textual basis where books overlap;
  - no new link on a reading left open;
  - removed links in every form;
  - the SBLGNT marks within spans.
  - I read the entry (§5.2, with §27.1, §135.6.1.2.1 and §217.4.1.9.1), the merged records Num.P3.C.008 and Jude.P3.concept.9, and H-Jude-01.
  - The Pass 3 instructions and the brief last changed in 3e7ee0ec (01:58), before my U0572 work, when I read them.
- **Stage 1 (facts).** I checked Num, Deut, Ps, Josh, Ezek, Jude, Heb, 1Cor and John against `analysts-of-the-concept-studies.md`.
  - Every one already carries a signature of analyst A13, under one of my earlier identifiers, so no fact can be signed.
  - Josh has 9 analysts, Heb 8, 1Cor 9, John 8 and Jude 7.
- **Stage 2 (reading).** I surveyed by word forms only (locate39.py), then read every candidate in its passage (show.py, lxx.py, the SBLGNT apparatus). The forms were:
  - Hebrew: פגריכם, ארבעים שנה, עד תם, נשאתי ידי, אם יראו / לבלתי הראותם, dying in the wilderness, לא האמינו;
  - Greek: ἀπιστι-, κατεστρωθ-, κῶλα, τεσσεράκοντα ἔτη, ὤμοσα/ὤμοσεν, μὴ πιστεύσαντας / ἀπειθ-, ἐν τῇ ἐρήμῳ.
- **Stage 3 (links).** I wrote lk063.py. It checks the matrix; every Pass 3 record form, including holds lists under `ids` or `links` and records whose `from` is "ref (pid)"; added links into the passage; and the queue.
  - lk571.py had not shown the holds lists, so I checked them again with lk063.py. The U0572 finding on Deut.2.13b stands: it has no record in Deuteronomy's links.jsonl.
- **Stage 4 (same-period writings).** Josephus, Antiquities 3.15.1-2 (Whiston; library gutenberg 2848), read in the library copy.
- **Stage 5 (record and handed-on).**
  - Wrote record.md (13 sections) and handed-on.jsonl (U0063.H1-H6, with ho063.py).
  - I first placed Heb 3:12 in Heb.3.7a. The passage ids show Heb 3:12-15 is its own passage, Heb.3.12a, so I counted it separately (T4, T5) and renumbered passages 20-26. The count became 26.
  - Before keeping them, I checked these quotations against the editions: Ps 90:1, 7; Rom 11:20-22 (the SBLGNT marks «⸂ὑψηλὰ φρόνει⸃» added); Jude 16; Lev 26:33; Deut 28:64; Num 1:47, 49; 26:62; 1 Chr 16:35-36.
- **Stage 6 (queue).** Built q063.py and checked every span against the book's plain.md (chk063.py; no "PART:" marker, no bad span). Appended 23 lines in 8 books:
  - 5 concept links within the Books or Includes, which stand;
  - 17 concept links beyond the Books, each held in its own line on U0063.H5;
  - 1 line recording Deut.1.34a>L0 as the same link as Deut.L.new.4.
  - Verified: 0 deletions in any queue, every changed queue parses, 23 lines with the phase.

## Result

- **Passages: 26.**
  - By book: Numbers 7, Deuteronomy 4, Joshua 2, Psalms 3, Ezekiel 1, Jude 1, Hebrews 4, 1 Corinthians 3, John 1.
  - 4 are held by the merged records. 3 held passages fail the tests and are recorded apart: Num.20.1a, Num.20.22b, Num.33.37a (H4).
  - 22 are not held. 5 lie within the Books or Includes and 17 beyond.
- **Weak:** Num.14.11a, Num.14.36a, Josh.14.6b, Ps.78.32a, John.6.47a.
- **Finding.** Num.P3.C.008 names Num 14:29 among its passages, but its passage_ids lack Num.14.26b. A concept link is queued.
- **Matters handed on:** U0063.H1-H6. None is closed in the record.
- **Facts:** none signed. Every book cited already carries a signature of analyst A13.
- **Refusals:** none.
- **Closely related waiting concept:** U0105, YHWH's rest and hearing his voice today.
  - Its entry says it takes up U0063, and it holds Ps 95:7-11 and Heb 3:7-4:11. Four passages counted here (Ps.95.7c, Heb.3.7a, Heb.3.12a, Heb.4.1b) wait on it through H5.
  - U0062 (murmuring, testing and rebellion) is also near (H3; Ps 106).

## Prayer at the close

I gave thanks to the Father for His word and for the work given to finish, asked Him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve His people, in the name of Jesus.
