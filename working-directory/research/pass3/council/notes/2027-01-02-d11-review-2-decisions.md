# Notes of d11: decisions on the registers of review 2

Member d11 of the standing council, 2027-01-02. Assignment: `/home/user/tools/council/decide2-d11.md`. Registers decided: review2-d05 (8 entries), review2-d08 (5), review2-d09 (6). Decisions: `../register/decisions-review2-d11.md`.

## Prayer

At the start I prayed that the Lord's name be hallowed in this work, for wisdom asked in faith, and that the work be guided by His Spirit so that it adds nothing to His word and alters nothing in it, asking in the name of Jesus and with thanksgiving.

## How I worked

1. I brought the clone up to date and read in full the Pass 3 instructions (phase 4, "How Scripture is read", "Review of the concept studies", "Links", "Reference of facts"), the specification of meaning, the reviewers' assignment (`/home/user/tools/council/review2-d11.md`, with its definition of a register entry), and the points from the first review in `/home/user/tools/studies/U0158.md`.
2. I read the rules at the head of the four decision files of review 1 (d01, d04, d07, d10), and then the three registers and the three reviews they come from.
3. I read the headings and, where they bore on mine, the entries of the other nine registers of review 2. Several raise the same kinds of question as mine: a link on one word or a formula (rv2-d02-005, -008, -009; rv2-d03-001; rv2-d06-002; rv2-d12-003), a count on an open reading (rv2-d01-002, -003; rv2-d10-002, -006; rv2-d12-005, -008), a second link to a broader concept (rv2-d01-001; rv2-d07-004), retellings counted in their own right (rv2-d02-006, -007), and a bearing stated only by a later text (rv2-d12-007, -010). rv2-d10-002 (Jer 12:7-9 in U0379, the sense of «נַחֲלָתִי») is of the same kind as rv2-d05-004, and I decided mine so that the rule reaches it without deciding it.
4. For each entry I read the record at the places named, the entry in `concept-list.md`, the queue lines, and the passages in `plain.md`; for links, the matrix block and the book's `pass3/links.jsonl`. A script in `/home/user/scratch/council-g11/decide1/` printed verses, listed queue lines, appended my queue lines and notes, and checked that each span I quote stands in `plain.md`. It judged nothing.
5. I stated the rules S1-S9 before deciding, and applied each to every entry it governs. The two places where rules of review 1 pull apart, as the assignment foresaw, are S4 (d01 rule 5 against the assignment's "queue a concept link for every passage you count") and S5 (the Books field against the study's handing on of the scope).
6. I committed after each register and pushed. Both pulls after the first two commits conflicted in queue files; each conflict was only lines added at the end by two agents, and I kept every line from both sides and checked that each file still parsed line by line.

Two faults of my own, caught before commit: (a) my Hebrew, typed from memory of the text, had its points in another order than `plain.md` (for example dagesh and patah), so a span did not stand as the edition prints it. I brought each Hebrew word of my own lines to the form of `plain.md` by a script that compared the normalized forms and then printed any word not found; the misses left are roots and lemmas cited as such (כפר, חלל, מלא, יסר, שׁלח, סבב, שֵׁדִים, הִסְתַּפֵּחַ). (b) The first version of that script touched every queue line containing "d11", which included lines of my own review 1 and review 2 and lines of d07 that name rv1-d11. I restored those files from HEAD and appended only my new lines, and checked that no line was removed (`git diff` showed additions only). I also quoted 2 Sam 14:16 and Deut 21:1 first in forms not in the text («נַחֲלַת אֱלֹהִים», «הָאֲדָמָה אֲשֶׁר»), and corrected my own uncommitted lines to «מִנַּחֲלַת אֱלֹהִים» and «בָּאֲדָמָה אֲשֶׁר».

## Entries that were hard to decide

- **rv2-d05-004 (the construct «נַחֲלַת יְהוָה»).** The plain answer was to leave each study's count and hand the sense on. But d10 rule 11 asks that passages of the same wording be treated alike until the word study decides, and the three studies place the four verses three ways. Treating them alike meant holding links in three studies, one of them (U0379, 2 Sam 21:3) not in the register's own studies but named in its options. I held all four; 2 Sam 21:3 is the weakest case for holding, since blessing is said of persons, but the famine "for the land" (21:14) gives the other reading its wording. Joel 4:2 I kept in both U0111 and U0130, since its two words each show one concept and no sense is open.
- **rv2-d05-005 (the «שֵׁדִים»).** d08 could be read as placing every demon in U0541. I read it as a decision of placement in the list, whose reason lies in the Gospels' own argument. That reading keeps d08 whole for the New Testament passages and does not let it stand in for the wording of Deuteronomy or the psalm (S3).
- **rv2-d05-007 (Job and U0476).** The Includes do name "the same court in Job 1", which is the strongest support for keeping Job.1.6a (option (c)). I judged that the court is the setting of the concept and not the concept, and that item 260 decides whether the Job scenes are passages of it at all.
- **rv2-d05-008 (Rev.12.10a>L1).** The naming in Rev 12:9 is strong evidence of who is meant. What decided me is that it is evidence of a referent: it fits Zech 3:1 as well as Job 1:6, and the span has no words of Job.
- **rv2-d08-002 (2 Chr 18).** d01 rule 4 can be read to keep every block whose words are "the concept's own words", even if they repeat Kings word for word. I read it block by block: 18:6-8 and 18:14-17 keep their counts by words that state the contrast (18:6, 15); 18:4-5 and 18:9-11 are named false only by 18:21-22; 18:33-34 is the fulfilment and goes to the timeline. This is a judgement of degree, and I recorded the words on which each block stands or falls.
- **rv2-d08-003 (Hos 7:15).** The review's case for treating 7:12 and 7:15 alike is strong on the surface. The verses differ in the element test A needs, a stated good, and I kept the study's count; but 7:15b is also refusal, which the study's own exclusion gives to U0282, and I recorded that for the later phases rather than moving the verse.
- **rv2-d09-005 (Revelation in U0465).** T4's "the one whom the same book names David's son" would admit nearly every throne passage of Revelation. I admitted only Rev 5:5-6, where the same scene names David's root and sets the Lamb in the midst of the throne. Rev 3:21 was the hardest, since the seven letters are one address of one speaker; but the Laodicean letter does not itself name David.
- **rv2-d09-006 (Dan 7:13-14).** Withdrawing the link outright, as for Ps 8:7 and Ps 68:19, would ignore that on one reading Daniel's own words show an exaltation to dominion before God. Keeping it would rest on that reading. I held it and handed it on.

## For jim

- rv2-d09-005: keep U0465's Books and Includes; if H08 widens the Books, add Revelation with Rev 5:5-6 only, and name the overlap with U0548.
- rv2-d05-005: if U0541.H1 is decided, Deuteronomy and Psalms are not added to the Books on Deut 32:17 and Ps 106:37.
- rv2-d08-004: if U0158's item 5 is decided with its first option, 1 Corinthians is not added on 1 Cor 10:1-13.
- rv2-d09-006: while Dan 7:13-14 is held, Daniel is not a book of U0590 on it (H09).

## Close

At the close I prayed with thanksgiving for the work given, asking forgiveness for every error in it and that nothing decided here lead anyone away from what the text says, in the name of Jesus.
