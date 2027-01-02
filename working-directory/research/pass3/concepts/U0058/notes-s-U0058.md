# Notes of s-U0058: concept study of U0058, "The hardening of the heart"

Analyst: s-U0058 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-10, branch pass3. Begun 2027-01-02.

## Why U0058 was taken up after U0467

This analyst took up U0058 directly after finishing U0467, "YHWH stirs the spirit and turns the heart", as s-U0467 (commit 149e2e96). At the close of U0467 I advised U0058, and the coordinator assigned it.
- The U0467 study drew its boundary against hardening. It excluded Deut 2:30, Josh 11:20, Exod 14:5 and the Exodus hardening, counted Ps 105:25 as turning, and handed the boundary on as U0467.H5.
- That boundary is the outer edge of U0058, and my reading of those passages was still fresh.

Before U0467 I studied U0252 (s-U0252). That record said U0467 would hold Josh 11:20, and U0467.H4 answered that this is hardening. U0058 is studied here as a study of its own, from its own entry (concept-list.md 24; list/w01-entries.md), its merged record (Exod.P3.CON07) and the council's decision d10, question 1.

## Prayer at the start

I prayed that the Father's name be hallowed and His will done in this study, that He give wisdom, in faith, to read His word as its authors meant it, guided by His Spirit, adding nothing to it and altering nothing in it, that He forgive my errors and keep the work from error and evil, in the name of Jesus, with thanksgiving.

## Read for this study

- The assignment (tools/studies/U0058.md), in full. Its "Points from the first review" are the same as for U0350 and U0467. The coordinator adds two points: downloads go straight into the library, never through a temporary path; and council members are reviewing finished studies in the same branch, and their corrections are to be left in place.
- BRIEF-concept-study.md, the Pass 3 instructions, the specification of meaning and order-of-writing.md. I read them in full earlier today (for U0350); git log shows no change to them since 01:58 UTC.
- The entry (24), in full, with its open matter: whether a broader concept should be admitted, left by d10 question 1 to the concept studies.
- d10-decisions.md, question 1 (Group 1).
- The entries of U0355 (65.2), U0155 (65) and U0105 (47, for Ps 95:8).
- Exod.P3.CON07, which holds 18 passages.
- The Exodus records: Exod.P3.E35, the hardening expression, which includes 13:15 and names agency as the concept's question; Exod.P3.E03 (the stiff neck); Exod.P3.RD08 (Rom 9:17-18).

## Stage 1: facts

- The books used are Exodus, Job, Psalms, Deuteronomy, Joshua, 1 Samuel, Proverbs, Isaiah, Daniel, Ezekiel, 2 Chronicles, Zechariah, Hebrews, Romans, Matthew, Mark and Acts. All have 10 signatures except Job (7).
- I signed Job earlier today as s-U0252 (05:43). By the review point I do not sign it again. No fact is signed in this study.

## Stage 2: passages

- Words were located in the texts with scripts, which judged nothing: near.py found the hardening verbs within reach of לֵב, לֵבָב, רוּחַ, καρδία, πνεῦμα, and of σκληρο- in WLC, the CCAT Rahlfs text, Swete and the SBLGNT. Each hit was read in context and judged by test T1 alone.
- 40 passages in 17 books are counted. Exod.P3.CON07 holds 18; the other 22, Exod 13:15 and 21 outside Exodus, are not held by any merged record.
- The test was applied to every counted passage. Exod 13:15, Job 9:4, Acts 19:9 and Zech 7:12 meet it as "described", not "named" (no heart word, or a figure), and the record says so of each.
- For every link tested or queued, I looked in prep/matrix.md, in the book's pass3/links.jsonl and in its queue.jsonl. Before this study, no queue line named U0058.
- canon.py found all 40 passages in the canon. The quotes were checked against the editions with checkq.py: the record has 5 misses, each one explained in the record (the Qere forms of Dan 5:21, taken from OSHB without accents, and the RP apparatus readings). The hand-on texts have 0 misses. The Ketiv/Qere check: Dan 5:21 and Neh 9:17 have Ketiv/Qere, and none of those words is quoted in the passages. The Swete typo at Ezek 2:4 is not quoted.

## Stage 3: writings of the period

- The Apocrypha were read only from the apocrypha-pseudepigrapha branch, through git show FETCH_HEAD (Sirach, Wisdom, Jubilees, 1 Esdras, Greek Esther, 1 and 3 Maccabees, Judith). Nothing was written to that branch.
- Josephus, Antiquities 2.14, is drawn on from the copy already held in the library. Nothing was downloaded in this study.

## Stage 4: record, hand-ons, queue

- record.md has sections 1-13. handed-on.jsonl has H1-H6:
  - H1: whether a broader concept should be admitted (d10 Q1);
  - H2: the reach of the concept, 17 books;
  - H3: the overlap with U0355;
  - H4: the overlap with U0105;
  - H5: who hardens Pharaoh's heart, which Exod.P3.E35 leaves to the concept;
  - H6: the boundary with U0467 and U0252.
  Where my reading favours one answer, the hand-on says so, and the record does not close the matter.
- 23 queue lines in 17 books: 22 concept links and Q-L1 (Ezek.3.4a → Ezek.2.3a, repetition, probable). The changes were only additions: git diff shows 23 lines added and 0 deleted.
- The by-products are in /home/user/scratch/study-10/u0058/: near.py, gen_s2.py, write.py, checkq.py, the passage tables and the section drafts.
- No tool or permission check refused an action.
- Council review files that arrived with the pull (review-2-d11, review-2-d12) were left in place.

## Next

- U0355 (the dulling of the heart), U0105 and U0409 have no study yet. I advise U0355 next: H1 and H3 bear directly on where the line between it and this concept falls.

## Close

- At the close I prayed in thanks for the study and asked that what is left open be judged rightly by the council.
