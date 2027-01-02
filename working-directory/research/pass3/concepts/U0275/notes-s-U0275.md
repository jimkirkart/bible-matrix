# Notes of s-U0275: concept study U0275, Return to Egypt and the new exodus

Analyst s-U0275 (A01 in facts/analysts-of-the-concept-studies.md). Clone study-02, branch pass3. Date 2027-01-02.

## Why U0275 was taken up after U0159

This analyst worked before under the identifiers s-U0013, s-U0027, s-U0022, s-U0014, s-U0020, s-U0130, s-U0379, s-U0381, s-U0340, s-U0382, s-U0274 and s-U0159. At the close of U0159 (scattering among the nations and gathering home), the analyst named U0275 as the nearest waiting concept, for three reasons:
- U0275's entry carries the open question, left by the project director for the concept study, whether it is one concept with U0159. HO-U0159-03 handed on the evidence found on the U0159 side.
- U0275's passages (Hos 2:16-17; 8:13; 9:3, 17; 11:5, 11; 12:10) and Deut 28:68 had been read in context for U0159, and were held there.
- The circle among the placements of U0159, U0275 and U0301 waits on that answer.

The coordinator assigned U0275 to this analyst on that ground. HO-U0159-03 stays with the standing council, and this study does not close it. It records what U0275's own passages show and joins HO-U0159-03.

## Opening prayer

10:47 UTC: Prayed in secret, asking to read what YHWH says of Egypt, the way back and the wilderness as he says it, to keep apart what the text keeps apart, and to leave open what it leaves open.

## Read first (10:43-10:47)

- git pull at 10:43. Review 3 has entered registers on earlier studies of this analyst: rv3-d05-007 and -008 on U0159, and entries on U0274, U0382 and U0340. The corrections it made in those records were left in place, and its two U0159 matters were read as lessons: apply the bound with a contained concept alike, and treat narrated returns alike.
- /home/user/tools/studies/U0275.md in full (77 lines). It differs from U0159.md only in the concept and the list file (w05).
- git log shows no change to working-directory/instructions/ after commit 3e7ee0ec (01:58).
- The review rules: those read earlier this session, and decisions-review2-d07.md (rules 1-7), read now.
- The entry (concept-list.md 4.3.3.6.2) with its Includes, Excludes, Contains (U0276 [recorded]; U0159 [disputed]) and its six open disagreements, including the open question (a)/(b)/(c). Also the entries U0276 and U0922.
- The merged record Hos.P3.concept.11 in full, with Hos.P3.sense.10 and H-Hos-08, the Hosea hold on 8:13 and 9:3 against 11:5.
- No study of U0275 existed before this one, and no queue line names U0275.

## Log
- 10:47-10:49: Candidates read in context: the Hosea passages on Egypt, Assyria, the wilderness and the tents; Deut 17:16; 28:68; Exod 13:17; 14:12-13; Num 14:3-4; Neh 9:17; Jer 42-44; 2 Kgs 25:26; Isa 11:11-16; 27:12-13; 52:4; Zech 10:10-11; Ezek 20:35-36; Mic 7:12-15; Amos 9:7; Lam 5:6; Isa 65:10; Acts 7:39; Matt 2:15. Rahlfs read with beta.py at Hos 2:16-17; 7:16; 8:8, 13; 9:3, 6; 11:1, 5, 11; 12:10; Deut 17:16; 28:68; 2 Esdr 19:17; Rahlfs Jer 49:15; 50:7; 51:28. The OSHB XML read at Hos 2:17 for the pointing «וִּ».
- 10:49: Tests fixed (record section 1): A, the way back to Egypt as judgement; N1, the wilderness or tents again; N2, the return from Egypt; B, his people. The going up from Egypt named only as a pattern is held (the bound with U0922).
- 10:49-10:50: Blocks mapped (mx.py). The merged record holds 7. links.jsonl checked for every link between counted and held passages: Hos.2.16a>L2 (Hos.P3.link.r2) and Hos.11.10a>L1 (Hos.P3.link.r12) are removed; the others hold or are completed (record section 9). H-Hos-08 and Hos.P3.sense.10 read.
- 10:50-10:51: Located by script (loc.py, egypt.txt): 229 verses with Egypt and a verb of going or returning, or the wilderness or a tent beside Egypt, and Αἴγυπτος in the New Testament. Every verse outside Genesis and Exodus was read in the printout; Genesis and Exodus were read for the verses with the return (Exod 13:17; 14:12; 16:3). This added Jer 24:8-9 and Jer 44:7-8 (counted) and Deut 28:27, 60, Amos 4:10, Heb 3:16-19 and Jude 5 (held, HO-U0275-13), and set the classes of section 7.
- 10:49-10:52: rows.py (20 entries written before the search, 22 after it), exact.py, gen.py (15 link lines with the Books and disputed-containment notes); the record built from head.md, table.md and tail.md; quotecheck run. One quotation was corrected (Jer 42:17 «לָבוֹא»). The quotations it does not find are the Rahlfs forms, the XML form «וִּ/כְ/י֖וֹם», and the merged record's text term quoted as the error it is.
- 10:52: handed-on.jsonl written (HO-U0275-01 to -13) and checked; one count corrected in HO-02 (15 of 22).
- 10:53: 17 lines appended to 6 queue.jsonl files (15 concept links; the Hos 8:13 cross-language line; the correction of the text term in Hos.P3.concept.11). git diff --numstat shows additions only, and every line parses as JSON. Committed.
- HO-U0159-03 was not closed. HO-U0275-01 reports this concept's passages on both sides and joins it, as the coordinator directed. The corrections made by review 3 in earlier records were left in place.
- No tool or permission check refused an action.

## Closing prayer

10:54 UTC: Prayed in secret, giving thanks that the God who brought Israel out of Egypt says he will bring his sons home again from it, and asking that what is held open here be decided by the text and not by the one who held it.

## Resume note

The study is complete. Record: record.md. Handed-on matters: handed-on.jsonl. Scratch, outside the repository, in /home/user/scratch/study-02/u0275/:
- the entries: rows.py, rows_exact.json and table.md;
- the queue lines: gen.py, links.json and qlines.txt;
- the handed-on writer: ho.py;
- the locator: loc.py and egypt.txt;
- the record parts: head.md and tail.md.
