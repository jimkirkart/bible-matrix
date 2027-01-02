# Notes of s-U0280: concept study U0280, God and not man, the Holy One in your midst

Analyst: s-U0280 (Claude Opus 5.5). Date: 2027-01-02. Clone: /home/user/analysts/study-11, branch pass3. Scratch (outside the repository): /home/user/scratch/study-11/ and its folder u280/.

## Prayer at the start

I prayed at the start of the study for wisdom to read these passages as their authors meant them, that the work be guided by the Holy Spirit and done without error or any change to God's word, asking in the name of Jesus and giving thanks.

## What was read first

1. The assignment (/home/user/tools/studies/U0280.md), the brief (BRIEF-concept-study.md), the Pass 3 instructions in full (with phase 4, "The order of the concept studies" and "Review of the concept studies"), the specification of meaning, and the reference of facts (order-of-writing.md and .json).
2. The entry U0280 at 21.1.2.2.1.2 of the concept list, and its mention at 28.9 (beneath U0064, one member only). The parent U0279 at 21.1.2.2.1.
3. The merged record Hos.P3.concept.9 (hosea/pass3/concepts.jsonl, line 9), with Hos.P3.title.4, Hos.P3.sense.13, the Hosea structure record (Hos.P3.struct.1), the Hosea analyst's notes and running log on 11:8-9 and 12:1.
4. The selection of U0280 for the first group (order/first-group-d05.md).
5. The finished records of U0279, U0185, U0022, U0027, U0039 and U0052 where they touch Hos 11:9, Num 23:19 or 1 Sam 15:29, so that this study neither repeats nor contradicts them without saying so.

## How the other passages were found

- By reading, from knowledge of the text: every place where Scripture sets God against man (or God's thoughts, ways, hand or reckoning against man's) and makes the difference bear on how God acts.
- A locating script (u280/hebco.py, macula-hebrew TSV) listed the 227 Old Testament verses that hold a word for God (אֵל, אֱלֹהִים, אֱלוֹהַּ, יהוה), a word for man (אִישׁ, אָדָם, אֱנוֹשׁ, גֶּבֶר, בָּשָׂר) and a negation (לֹא, אַל, אַיִן). Every verse was read; most are not about the antithesis at all. The list misses passages where God is named by a pronoun or a title (1 Sam 15:29, Job 9:32, Job 10:4-5, Isa 55:8), which were read from knowledge of the text.
- lem.py (macula-greek TSV) listed the 55 New Testament verses with θεός or κύριος, ἄνθρωπος and a negation or ἀλλά. Every verse was read.
- The scripts located words only. Every judgement of what a passage shows was made by reading the passage in its context.

## Tests applied to every passage counted

- T1. The passage sets God against man: it names man (אִישׁ, אָדָם, בֶּן־אָדָם, אֱנוֹשׁ, בָשָׂר; ἄνθρωπος), or the human party addressed ("your thoughts", "like you"), over against God.
- T2. The difference is the stated ground of how God acts or does not act toward people, or the text sets what a man does against what God does and shows God acting otherwise (the basis is then "shown").
- T3. The act concerns God's dealing with people's guilt or with his word to them: his anger and his sparing, his mercy and pardon, his word or purpose kept unchanged, his reckoning of the time of judgement. A difference only of power, of knowledge or of perception does not meet T3.

A passage meeting all three is counted. A passage meeting T1 and not T2 or T3 is recorded as read and not counted, in one of the groups of section 2 of the record, and the question whether such passages belong is handed on (H2).

## Passages counted (12) and where each meets the tests

| Entry | T1 | T2 | T3 |
|---|---|---|---|
| Job 10:4-7 | «הַעֵינֵי בָשָׂר לָךְ ... כִּרְאוֹת אֱנוֹשׁ ... כִּימֵי אֱנוֹשׁ» | the question's premise grounds «כִּי־תְבַקֵּשׁ לַעֲוֺנִי» | God's searching of guilt |
| Ps 50:21 | «כָמוֹךָ» (the wicked man, 50:16) | «אוֹכִיחֲךָ»: the denial of likeness grounds the rebuke | silence toward sin, then rebuke |
| Num 23:19 | «לֹא אִישׁ אֵל ... וּבֶן־אָדָם» | the ground of «הַהוּא אָמַר וְלֹא יַעֲשֶׂה» | the word of blessing unchanged |
| 1 Sam 15:29 | «כִּי לֹא אָדָם הוּא» | ground of «לֹא יִנָּחֵם» | the word of rejection unchanged |
| 2 Sam 24:14 | «וּבְיַד־אָדָם» | «כִּי־רַבִּים רחמו» (Ketiv; Qere רַחֲמָיו) | mercy in the stroke |
| Hos 11:9 | «וְלֹא־אִישׁ» | «כִּי אֵל אָנֹכִי» | anger not executed |
| Isa 55:7-9 | «וְאִישׁ אָוֶן», «מַחְשְׁבוֹתֵיכֶם» | «כִּי לֹא מַחְשְׁבוֹתַי» grounds «כִּי־יַרְבֶּה לִסְלוֹחַ» | pardon |
| Jer 3:1 (with 3:12) | «הֵן יְשַׁלַּח אִישׁ» | shown: the man may not return (Deut 24:4); YHWH calls her back | return of the faithless wife |
| Jer 14:9 | «כְּאִישׁ נִדְהָם» | the plea rests on the difference and on «וְאַתָּה בְקִרְבֵּנוּ» | sparing asked, refused (14:10-12) |
| 1 Chr 21:13 | «וּבְיַד־אָדָם» | «כִּי־רַבִּים רַחֲמָיו מְאֹד» | mercy in the stroke |
| 2 Pet 3:8-9 | «ὥς τινες βραδύτητα ἡγοῦνται» against «παρὰ κυρίῳ» | the difference explains the delay as patience | judgement held back |
| Rom 3:3-4 | «πᾶς δὲ ἄνθρωπος ψεύστης» | God true, so his faithfulness is not cancelled | his word to Israel |

