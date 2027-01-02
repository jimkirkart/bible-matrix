# Notes of d10: decisions on the registers of review 1 (d03, d04, d07)

Member d10 of the standing council, 2027-01-02. Assignment: `/home/user/tools/council/decide1-d10.md`. Decisions: `research/pass3/council/register/decisions-review1-d10.md`.

## Opening prayer

Before beginning I prayed that the Lord's name be hallowed in this work and his will be done in it, for wisdom asked in faith, for the guidance of the Holy Spirit so that nothing be added to his word or taken from it, for forgiveness of my errors, and I gave thanks, in the name of Jesus.

## How I worked

- I brought the clone up to date (`git pull --rebase origin pass3`). Then I read in full the Pass 3 instructions (with phase 4, "Review of the concept studies", "Links", "The matrix" and "Reference of facts"), the specification of meaning, and the reviewers' assignment (`/home/user/tools/council/review1-d01.md`).
- I read the three registers and the three reviews they come from. For each entry I read the study's record at the places named, with its notes and `handed-on.jsonl`, the approved entry in `concept-list.md` (U0482 at 176; U0103 at 46; U0189 at 46.1; U0343 at 46.1.1 and 46.3.1), and the queue lines named.
- I read every passage in `plain.md`. I read the Greek of Deut 32:43 and 4 Kgdms 9:7 in the CCAT Rahlfs files of the library, and the SBLGNT apparatus of Matthew and Mark in the library. I also read the matrix and `links.jsonl` entries of Matt.23.23a.
- I read the titles and matters of the other nine registers, and in full those of the same kind as mine: rv1-d05-006 and -007; rv1-d06-001, -003, -004 and -007; rv1-d08-001 to -005. I also read HO-U0103-03 and HO-U0103-04, which s-U0103 handed on after review 1 and which bear on rv1-d07-001 and -002. I wrote the rules so that they agree with those entries, and I decided none of them.
- A script printed verses from `plain.md` and the CCAT files. Another, over the consonantal text with the points removed, located every occurrence of «כרתי את-» with a suffix, to check the claim that «אֲשֶׁר־כָּרַתִּי אִתְּכֶם» stands only at Hag 2:5 and 2 Kgs 17:38. The result: only those two, with Exod 34:27 «כָּרַתִּי אִתְּךָ» and Deut 31:16 «אֲשֶׁר כָּרַתִּי אִתּוֹ» near them. Scripts judged nothing. The by-products are in `/home/user/scratch/council-g10/decide1/`.
- Reference of facts. I used the dates of Genesis, Deuteronomy, 1-2 Kings, Amos, Micah, Jeremiah, Zechariah, Psalms, Matthew and Revelation, each of which has ten signatures, and the date of Haggai, which had five. I verified Haggai from the text: every oracle is dated in the second year of Darius (the year is named at Hag 1:1 and 2:10, and 1:15; 2:1 and 2:20 give the month and day within it), and Ezra 5:1 names his prophesying. I signed it (commit c1f152ce, 2027-01-02).
- I committed after each register, pulled and pushed.
- The rules were stated first and then applied alike to each entry they govern. After deciding register d03 I read d01's rules in `decisions-review1-d01.md`, written at the same time. They agree with mine on links resting on a shared word or stock phrase, on direction between overlapping books, on records that cannot close what the entry or the council left open, and on later disclosure.
- Two pulls met conflicts in `zechariah/queue.jsonl` and `revelation/queue.jsonl`, where other agents had appended lines. I kept every line from both sides and checked that each line still parses.

## Entries that were hard to decide

- **rv1-d03-005 (U0482, Jer 22:4).** I first leaned to making all three proposed links observations, because the study itself rated them "possible". On reading, the Jeremiah pair differs from the other two. Only Jer 17:25; 22:4 and Zech 9:9-10 join a king coming into Jerusalem riding with chariot and horse, and the foils lack exactly that. So the cluster shows the contrast, and the link is made. The certainty stays "possible", and the direction needed a basis from the texts, because Jeremiah's open end overlaps Zechariah. I could not make the same case for Mic 4:8 or Ps 33:16-17.
- **rv1-d04-001 (Hag 2:5 / 2 Kgs 17:38).** This is the case where the rule cuts the other way. The clause is found only at these two places and names the same covenant to a later "you", so it meets rule 1. But the fear beside it differs in kind and direction, which is the strongest point against a link. I made the link at "possible" and wrote that its justification must not rest on the fear. A member who weighs that difference more may judge it an observation, and the queue line leaves the certainty plain for the re-reading.
- **rv1-d03-003 (Matt 23:23 → 9:13).** The book does return three times to mercy before the Pharisees, and a reader hears 23:23 against 9:13 and 12:7. The decision that this is an observation rests on what the wording shows: one word, no marker of return, a different form of ranking, and no way to choose 9:13 over 12:7. The link was a book analyst's, held without individual reading, so the change is queued for the re-reading with its reason.
- **rv1-d03-004 and rv1-d07-002 (for jim).** In both, the study's reading is well argued, and the fault is only that it was not handed on. The hard part of rv1-d03-004 was whether a placement may rest on the New Testament's naming when Zech 9:9-10 names no David. I recommend that it may, provided the entry says that this is its basis and keeps reading (e) open for the first hearers (rule 6).
- **rv1-d07-001 (the rod of iron).** The entry offered three options, but the choice between the first two is a question of the sense of a verb, which belongs to the word study. I decided only what does not depend on the sense: Rev 2:27 is treated alike with 12:5 and 19:15 on that question, and its separate ground (the overcomer) stands on either sense.

## Matters handed on

- HO-U0027-09 (U0027, D9): which oath Abraham names in Gen 24:7.
- HO-U0189-01 (U0189, joined to HO-U0103-04): whether the rod passages of Revelation belong to the concept, pending the sense of ποιμαίνω.

## Refusals

No tool or permission check refused an action.

## Closing prayer

At the close I prayed with thanksgiving for the work given and finished, asking that what is true in it stand and what is mistaken be found and corrected, that nothing in it bring error into his word, and that his name be hallowed in all of it, in the name of Jesus.
