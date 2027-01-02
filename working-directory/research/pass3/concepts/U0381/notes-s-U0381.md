# Notes of s-U0381: concept study U0381 (Shame and reproach removed)

Analyst s-U0381, clone `/home/user/analysts/study-02`, branch `pass3`. Date 2027-01-02 (UTC). These notes are kept so that the work can be resumed exactly.

## Why U0381 was taken up after U0379

This analyst worked before as s-U0013, s-U0027, s-U0022, s-U0014, s-U0020, s-U0130 and s-U0379. At the close of U0379 (YHWH's people and inheritance, their reproach and its return), the analyst named U0381 as the waiting concept on which that reading bears most directly. The council decided the two are distinct and overlap at Joel 2:19, 26-27 and Neh 2:17; 6:16 (d06 Q16). The U0379 study had read every passage that U0381's entry and records cite (Joel 1:11-12; 2:17, 19, 26-27; Zeph 2:8; 3:11, 19; Isa 25:8; 54:4) and had drawn the line between reproach heaped on the people by others and shame of other kinds. The coordinator assigned U0381 to this analyst on that ground (order of studies, line 202). The study is done as a study of its own, from U0381's entry and its records; the U0379 record is a point of comparison, not a foundation.

## Prayer at the start (06:56 UTC)

Prayed in secret, with thanks, for wisdom to read what the text says of the shame that YHWH takes away from his people, and to add nothing to it and carry nothing over from the study before.

## Read first (06:55-06:56 UTC)

- `/home/user/tools/studies/U0381.md` in full. The brief, the Pass 3 instructions (from "Web sources" to the end, with phase 4, "The order of the concept studies", "Review of the concept studies" and "Reference of facts") and the specification of meaning (sections "Expressions and idioms" to "Across languages and corpora") had been read in full at 06:05-06:13 for U0379 this same session; they were not changed since (git pull at 06:55 brought no change to working-directory/instructions/).
- The entry of U0381 (concept-list.md, 115.3.3.6) in full, with its three open disagreements; the order of studies line 202.
- The merged records Joel.P3.concept.19 and Zeph.P3.concept.21 by exact id, and Zeph.P3.concept.14 and 15, for the entry's note 3.

## Log
- 06:56-06:58: Read the 354 verses of the first locator (hits.txt, scratch u0381) in context. Most are other words that share the letters (לְבוּשׁ, יָבֵשׁ, אִישׁ־בֹּשֶׁת, חָפַר "dig", אָכְלָם, כְּבָשׂ). The rest were sorted by reading into the classes of record section 7.
- 06:58-06:59: The first locator lacks חֶרְפָּה, the Hithpolel, and the defective spellings (יֵבוֹשׁ, אֵבוֹשָׁה, תְּבִישֵׁנִי, הֱבִישׁוֹתָ). locate2.py lists the 109 verses of חרפ. A targeted pass found 34 more verses, among them Isa 29:22 «לֹא־עַתָּה יֵבוֹשׁ יַעֲקֹב» (counted), Ps 25:2; 31:2; 71:1; 119:31, 116 (one person) and Ps 44:8 (enemies).
- 06:59: Read d06 Q16 in the entry (concept-list.md 115.3.3.6) and the U0379 record's treatment of the shared passages. U0379 is a point of comparison only.
- 06:59-07:00: Tests fixed: A (whose shame), B / B2 (removed by YHWH, in the passage or in the same word in the same book), C (the words). They were applied to every candidate by reading. 25 entries counted. Zeph 2:8 is held but fails B. Neh 2:17 fails B and 6:16 fails C; both are handed on.
- 07:00: Matrix blocks found for each entry (mx.py). Relations checked in the matrix, links.jsonl and queue.jsonl (chk.py): Rom 9:33; 10:11; 1 Pet 2:6 → Isa 28:16 held; Ezek 36:30 → Joel 2:19 held; Joel 2:27 → Deut 4:39 held, with Isa 45:5 as an observation (Joel.P3.obs.8). No links stand for Zeph 3:11 / Isa 54:4 or Jer 14:4 / Joel 1:11: left as observations and handed on.
- 07:00: Rahlfs read for Isa 28:16; 54:4; 61:7; 45:17; 49:23; 29:22; 25:8; Joel 1:11-12; 2:17, 19, 26-27; Zeph 3:11, 19; Ps 21:6; 24:3; 33:6; 36:19; Ezek 39:26; Isa 50:7; Josh 5:9 (JoshB). Divergences are in record section 8. Note: Joel 1:11 LXX «ἐξηράνθησαν» against 1:12 «ᾔσχυναν».
- 07:01: Targum Jonathan on Isaiah 28 and on Zephaniah 3 were not in INDEX.md. Both were downloaded in full from sefaria.org into the library (HTTP 200 each) and entered in INDEX.md at 07:01. The index was re-read after 11 seconds, and both lines were present.
- 07:02: Order-of-writing facts: Josh, Ps, Isa, Joel, Zeph, Ezek, Neh, Rom, 1Pet and Jer each have 10 signatures, so no signing is needed. Isaiah (to 681) and Joel (from 697) overlap, so no Joel → Isaiah link. Zephaniah (from 640) is after both.
- 07:02-07:04: rows.tsv, held.txt, linkmap.txt, links.json and table.md built in scratch (u0381). The scripts locate words and blocks and print; every entry, span and basis was decided by reading. 21 queue lines, 4 entries held.
- 07:04-07:08: record.md and handed-on.jsonl written (HO-U0381-01..05). quotecheck: every Hebrew and SBLGNT quote was found verbatim. The 15 not found are Rahlfs, Targum and apparatus quotes, each checked by hand against the printed text. BDB (library XML) was searched for Ezek 39:26 and has no reference; citation needed.
- 07:08: The 21 queue lines were appended (appendq.py), one JSON object per line, in 7 books. git diff shows only additions, each with phase "concept study U0381" and analyst s-U0381.

## Closing prayer

07:08 UTC: Prayed in secret, with thanks, that what is recorded here of the shame YHWH takes from his people says no more and no less than the text, and that the matters handed on are put plainly to those who will decide them.

## To resume

Everything is committed. If a later step is needed, the scratch files are in /home/user/scratch/study-02/u0381/ (rows.tsv, held.txt, linkmap.txt, links.json, table.md, parts/). The record is assembled as parts/head.md + table.md + parts/tail.md.