Passages that fail a test and are recorded as read and not counted are listed in section 2 of the record with the test they fail.

## Links and queues checked

For every counted passage the matrix (prep/matrix.md), the book's pass3/links.jsonl and the book's queue.jsonl were read before any link was called held or any line queued. Findings:
- Hos.11.8a>L0 (→ Deut 29:22) and Hos.11.8a>L1 (→ Num 23:19) hold in Hos.P3.links.hold.
- 1Sam.15.29a>L0 (→ Num 23:19) holds in 1Sam.L.holds.
- 1Chr.21.13a>L0 (→ 2 Sam 24:14) parallel account; Jer.3.1a>L0 (→ Deut 24:1-4) completed (Jer.P3.L.036); 2Pet.3.8a>L0 (→ Ps 90:4) holds; Rom.3.3a>L0, L1 hold.
- Isa.31.1a>L2 (→ Ezek 28) was removed in Pass 3 and replaced by Ezek.L.new.8 (Ezek 28:2, 9 → Isa 31:3). Not a passage of this concept (inverse form).
- No concept link of U0280 stands or is queued on any passage except Hos.11.8a (the merged record). The line of s-U0039 on Hos.11.8a names U0280 only as sharing the span.
- No link joins Hos 11:9 to Deut 6:15 in the matrix, in hosea/pass3/links.jsonl, in deuteronomy/pass3/links.jsonl or in either queue.

## Sources downloaded for this study (into the library, indexed, re-read after ten seconds)

- Targum Jonathan to Hosea 11 (Sefaria API).
- Philo, Quod deus sit immutabilis (First1KGreek, tlg0018.tlg008).
- SBLGNT apparatus of 2 Peter.
No request was refused. The files were first written to /tmp and moved into the library at once; that was a slip against the rule that no temporary copy be made, and it is recorded here. Nothing was kept in /tmp.

## Facts used and signed

Job (4 signatures) and 2 Peter (6) were verified and signed: Job from Bava Batra 14b in the library ("Moses wrote ... the book of Job") with Job 1:1 naming no author; 2 Peter from 2 Pet 1:1, 1:14, 3:1, 3:15-16 and Jerome, De viris illustribus (library copy). The other books used had ten signatures or more. Malachi (7) is named only for the council's observation on Mal 3:6; no order of writing is drawn from it, so it was not signed.

## Stages and commits

1. Reading and locating (this note, the signatures).
2. The record, the queue lines and the handed-on matters.

## What was handed in

- record.md: 12 passage entries in 11 books, one held by the merged record (Hos 11:9).
- 13 lines queued: 11 concept links of U0280 (job, psalms, numbers, 1-samuel, 2-samuel, isaiah, jeremiah 2, 1-chronicles, 2-peter, romans), and on hosea a proposed link Hos 11:9 → Deut 6:15 and a proposed completion of the justification of Hos.11.8a>L1.
- handed-on.jsonl: five matters (H1 U0064; H2 scope and Books; H3 placement and overlaps with U0197, U0512, U0117; H4 Hos 11:9 and Deut 6:15; H5 the tension of נחם).
- Every Hebrew quotation in the record and the queue was checked against the WLC of plain.md by a script that compares wording only, and rewritten with the edition's own code points (the first draft had the points in canonical order, which differs in bytes from the WLC's order). Greek quotations were checked against the SBLGNT of plain.md and the CCAT Rahlfs; the Targum quotations against the Sefaria files. The scripts are u280/fixquotes.py and u280/check.py in the scratch folder.
- A concept that this reading bears on: U0064 (waiting), in part. U0197 and U0512 bear most directly but are assigned.

## Prayer at the close

I prayed at the close of the study, giving thanks for the word read and asking that anything wrongly recorded be corrected and that the work serve the understanding of God's word, in the name of Jesus.
