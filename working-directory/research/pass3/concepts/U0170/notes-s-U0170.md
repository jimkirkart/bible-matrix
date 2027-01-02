# Notes of concept analyst s-U0170

Clone study-06, branch pass3. Date: 2027-01-02.

## Prayer at the start

I prayed that the Father's name be hallowed in this study of the brother, the fellow Israelite, asked for wisdom and for the Holy Spirit's guidance so that nothing be added to or taken from his word, and asked in the name of Jesus, with thanksgiving.

## Why this concept, and after which

I took up U0170 after U0407 (release proclaimed and betrayed). In the U0407 handback I named it as the closest related waiting concept, and the coordinator assigned it to me.

The reason is the text's own. Jer 34 grounds the release in the brother: «לְבִלְתִּי עֲבָד־בָּם בִּיהוּדִי אָחִיהוּ אִישׁ» (34:9), «תְּשַׁלְּחוּ אִישׁ אֶת־אָחִיו הָעִבְרִי» (34:14), «לִקְרֹא דְרוֹר אִישׁ לְאָחִיו» (34:17). The council placed these verses in U0170's Includes (d06 Q12). U0407 queued Jer 34:9 → Lev 25:39-46, the law of the brother who is not to be made to serve as a slave. U0407's merged record Deut.concept.38 is also this unit's merged record. I studied U0170 as a study of its own, from its own entry, its own merged records and its own tests, and did not carry U0407's tests over.

## What I read, and in what order

1. The assignment (`tools/studies/U0170.md`), including "Points from the first review of the concept studies". It is unchanged since my earlier studies.
2. The entry U0170 (concept-list section 70; the same in `list/w03-entries.md`), with its four open disagreements and its contained units U0153, U0171 and U0172. Also the entries U0407, U0092, U0529, U0115, U0791 and U0669.
3. The merged records Deut.concept.38 and Neh.concept.9. Also Neh.ws.10, Neh.exp.21, 2Chr.P3.obs.02 and Deut.rd.20, and the Pass 3 links of every passage counted (printed by `lk.py`).
4. The Hebrew, in context, of every passage in record section 2 and of every passage set apart. These include Gen 37:25-28; 29:14; 2 Sam 19:13; Ps 50:16-20; Job 22:6; Isa 58:7; Exod 2:11-14; Zech 8:17.
5. Rahlfs via CCAT, for the verses listed in record section 11. The SBLGNT of Acts 3:22-26 and 7:23-38, and of the NT passages set apart (Matt 18:15; 1 John 3:17; Jas 2:6, 15; 1 Cor 6:8; 1 Thess 4:6; Rom 9:3; Heb 7:5).
6. The library, after checking `INDEX.md`:
   - Macula Hebrew, for the qere of Neh 5:7, 9.
   - Seder Olam Rabbah 20 and Targum Jonathan on Malachi 1 (Sefaria, already held), to verify the facts of Obadiah and Malachi.
7. My finished studies U0407 and U0115, where they name this unit's passages.

## Searches (scripts locate words only)

- אח and its suffixed forms in the consonantal text of every book's plain.md (`cons.py`; hits in `/home/user/scratch/study-06/ah-hits.txt`, 595 lines). Each hit in a law, a rebuke or an account between Israelites was read and either counted or set apart by the tests. Hits of blood kinship in genealogies and narratives were set apart by the Excludes.
- The Greek ἀδελφ- in Acts and in the NT passages named above.
- «אַחֵינוּ בְּשָׂרֵנוּ» and «אָחִינוּ בְשָׂרֵנוּ»: Gen 37:27 and Neh 5:5 only.

## Decisions

