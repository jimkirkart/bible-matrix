# Notes of s-U0130: concept study U0130 (the inheritance, נַחֲלָה)

Analyst s-U0130, clone `/home/user/analysts/study-02`, branch `pass3`. Date 2027-01-02 (UTC). These notes are kept so that the work can be resumed exactly.

## Why U0130 was taken up after U0020

This analyst worked before as s-U0013, s-U0027, s-U0022, s-U0014 and s-U0020. At the close of U0020 (the land as gift and possession), the analyst named U0130 as the waiting concept that the U0020 reading bears on most directly. U0020 had just read the lot (Num 26:52-56; 33:54; 34; Josh 13-19), the daughters of Zelophehad (Num 27; 36), the redemption of the holding (Lev 25), Naboth's «נַחֲלַת אֲבֹתַי» (1 Kgs 21:3) and Ezek 45-48, and it had handed on the place of the lot (HO-U0020-01). The coordinator assigned U0130 to this analyst in clone study-02 on that ground (order of studies, line 135). The study is done as a study of its own: the passages are read again for this concept, and the U0020 record is a point of comparison, not a foundation.

## Prayer at the start (05:36 UTC)

Prayed in secret for the humility to let the text say what the inheritance is and no more, and for the care not to carry U0020's findings into this study unexamined.

## Read first (05:00-05:36 UTC)

- `BRIEF-concept-study.md`, the Pass 3 instructions, the specification of meaning (Expressions, Concepts, Across languages) and `/home/user/tools/studies/U0130.md` in full, with the section "Points from the first review of the concept studies".
- The U0130 entry (concept-list.md 5.1.5.2) and its line in the order of studies (line 135).
- The three merged records: Josh.P3.concept.2, Mic.P3.concept.8, 1Kgs.P3.concept.29.

## Log
- 05:36-05:40. Read the three merged records by exact id (Josh.P3.concept.2 in joshua/pass3/concepts.jsonl; Mic.P3.concept.8 in micah; 1Kgs.P3.concept.29 in 1-kings) and the entries U0021, U0379, U0422, U0547, U0132 where they touch U0130. U0021 (Levi's portion) has its own finished study; its handed-on item 2 (YHWH as "my portion", Ps 16:5-6 and others) is open. U0111 (the land is YHWH's) has a finished study that counts 1 Sam 26:19, Jer 12:14 and Ezek 46:17.
- 05:40-05:46. Located, by a script that only finds words (scratch `u0130/locate.py`, `ahz.py`), every verse of the 66 books with a form of נחלה/נחל, גורל, חלק, ירשה, אחזה, גבול with סוג, and Greek κληρονομ-, κλῆρος, μερίς: 668 verses with the first list, 75 with אחזה. Read every located verse in its book, in the order of writing, and decided each by the tests written in the record (section 1). Added by reading what no word search finds: Isa 5:8; Mic 2:10; Neh 5:1-13; 2 Sam 9:7; 16:4; 19:30; 2 Kgs 8:1-6; 1 Sam 8:14; Deut 5:21; Gen 48:22.
- 05:46-05:49. Checked each counted passage and each candidate relation in the matrix (`prep/matrix.md`), in the book's Pass 3 link records (`pass3/links.jsonl`) and in the book's `queue.jsonl`, as the first review requires. Every relation the study would have queued is already held, added or queued (1Kgs.P3.L.108 repaired 1Kgs.21.1a>L0 to Num 36:7; Mic.P3.L.20 added Mic 2:5 → Josh 18:8a; Mic.P3.L.3 Mic 2:4-5 → Amos 7:17; Prov.P3.link.a7 and a8; Josh.P3.link.a23 Josh 24:32 → Gen 33:19; Jer.P3.L.174; Ezek.46.16a>L0; Lev.P3.link.r46; Ruth.4.3a>L1 removed; Acts 13:19 → Josh 14:1 queued in acts/queue.jsonl line 7). The study therefore queues no relation line. The U0020 line that repaired 1Kgs.21.1a>L0 was redundant; that was a lapse of the U0020 study (the same kind the review corrected elsewhere), and it is named in the record, section 12.
- 05:49-05:50. Checked INDEX.md before naming any outside source: used the CCAT Rahlfs text, the SBLGNT apparatus of Acts, Josephus (Whiston's English), Targum Jonathan on Joshua 18, Seder Olam Rabbah 20, and Sirach 46 from the apocrypha branch (read-only, git show FETCH_HEAD). BDB and Swete are in the library; the study did not need them.
- 05:51. Verified and signed the facts for Ruth (9 signatures with this one, after the pull) and Joel (8 with this one): Ruth 4:7, 17-22 read in WLC; Joel 1:1 read in WLC and Seder Olam Rabbah 20 «יואל ונחום וחבקוק נתנבאו בימי מנשה» read in the library. Committed and pushed at once (f01e04a2). Obadiah, Ezra, Proverbs, Galatians and Lamentations were signed under earlier names and were not signed again. Job, Esther, Ecclesiastes and Colossians are named in the record only for passages not counted, and no date of theirs is used.
- 05:51-05:56. Built the passage table (scratch `u0130/table.py` formats rows only) and checked the counts: 85 entries, 155 blocks, 11 held, 144 to queue; 68 named, 14 described, 3 shown in an account. Applied the four tests to every entry (record section 3): P72 (1 Kgs 8:36) and P80 (2 Chr 6:27) meet none strictly; they are counted by the entry's inclusion and recorded as such.
- 05:56 (the session's server stopped here and the work was resumed from the files in scratch; nothing was lost).
- 05:57-06:05. Wrote record sections 12-14 and assembled record.md; checked every WLC and SBLGNT quote with `u0027/quotecheck.py` (all found). Checked the Rahlfs quotes by reading the CCAT text again (Deut 19:14; 32:8; Amos 7:17; Mic 2:4, 5; Prov 23:10; 3 Kgdms 20:3, 4, 19; Josh 14:1; 18:6, 10). Read Rahlfs Deut 32:8 «κατὰ ἀριθμὸν ἀγγέλων θεοῦ» and recorded it in HO-U0130-04 and section 8, in place of a "citation needed". Found U0021 item 6 touches P77 and P84; noted it as left with that study. Wrote handed-on.jsonl (HO-U0130-01..04). Pulled (U0115, U0116, U0280, U0512 arrived); no other U0130 line in any queue. Noted U0115 in section 13. Appended the 144 concept-link lines (scratch `u0130/appendq.py`); git diff shows 144 lines added, none removed, each with phase "concept study U0130" and analyst s-U0130.

## Prayer at the close

Prayed in secret in thanks for the text's plain words on the fathers' inheritance, and that what has been left open be judged by the council from the text and not from this study's leaning.
