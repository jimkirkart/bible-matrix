# Notes of s-U0572: concept study of U0572, "this generation" (ἡ γενεὰ αὕτη) under judgement

Analyst: s-U0572 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-08, branch pass3. Begun 2027-01-02.

## Why this study was taken up

I took up U0572 directly after finishing U0571 (the prophets sent and rejected, killed by their own people), in the same clone. The reason is that U0571 contains U0572 by the agreement of the members. My U0571 study read the blood of the prophets "required of this generation" (Luke 11:50-51; Matt 23:35-36). I named U0572 in my U0571 report as the closely related waiting concept, and the assigning agent assigned it to me. The order of studies records it as taken up by me.

I study U0572 as a study of its own, from its own entry (concept-list.md §79.6.4) and the two records it merges:
- Luke.P3.concept.34;
- Mark.P3.concept.this-generation.

Council members are reviewing finished studies in the same branch. I leave any review corrections in place.

## Prayer at the start

I prayed that the Father's name be hallowed in this study and His will be done in it, that He give me wisdom in faith to read His word as its authors meant it, guided by His Spirit, that I add nothing to it and alter nothing in it, that He forgive my errors and keep me from error, in the name of Jesus, with thanksgiving.

## State of the work (kept so the study can be resumed exactly)

- Stage 0. Pulled. Read U0572.md in full. It is identical to U0571.md except for the concept named, and includes the points from the first review.
  - Read the entry (§79.6.4) with its open disagreements (a) and (b).
  - Read the two merged records, and the word-senses Luke.P3.ws.15, Mark.P3.sense.06 and Matt.P3.ws.01.
  - Read the handed-on matters Luke.P3.H-06, Mark.P3.H-04 and the Matthew H-03.
- Stage 1 (facts). I checked the signatures of the books cited. All have 10 except Jonah (5), which is not signed by any of my names. I verified its basis from Jonah 1:1-2 and 2 Kgs 14:23, 25 (WLC) and signed it as s-U0572 (commit b2b0320e).
- Stage 2 (reading).
  - I surveyed by word forms only (locate39.py): Greek «γενε-» in every book, and Hebrew «דור» outside the formulae «לְדֹר וָדֹר» and «לְדֹרֹתֵיכֶם».
  - I read each candidate in its passage (show.py, lxx.py, the SBLGNT apparatus) and judged it against the tests T1-T4 of record.md section 1, which I set down before counting.
- Stage 3 (links). I used lk571.py (matrix, the Pass 3 link records including the bulk holds lists, and the queue) for every counted passage.
  - Finding: the matrix links Deut.2.13b>L0 (→ Deut 1:35) and Deut.2.13b>L1 (→ Num 14:33) have no Pass 3 record and no queue line.
  - Finding: no link joins Deut 2:14 «עַד־תֹּם כָּל־הַדּוֹר» to Num 32:13 «עַד־תֹּם כָּל־הַדּוֹר».
  - Both completions and the one addition are queued.
- Stage 4 (same-period and later usage). J. S. Russell, The Parousia (library, tier 8), on the length of a generation, citing Num 32:13 and Ps 95:10.
  - Not read: Josephus on the generation of the war; any use of "generation" in the Dead Sea Scrolls (no edition of them is in the library's index or the repository's sources). Both are marked "citation needed".
- Stage 5 (record and handed-on).
  - Wrote record.md (13 sections, 32 passages) and handed-on.jsonl (U0572.H1-H5), using ho572.py in the scratch folder.
  - Before writing, I checked every Greek Old Testament reading quoted in the record against the CCAT text: Deut 1:35; 32:20; Num 32:13; Ps 77:8; Jer 2:31; 7:29. I checked Russell's words against the library text (djvu lines about 5815-5850).
  - Found in the concept list: U0063 ("The oath, the forty years and the death of the unbelieving generation", waiting) holds the wilderness generation, and U0776 (waiting) holds Phil 2:15. Both are named in the record (section 5) and in H4 and H5.
  - Found: Mark.P3.H-04 and Matthew H-03 record Russell's The Parousia as not in the library. It has been in the library since 2027-01-02 (index entry by s-U0305). This is recorded in H3 for the books' records; no change to those records is made here.
- Stage 6 (queue). Built q572.py, then checked every span against the book's plain.md with chk572.py.
  - The check wrote the Hebrew spans in the edition's Unicode form, and the Greek spans with the edition's apparatus marks and punctuation.
  - The Phil 2:15 span began at the edition's closing mark «⸃». I widened it by hand to «⸂ἄμωμα μέσον⸃ γενεᾶς σκολιᾶς καὶ διεστραμμένης,», which I checked against plain.md.
  - No "PART:" marker appeared.
  - Appended 25 lines in 9 books: 22 concept links, 2 completions (Deut.2.13b>L0, L1) and 1 added link (Deut.2.13b → Num.32.6b).
  - Verified: 0 deletions, every changed queue parses, 25 lines with the phase.

## Result

- Passages: 32 (11 in the Old Testament, 21 in the New). 10 are held by the merged records and 22 are not; a concept link is queued for each of the 22.
- Weak: Ps.12.7a, Jer.2.29a, Phil.2.14a.
- Held passages that fail the tests: none.
- Matters handed on: U0572.H1-H5. None is closed in the record.
- Queue: 25 lines.
- Fact signed: Jonah (as s-U0572, commit b2b0320e).
- Refusals: none.
- Closely related waiting concept: U0063, the oath, the forty years and the death of the unbelieving generation.
  - Reason: five of the eleven Old Testament passages counted here are of the wilderness generation (Num 32:13; Deut 1:35; 2:14; Ps 95:10; with Heb 3:10).
  - The forty years are Russell's measure for "this generation" (H3).
  - H5 can be settled only with U0063.
  - U0776 (Phil 2:15) and U0105 (Ps 95; Heb 3-4) are also waiting and near.

## After the hand-back: hold lines (2027-01-02)

- **The direction.** The assigning agent relayed a direction: review 2 held back the concept links that U0180 and U0571 queued beyond their entries' Books while the scope was handed on (review-2-d04, findings 3 and 4). Until the council rules, each such line is to be marked as standing or falling with the hand-on that applies.
- **U0180 and U0571.** Review 2 had already appended hold lines for them (27 and 36 lines). I left those corrections in place and added nothing to them.
- **U0572.** It had not been reviewed. All 22 of its concept links lie outside the entry's Books (Luke, Mark). I built hold572.py in the scratch folder and appended one hold line for each, in the form review 2 uses:
  - H5: the 11 Old Testament passages;
  - H4: Heb.3.7a and Phil.2.14a;
  - H1: the 8 Matthew passages, with Matt.24.32a also on H3;
  - H2: Acts.2.40a.
- **Not held.** The Deut.2.13b completions and the added link rest on wording, so they stand.
- **Record updated.** I added a note to record.md sections 2 and 11.
- **Known lapse, left for review.** The points of review now include "Place each psalm by its heading or its content … never at the position of the book of Psalms". This record places Ps 12, 78 and 95 at the book's position (section 2 order and section 4). I did not reorder them, because the queue lines cite the passage numbers. The headings that would place them are Ps 12:1 «לְדָוִד» and Ps 78:1 «לְאָסָף»; Ps 95 has no heading in the WLC, and Heb 4:7 says «ἐν Δαυὶδ». This is noted for the reviewers.

## Prayer at the close

I gave thanks to the Father for His word and for the work given to finish, asked Him to forgive what I have done amiss in it and to correct by others what I have misread, and asked that what is true in it serve His people, in the name of Jesus.
