# Notes of s-U0430: concept study of U0430, Living waters going out from YHWH's house and from Jerusalem

Analyst: s-U0430 (concept analyst, Pass 3, phase 4; analyst A08 in `facts/analysts-of-the-concept-studies.md`, where my earlier identifiers are s-U0157, s-U0156, s-U0627, s-U0628, s-U0639, s-U0541, s-U0476, s-U0458, s-U0040 and s-U0273). Clone: /home/user/analysts/study-09, branch pass3. Begun and finished 2027-01-02. Status: finished.

## Why this concept was taken up

I took up U0430 directly after finishing U0273 (Zion holy, YHWH's holy mountain). The U0273 entry excludes the spring of Joel 4:18 and names U0430 as adjacent to it (standing council, d05, question 10): the waters go out from the house of the one who dwells in Zion (Joel 4:17-18). Joel 4:18 stands in the same passage id (Joel.4.18b) as Joel 4:20-21, which I counted in U0273, and the Joel record that holds it (Joel.P3.concept.16) is merged in U0273, not here. U0430 stood waiting at rank 1 (order of studies, item 69). I recommended it in my report on U0273, and the agent that assigns the work assigned it to me (study-09, s-U0430). It is a study of its own, from its own entry (concept list 20.4, beneath U0039), its merged records and its open disagreement; every passage is read again for this concept, and nothing from the U0273 record is carried over unread.

## Prayer at the start

I prayed that God's name be hallowed in this study of the waters that go out from his house, that his kingdom come and his will be done in the work, that he give me wisdom in faith, guide the reading by his Spirit so that it brings no error into his word and alters nothing in it, forgive my errors and deliver me from evil, asking in the name of Jesus, with thanksgiving.

## Read for this study (the reading stage)

- The assignment `/home/user/tools/studies/U0430.md` in full, with the points of the first and second reviews.
- The rules at the head of the council's decisions: review 1, d01 rules 1-6, d04 R1-R8, d07 R1-R5, d10 rules 1-11; review 2, d02 rules 1-9, d05 rules 1-7, d08 rules 1-7, d11 S1-S9. Read earlier today for U0273; I checked the commits to `council/register/` since then: they are further decisions on review-2 registers (d07 on review2-d01 and further matters; d05, d08, d02, d11 on their registers) and no rule head of the kind applied here was changed for a study's method.
- The brief, the Pass 3 instructions (phase 4, "The order of the concept studies", "Review of the concept studies") and the specification of meaning: read in full earlier today for U0040; no commit to `instructions/pass3/` or `facts/order-of-writing.md` since.
- The reference of facts, `order-of-writing.md` and `.json`, and `facts/analysts-of-the-concept-studies.md`.
- The entry: concept list 20.4 (U0430) in full (it is the full entry); where other entries name it: 20 (U0039, Contains, recorded G05-072/073), 42.7 (U0273, Excludes Joel 4:18, adjacent, d05 question 10), the U0446 entry (Eden, the garden of God; Excludes the river of life, G05-073).
- The merged records: Ezek.concept.40 (G05-073), Zech.P3.concept.27 (g06.74), and Joel.P3.concept.16 (g04.44.3), named for Joel 4:18 and merged in U0273; with Ezek.concept.41 (Eden), Ezek.concept.25.
- The records of the studies that name U0430: U0039 (Contains U0430, not reread there), U0040, U0273.
- The order of studies (item 69).

## Stages and commits

1. Reading: commit 6e4de581 ("s-U0430: reading stage; notes begun").
2. Locating and judging: scripts in /home/user/scratch/study-09 (u040_loc.py, output u430_ot1.txt (214 verses) and a second set of 112; u430_nt1.txt (84); lxx.py for Rahlfs; the saved branch copies in u273_apoc/ for 1 Enoch, Sirach and Jubilees; u273_exact.py checks every «» span exactly). Every located verse bearing on a source of water was read in its context.
3. Record: commit 2697ee08 (first push rejected by a concurrent update of the branch, "cannot lock ref"; pulled again and pushed, no force). Spans checked exactly; those not in the corpus are the Qere forms of Ezek 47:8, 11 and the Greek of Rahlfs and Sirach. A later correction in this commit's successor: the name of U0077 in section 5 (Other gods and idols), which I had first given wrongly.
4. Queue and handed-on: commit 6102ad3d ("s-U0430: queue (3 concept links), handed-on H1-H4"). Append-only checked (3 lines added, none deleted); every line of the three queue files and of handed-on.jsonl parses as JSON.
5. Notes closed, with the U0077 correction to the record: this commit.

## Judgements to resume from

- One test, T1: water, a spring or a river going out from YHWH's house, sanctuary or throne, or from Jerusalem, and watering, healing or giving life, or flowing out over the land.
- Joel 4:18 is linked because its record is merged in U0273 (d02 rule 7). Ezek 47:1-6 is linked because the Ezekiel record holds only 47:9, 12 (Ezek.47.7b). Rev 22:1-2 is linked outside the Books because its own words meet the Description (the throne of God and the Lamb, in the city named Jerusalem, whose temple they are); the Books are handed on (H4). U0273.H3 (whether the new Jerusalem is Zion made holy) concerns holiness and does not bear on this count.
- Held: Isa 33:21; Ps 36:9-10; 46:5; 87:7 (H1, no going out stated); John 7:38 (H2, open reading, John H-03).
- Not counted: the water as gift of God, the Lamb or Jesus with no source or going out (John 4:14; Rev 7:17; 21:6; 22:17), applied alike with the entry's reason for Jer 2:13; Gen 2:10 (d07 R3); Zech 13:1 (excluded).

## Counts

- Part A: 5 passages on 5 ids: 2 held (Ezek.47.7b, Zech.14.6a), 3 with a concept link queued (Joel.4.18b, Ezek.47.1b, Rev.22.1a).
- Part B: none. Part C: 5 held at the boundary.
- Queue: 3 lines in 3 books. Handed on: 4 (H1-H4), one for jim (H4).

## Facts

Every position used (Genesis, Psalms, Isaiah, Joel, Jeremiah, Ezekiel, Zechariah, John, Revelation) has ten or more signatures; none was signed here.

## Refusals

No tool or permission check refused an action. One push was rejected by the remote because the branch moved during the push ("cannot lock ref"); I pulled with rebase and pushed again, without force.

## What may be taken up next

U0038 (The glory of YHWH: seen, filling his dwelling, departing and returning; rank 1, waiting). Ezekiel's waters go out from the house only after the glory's return to it (Ezek 43:1-7; 44:4), which this study read as the ground of the source; U0038 stands beside U0430 beneath U0039.

## Prayer at the close

I thanked God for his word and for the work of this day, and prayed that his name be hallowed in it, that what is written here bring no error into the reading of his word, that he forgive what I have done amiss in it, and that his kingdom come and his will be done, in the name of Jesus.
