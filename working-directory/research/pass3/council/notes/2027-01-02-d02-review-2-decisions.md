# Notes of d02: decisions on the registers of review 2

Member d02 of the standing council, 2027-01-02. Assignment: `/home/user/tools/council/decide2-d02.md`. Decisions: `../register/decisions-review2-d02.md`.

## Prayer

At the start I prayed, in the name of Jesus and with thanksgiving, for wisdom to judge each matter by what the text says and not by preference, and that the work bring no error into His word; at the close I gave thanks and asked that the matters handed on be rightly decided.

## How I worked

1. I brought the clone up to date. Then I read:
   - the Pass 3 instructions (phase 4, "Review of the concept studies", "Links", "How Scripture is read");
   - the specification of meaning;
   - the reviewers' assignment `review2-d02.md`;
   - the three registers;
   - the rules at the head of the four decision files of review 1;
   - the titles of the entries in the other nine registers of review 2.
2. For each entry I read the study's record at the places it names, its handed-on matters, the approved entry in `concept-list.md`, and the queue lines concerned. I read the passages in the compact text, and the Pass 3 link records and matrix where a link was in question. A small script in `/home/user/scratch/council-g02/decide1/` printed verses and appended the notes and lines. It judged nothing.
3. I decided the rules first, where the entries of the three registers raised the same questions:
   - whether a link stands on one shared word;
   - how a direction is given between overlapping books;
   - whether a record may close an open sense;
   - how lines beyond the entry's Books are treated;
   - how a contained concept's passage is counted.

   Then I decided each entry under them.
4. I committed after each register and pulled and pushed. Three pulls conflicted only in queue files (jeremiah, psalms, acts, romans). In each I kept every line from both sides and checked that every line is valid JSON.
5. Midway, the decisions of d11 on its own registers came in with the pull. Its rule S2 holds a concept link while the reading it needs is open. My first form of rule 5 had let a study's provisional placement stand, with the matter handed on. The two would have treated alike cases differently across the council. On reflection S2 is the better reading of d10 rules 3 and 11 and of "never resolve it by preference", so I restated rule 5 to agree with it. I brought my own note on Ps 50:20 (rv2-d02-011), written minutes before in this run, and its handed-on line to the restated rule. The commit message of register d06 records the change.

## Entries that were hard to decide

- **rv2-d06-002 (Acts 7:47-48 and 1 Kgs 8:27).** I first leaned to making the link. Acts 7:47-48 has «οἶκον», «οἰκοδομέω» and «κατοικέω», with Solomon named as builder, and d07 R1 admits one word with other marks such as the referent. Two things turned me:
  - The speech names its own source for the denial: «καθὼς ὁ προφήτης λέγει», and the building words recur in the Isaiah it cites.
  - The same Greek stands in 2 Chr 6:18, so the marks do not point to one text.

  d01 rule 2 and d07 R1 seemed to pull apart here. Rule 1 of the decisions reads them together: other marks count only where they point to the one text.
- **rv2-d02-005 (Jer 34:9 and Lev 25:39).** This is the reverse case. The construction עבד with ב is Jeremiah's own, which under d07 R1 is his usage, not a take-up. But the forbidding of holding a brother in a slave's service is in the Torah only at Lev 25:39. The same account names the jubilee's «קְרֹא דְּרוֹר» three times, and the marks point to the one chapter. I made the link, with the caution recorded. It is the one place in these registers where I decided for a link against the reviewer's lean.
- **rv2-d02-008 (Neh 5:5 and Gen 37:27).** The register and the study said the pairing of brother and flesh stands at these two places alone. Reading 2 Sam 19:13 «אַחַי אַתֶּם עַצְמִי וּבְשָׂרִי אַתֶּם» and Judg 9:2-3 showed that it does not. The claim rested on one form of the words.
- **rv2-d10-005 (U0381 and the trusting company).** The reviewer's option 2 withdrew Isa 49:23 with the psalms. On reading 49:14-23, the promise «לֹא־יֵבֹשׁוּ קוָֹי» is spoken to Zion after her bereavement and exile, which is YHWH's people as the entry names them. So I kept it, as the place where U0381 and U0102 overlap. I held the other lines rather than withdrawing them outright, because the enlargement is for jim to refuse.
- **rv2-d06-004 (Jer 50:24).** The study's ground, "strife, not a plan", is not its own test, since T1 names war. The real question is the sense of the Hithpael of גרה with בְּ. It means engaging in battle in Deut 2 and Dan 11, and provoking in 2 Kgs 14:10, and the same oracle's parallel ground is pride. I could not close it, and handed it to the word study.
- **rv2-d02-001 (Ps 106:23).** The retelling adds words, and d01 rule 4 counts a retelling for the words it adds. But the words it adds are exactly those of the open handed-on item 4, so the decision hangs on item 4, and I joined the two.
- **The two rules the assignment named.** On the contained concept: d01 rule 5 and d04 R4 do not truly conflict once R4's "alike" is read as "alike in what their own words show" (rule 4). On lines beyond the Books: d01 (rv1-d09-001) let lines stand and d04 (rv1-d01-001) held them. Rule 6 keeps both. A passage within the Description stands. One whose belonging rests on a handed-on widening or bound is held. This agrees with d11's S5.

## For the main record

- For jim: one recommendation, rv2-d10-005 (U0381 not enlarged; related to U0102, overlapping at Isa 49:23; Books to add Isaiah, Romans and 1 Peter).
- Handed on:
  - U0185 item 7 (with item 4);
  - U0170.H07 (Ps 50:20, the sense of אָח);
  - U0350.H5 (Jer 50:24, the sense of גרה);
  - U0467.H9 (Jer 51:1, the sense of רוּחַ);
  - HO-U0379-05 (the sense of נַחֲלָה at five places);
  - HO-U0381-06 (Joel 1:11-12, בּוֹשׁ or יָבֵשׁ).
- Nothing was refused by a tool or a permission check.
