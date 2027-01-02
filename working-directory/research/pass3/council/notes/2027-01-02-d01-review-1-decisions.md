# Notes of d01: decisions on the registers of review 1 (d05, d09, d12)

Member d01 of the standing council, 2027-01-02. Assignment: `/home/user/tools/council/decide1-d01.md`. Decisions: `../register/decisions-review1-d01.md`.

## Prayer

I prayed to the Lord, in the name of Jesus and with thanksgiving, for wisdom to read His word for what its authors meant, for forgiveness of what I have done amiss in this work, and that whatever I decided wrongly be corrected by others so that no error enters His word. I did not pray at the start of the work as the preamble directs: I began reading before praying, and I record the omission here as it happened.

## How I worked

1. I brought the clone up to date (`git pull --rebase origin pass3`). Then I read in full the Pass 3 instructions (phase 4, "Review of the concept studies", "How Scripture is read", "Links", "The matrix", "Reference of facts"), the specification of meaning, and the reviewers' assignment (`review1-d01.md`), which defines a register entry.
2. I read the three registers, d05 (7 entries), d09 (3) and d12 (9), and the review d05 wrote. For d09 and d12 I read the parts of the reviews that the entries cite. I read the other nine registers in full, to find entries of the same kind: links on one word or a stock phrase (d02-001, d03-001 to -003, d04-001, d07-003, d08-001, -002, -004, d10-001); direction between overlapping books (d02-006, d08-003, -005); records that close what the list or the text leaves open (d03-004, d06-003, -004, -007, d07-002); and concept links without a basis in the passage (d01-003, -005, d02-003, d06-002, d11-001).
3. For each entry I read the places of the study's record that it names, the study's notes where they bear on it, the handed-on matters, the concept's entry where the entry asks for the list, and the queue lines it names. I read the passages in the compact text: Prov 2:16-19; Judg 2:1-5, 20-21; Neh 9:12, 17-21; Ps 78:14; 99:7; 105:39; Isa 63:11-14; Ezek 22:15-16; Isa 1:4; 29:23; 2 Sam 12:14; Ezek 20:39-41; 28:25; 36:20-23; 39:25-27; Lev 22:31-32; Zech 1:12-17; Joel 2:17-19; 4:1-2; Ezek 36:5-6; Num 18:1-8, 20-21, 26-29; Neh 10:38-39; 12:44-47; 1 Cor 9:7-14; 10:18; Isa 61:10; Rev 21:2, 9-10; Judg 8:18-21; 1 Sam 20:3; 25:34; Dan 4:26-34. For U0801, U0052, U0535, U0177 and U0345, and for the Matthew, Luke and Revelation passages, I read the record's own quotations against their context in the record. I also checked the reference of facts for its rule on overlapping books.
4. A script of mine, kept in `/home/user/scratch/council-g01/decide1/`, did three things: it printed verses, it inserted my notes at the places named, and it appended the queue lines. It judged nothing. Every decision was made by reading.
5. I decided the rules first, once each, and then applied each to every entry of the three registers it governs (the decisions file, "Rules decided").
6. Entries that would change the concept list are recommended only, and marked for jim. Entries that turn on a reading the text leaves open are not closed. For those, the readings are in the record and the matter is in `handed-on.jsonl`.

I changed no concept list, register or review. I signed and corrected no fact: the one rule that touches the reference of facts (rule 3) rests on the reference's own stated rule, not on the value of any book's date.

## Entries that were hard to decide

- **rv1-d05-001 and -002 (Prov 2:17; Judg 2:1).** I weighed whether the study's "settled" could stand as the better reading. In each verse one reading has the nearer context (the parallel "companion of her youth"; 2:2 and 2:20). But the other reading has wording of its own in the same verse (the genitive and the verb of Deut 4:23; the land "I swore to your fathers"). The instructions forbid resolving such a matter by preference, so I did not close it, though I lean to the study's reading in both.
- **rv1-d05-003 (Neh 9:19).** The test had to separate a retelling that adds the concept's own words from one that only repeats the event. Neh 9:19 «לֹא עֲזַבְתָּם» is the words of Deut 31:6, 8. It stands in a prayer about YHWH's compassion, and other studies link it for that (U0279, U0525). I counted it here as well, because the words are the concept's own.
- **rv1-d05-007 (קִנֵּא לְ).** The construction is rare (four verses), and Zechariah and Joel share the order of plea, jealousy and answer. I went back and forth on it. What decided me is that the construction is not Joel's alone (Ezek 39:25), and that nothing else in Zech 1:12-17 repeats Joel's words. The rule had to be one that holds for the other registers' cases as well.
- **rv1-d09-002 (Luke 1:46-55).** Luke 1:50's reach "to generations and generations for those who fear him" is near the "thousands" of Exod 34:7 through Ps 103:17. It could be read as a second member and not only ἔλεος. I applied the study's own rule: the only wording that joins the song to the proclamation is the removed link to Ps 103:17 and the oath clause of Mic 7:20, and neither is the proclamation's own words.
- **rv1-d09-003 (U0535).** The entry groups Luke 6:37-42 with the disclosure passages. I judged it otherwise: its passive "you will not be judged" is the same ground the study accepts for Matt 7:1. So I recommended moving only the fifth group.
- **rv1-d12-004 (U0305).** The rule was clear. Applying it took a reading of each "Harlotry" passage. Hos 4:12 (the idiom of Num 5:19) and Hos 6:7 (בָּגְדוּ, which the record itself reads as the wife's treachery at Hos 5:7) show the wife's side in their own words. Jer 2:20-25 stands in one oracle with the bride of 2:2. I kept these four in U0305. Hos 9:1 («זָנִיתָ מֵעַל אֱלֹהֶיךָ», with «אֶתְנָן» as in 2:14) was the nearest of those withdrawn. I judged that "a harlot's hire" is the harlot's and not the wife's, and withdrew it.
- **rv1-d12-008 (Dan 4:27).** The title «בָּבֶל רַבְּתָא», which Revelation takes up, pulls toward the concept. But the concept is the city's pride and fall, and in Dan 4 the king boasts and the king is humbled, while the city stands. I kept the title as a recorded relation and did not count the passage.
- **rv1-d12-006 and -009 (disclosure).** The work here was to separate what the record must do (set the first hearers' understanding apart from the later take-up, in the later text's words), which I applied, from what the text leaves open (whether the take-up discloses meaning or reach), which I handed on. Both halves of each entry are in the record now.

## Matters for the memory of the project

None beyond what the decisions file records.
