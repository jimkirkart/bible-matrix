# Notes of s-U0701 (concept study U0701: Eternal destruction from the face of the Lord)

Analyst A18 (identifiers s-U0744, s-U0700, s-U0443, s-U0634, s-U0635, s-U0637, s-U0701, as `facts/analysts-of-the-concept-studies.md` lists them). Clone study-04, branch pass3. Date 2027-01-02.

## Prayer at the start

I prayed for a true and humble reading of what is written of the end of those who do not know God, and that it be weighed with fear and not with ease.

## Why U0701 was taken up after U0637

U0701 was taken up after U0637 because the joint stage of the concept council set the two apart as "a different image of the end": g09 did not merge its entry g09 2.2, now U0701, with U0637. The U0637 study had just read the images of the end of the ungodly that stand between the two. Those are the gloom kept (Jude 13; 2 Pet 2:17), the outer darkness (Matt 8:12; 22:13; 25:30), the wicked man's darkness in Job (15; 20) and "for ever" in Ps 49:20, with 1 Enoch, Wisdom and Josephus. It had also handed on (U0637 H4) the relation of U0637 to U0701. The U0637 record named U0701 for that reason, and the coordinator assigned it to this clone as a study of its own (order of studies, item 125).

## Instructions read for this study

- `/home/user/tools/studies/U0701.md` in full. It is the same as the assignment of U0637 except for the concept and the list file (`list/w10-entries.md`).
- The brief, the Pass 3 instructions and the specification of meaning are unchanged since 3e7ee0ec. They were read in full for the earlier studies of this analyst in this session.
- The rules of the reviews (decisions-review1-*, decisions-review2-*, with d07's rules 1-7).
- `facts/order-of-writing.md` (the entries of the books used) and `facts/order-of-writing.json`.
- The entry at 283, with its short entry at 224.1.1.12; the merged record 2Thess.P3.concept.02, with 2Thess.P3.concept.01, expr.2, expr.3, ws.38 and H-10. The links of 2Thess.1.5b, 2.1b, 2.5b, 2.9b in matrix.md, links.jsonl and queue.jsonl (u701/lk.txt). The synopsis Ps.P3.SYN.0040 of Ps.9.4a.

## Signature in the reference of facts

- Obadiah (used for Obad 10): four distinct analysts and none from A18. Verified: Obad 1, 10-14 (WLC); Seder Olam Rabbah 20 (library, Sefaria, Hebrew, public domain): «חזון עבדיה ... אימתי היתה מלחמה זו, בימי אמציה». Signed as s-U0701 at 09:36 UTC. Commit 641f0c19: pulled before, pushed at once.
- The file's existing ending (a trailing newline) was kept, as the coordinator directed. The check was that the file equals json.dumps(indent=1, ensure_ascii=False) followed by its own ending.
- Not signed: 2 Thessalonians, 1 Thessalonians, Job, Joshua, Nahum, Amos, Matthew, Romans, 1 Timothy, 2 Peter and Revelation were signed by A18 under earlier names. The other books used have ten distinct analysts or more.

## How the passages were found (scripts in /home/user/scratch/study-04/u701/, locating only)

- lxxgrep.py over the CCAT Rahlfs text: verses where the lemmas ἀπό and πρόσωπον stand together. That gave 307 verses; 53 of them also have a lemma of destroying (ὄλλυμι with its prefixes, ὄλεθρος, ὀλεθρεύω, ἀπώλεια, ἀφανίζω, αἴρω, ἀφανισμός): u701/apoprosopou_destr.txt.
- A locator of ὄλεθρος in Rahlfs: 23 verses (u701/olethros.txt), where ὄλεθρος with αἰώνιος is only at 4 Macc 10:15. The script drops some words of compound forms from its printed line. The texts quoted were printed again with lxx.py.
- In plain.md, ἀπὸ προσώπου in the New Testament (2 Thess 1:9; Acts 3:20; 5:41; 7:45; Rev 6:16; 12:14; Rev 20:11 with the article). Also ὄλεθρος (1 Cor 5:5; 1 Thess 5:3; 1 Tim 6:9; 2 Thess 1:9) and ὁ υἱὸς τῆς ἀπωλείας (John 17:12; 2 Thess 2:3).
- The Hebrew passages were read in plain.md: Ps 9; 21; 34; 37; 52; 68; 73; 92; Job 20; Obad 10; Isa 2; 11; 66; Jer 4; Nah 1; Dan 12; Mal 3. They are the verses where a verb of perishing stands with מִפְּנֵי or פָּנֶיךָ, or with a word of "for ever", for the wicked. u701/texts.txt.
- pid.py for every passage named in the record, checked (six first guesses corrected before commit).

## Table of the tests (T1 those God judges; T2 destruction; T3 eternal; T4 from the face of the Lord)

| Passage | Matrix | T1 | T2 | T3 | T4 | Result |
|---|---|---|---|---|---|---|
| 2 Thess 1:9 | 2Thess.1.5b | yes | yes | yes | yes | counted, merged record |
| 2 Thess 2:3, 8, 10 | 2Thess.2.1b, 2.5b, 2.9b | yes | yes | no | 2:8 in a sense | counted as the Includes name them (qualification recorded) |
| Ps 9:4-7 | Ps.9.4a | yes | yes | yes | yes | counted, link queued (outside Books, H2) |
| Job 20:7; Ps 92:8; Obad 10; Isa 66:24 | | yes | yes | yes | no | set apart (H3) |
| Ps 68:3; 21:10; 34:17; Jer 4:26 | | yes | yes | no | yes | set apart (H3) |
| Isa 2:10-21 | Isa.2.10a; 2.19a | | no | no | yes | set apart; taken up by 2 Thess 1:9 |
| Matt 25:41, 46 | Matt.25.31b | yes | no (fire, punishment) | yes | ἀπ’ ἐμοῦ | set apart (H4) |
| Matt 7:13, 23; 10:28; Rom 9:22; Phil 1:28; 3:19; 1 Thess 5:3; 1 Tim 6:9; Heb 10:39; 2 Pet 3:7; Rev 17:8 | | yes | yes | no | no | set apart |
| Rev 6:16; 14:10-11; 20:11-15; Dan 12:2; Mal 3:19; Nah 1:9; Isa 11:4; John 17:12; Acts 3:20 | | | | | | set apart (see record) |

## Checks before the queue lines were appended

- heb_fix.py on the record, handed-on.jsonl and the preview. Then u634/qchk2.py and bchk.py: every quote not found in plain.md was of Rahlfs (which bchk finds), of the apparatus or of an outside text. One quote of Isa 66:24 was corrected to the printed form, and two others to the printed sigla and wording (Rev 14:10; 2 Thess 1:5).
- No word mixes Latin and Greek or Hebrew letters.
- Each queue file ended with a newline and had no line of this study. 4 lines were appended once in 3 books. The diff has insertions only, and every queue file parses.

## Prayer at the close

I prayed in thanks, and for mercy on all who hear of this end, that they may turn while it is still the day.
