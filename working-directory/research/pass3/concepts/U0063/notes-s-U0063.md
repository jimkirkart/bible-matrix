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