1. **The tests** (record section 1, a to d) were written before the count and applied to every passage read. The count is 54 passages in 15 books (matrix passage blocks). 10 are held by the merged records and 44 are not. A concept line is queued for each of the 44.
2. **Edom is counted by test (d)**, because the entry includes Deut 23:8. Whether it belongs to the unit is handed on (H01), with both options.
3. **Jer 9:3, Isa 66:5, Mic 7:2, Ezek 18:18 and Lev 25:14 are counted on the Hebrew.** Where the Greek lacks the brother or construes the verse differently, the Greek is recorded as a reading (Q04-Q06, Q08). No reading is chosen.
4. **Ps 50:20 and Isa 58:7 are not counted** (D01, D10). Both readings are recorded.
5. **Neh 5:5 → Gen 37:27 and Zech 7:10 → Lev 19:17** are queued as new links with both readings (Q01, Q02). My reading favours the first option of Q01; the matter stays open.
6. **The NT brother in Christ is not counted.** The held links Matt 18:15 → Lev 19:17 and 1 John 3:17 → Deut 15:7 are named and handed on (H05). In Acts, only the passages where the brothers are Israelites are counted.

## Points of the first review applied

- **Sources checked before stating one is not held.** `INDEX.md`, the library and `working-directory/sources/` were checked. No claim in the record is marked "citation needed".
- **Links checked in three places.** Every link named as held, removed or missing was checked in the matrix, in `pass3/links.jsonl` and in the queue of its book. The twelve Deuteronomy matrix links with no Pass 3 ruling are asked to be ruled on (Q03). Deut.18.15b>L0 was already in the queue, and Deut.15.12b>L0, L1 were queued by U0407, so they are not queued again.
- **Quotations checked by script.** Every Hebrew fragment in the record, the handed-on file and the queue lines was located in plain.md (NFD), by `chkq.py`, with a result of 0 unmatched. Every Greek fragment was located in the CCAT text or the SBLGNT, by `chkg170.py`, with a result of 0 unmatched. The script found two phrases set in guillemets that were not the edition's words (the verb חשב with רעה in the record, and a combined form in a queue line). Both were rewritten as plain text. The two quotations of the facts (Seder Olam, the Targum) are from the library, not from plain.md.
- **Concept lines within their passages.** Each concept line's verse lies in the passage block it names, checked against the matrix blocks.
- **Open matters handed on, not closed.** The entry's placements of U0153, U0171 and U0172, and the Edom and NT questions, are H01-H05. The Includes by range and the Books are H06.
- **Ketiv and qere marked.** Neh 5:7, 9. The edition's «יְהוָה» is kept as printed.

## Facts

The facts used are Exod, Lev, Num, Deut, Obad, Amos, Mic, Isa, Jer, Ezek, 2Chr, Zech, Mal, Neh and Acts.
- Mic, Isa and Acts have ten signatures, so none can take another.
- I signed Exod, Deut and Jer earlier as s-U0135; Lev, Num, Amos, Ezek, 2Chr and Neh as s-U0163; and Zech as s-U0162. I did not sign them again.
- **Obad** (two signatures before): verified and signed. The basis is Seder Olam Rabbah, which places the vision of Obadiah «בימי אמציה». I read this in the library's Sefaria text of Seder Olam Rabbah 20. The years are the conventional reckoning of Amaziah's reign.
- **Mal** (eight signatures before): verified and signed. The basis is the Targum's identification of the messenger with Ezra. I read it in the library's Targum Jonathan on Malachi 1:1: «בְּיַד מַלְאֲכֵי דְיִתְקְרֵי שְׁמֵיהּ עֶזְרָא סַפְרָא». The years are reckoned from Ezra 7:7-8 (the seventh year of Artaxerxes) and Neh 8:1-2; 13:6 (the thirty-second year), which I read in plain.md.

## Changes queued

52 lines in 15 queue files (record section 9): Q01-Q08 and 44 concept lines. No line changes another line.

## Refusals

None.

## Where to resume

The study is complete. If it is reopened:
- The record is `record.md`.
- The scratch scripts are in `/home/user/scratch/study-06/`:
  - `q170.py` (queue) and `h170.py` (handed-on);
  - `chkq.py` and `chkg170.py` (quotation location);
  - `lk.py` (link records of a passage);
  - `cons.py`, `lxx.py` and `beta.py`.

## Prayer at the close

I gave thanks for the study completed, asked forgiveness for any error in it and that the work bring no error into his word nor alter it, in the name of Jesus.
