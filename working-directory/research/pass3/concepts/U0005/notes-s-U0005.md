# Notes of s-U0005 (concept study U0005: The sea, Leviathan and the powers God masters)

Analyst A18 (identifiers s-U0744, s-U0700, s-U0443, s-U0634, s-U0635, s-U0637, s-U0701, s-U0005, as `facts/analysts-of-the-concept-studies.md` lists them). Clone study-04, branch pass3. Date 2027-01-02.

## Prayer at the start

I prayed that I would read what is written of the sea and its creatures faithfully, giving each passage its own words and claiming no more than they say, in fear of the One who sets the sea its bound.

## Why U0005 was taken up after U0701

U0005 was assigned from the order of studies after U0701. It is item 38 of the first group (`council/order/order-of-studies.md`, line 46). No waiting concept bore directly on U0701, so the next concept of the first group was assigned to this clone as a study of its own.

Before starting, I pulled origin/pass3. Review 3 had corrected some of this analyst's earlier records: rv3-d07 on U0701 (Deut 7:1 «ἐξαρεῖ»; John's fact unverified), rv3-d06-005 on U0637, rv3-d05-006 on U0635, and the d07, d06 and d04 corrections of U0443 and U0634. Those corrections are left in place. Their lessons are applied here:
- Each verse is quoted in its own wording.
- The fact of every book used is checked with `sigcount.py`.
- A passage that fails the study's own stated tests on every reading is set apart, not held. A hold names the open bound or reading.

## Instructions read for this study

- `/home/user/tools/studies/U0005.md` in full. It is the same as the assignment of U0701 except for the concept and the list file (`list/w01-entries.md`).
- `instructions/pass3/BRIEF-concept-study.md`; `pass-3-instructions.md` (phase 4, the order of the studies, review); the specification of meaning; `facts/order-of-writing.md` with the reference of facts, and `facts/order-of-writing.json`; the hierarchy of sources.
- `council/register/decisions-review1-*.md`, `decisions-review2-*.md` (d07 rules 1-7), and the review 3 register entries on this analyst's studies.
- The entry (concept-list.md line 3658); `council/order/first-group-d01.md` (the selection of U0005); `second-group-d06.md` (U0367), `second-group-d12.md` and `second-group-review-d05.md` (U0861, U0915).
- Job.P3.concept.17 and H-Job-08 (`source/bible/job/pass3/`); Ps.P3.CON01 (`psalms/pass3/concepts.jsonl`); the records of U0001 and U0093 (the concepts it belongs to), and the mentions of U0005 in U0342 and U0541.

## Signature in the reference of facts

None was needed. `sigcount.py` was run on 2027-01-02, after the pull, for every book whose position the record uses, including those of set-apart and held passages:
- Ten distinct analysts or more: Genesis, Exodus, Deuteronomy, 2 Samuel, Nehemiah, Psalms, Proverbs, Isaiah, Jeremiah, Ezekiel, Daniel, Mark (11), Luke and John (10).
- Signed by A18 under an earlier name: Job, Joshua, Jonah, Amos, Nahum, Habakkuk, Zechariah, Matthew and Revelation.

`order-of-writing.json` was not written.

## How the passages were found (scripts in /home/user/scratch/study-04/u005/, locating only)

- `u700/hsn.py` for the Strong numbers of תַּנִּין, רַהַב, לִוְיָתָן, בְהֵמוֹת and שַׁחַץ → `creatures.txt` (25 verses). The number 930 gave no verse for Behemoth, so Job 40:15 was read directly.
- A search for יָם with verbs of rebuke, bound, drying, striking, stilling and treading → `sea_mastery.txt` (86 verses, many of them boundary lists of Numbers, Joshua and Ezekiel, which are not relevant).
- Passages added by reading: the Job speeches; Ps 18; 29; 46; 77; 93; 96; 104; 107; 114; 148; 2 Sam 22; Amos 5:8; 9:3; 9:6; Jonah 1; Isa 5:30; 17:12-13; 43:16; 44:27; Jer 6:23; 50:42; 51:34-42; Ezek 29; 32; Dan 7; Exod 7; 14; 15; Josh 4:23; Neh 9:11; the Gospel accounts of the storm and of the walking on the sea; Luke 21:25; Jude 13; Rev 12; 13; 20; 21.
- `pid.py` and `lk.py` → `lk.txt` (63 passages: matrix links, links.jsonl and queue.jsonl, every form). No U0005 link or queue line existed before this study.
- `pv.py` → `texts1.txt`, `texts2.txt`, `texts3.txt`. `lxx.py` for Rahlfs. The macula-hebrew TSV for the Qere: Job 9:13; 26:12; 40:17; 41:4; Ps 77:20; Jer 51:34; Ezek 29:4. The SBLGNT apparatus for Matt 8:27; 14:25; Mark 4:41; Luke 8:24; 21:25; John 6:18; Rev 12:9; 20:2.
- Outside texts:
  - The branch files 1En.js, 2Esd.js, PrMan.js and Sir.js. The Greek of PrMan was quoted from Rahlfs Odes 12:3, and that of Sir 43:23 from Rahlfs, because the branch's text differs.
  - Rahlfs PsSol 2:25, 29.
  - The Sefaria Targum of Psalms 89, in the library.
  - The library's BDB XML for רָגַע.
  - Not in the library (INDEX.md and `working-directory/sources/` checked): an edition of the Ugaritic texts, and Heiser. Both are marked citation needed.

## Table of the tests (T1 the sea or a named creature shown as a power; T2 God acts on it)

| Passage | T1 | T2 | Result |
|---|---|---|---|
| Job 7:12; 9:8; 9:13; 26:10-13; 38:8-11; 40:15-19; 40:20-24; 40:25-32; 41:1-4; 41:5-13; 41:14-21; 41:22-26 | yes | yes (in the speech of YHWH, set beyond every power but his, at 40:20-41:21) | counted (12) |
| Job 3:8 | yes | no (men rouse Leviathan) | held by the merged record; fails; H5 |
| Gen 1:21; Ps 104:25-26 | yes (named) | yes (made, formed) | counted |
| 2 Sam 22:16; Ps 18:16; 104:6-9; 106:9; Isa 50:2; Nah 1:4 | yes | yes (rebuke) | counted |
| Ps 65:8; 89:10-11; 93:3-4; 107:25-29; Jonah 1:4; 1:11-15 | yes | yes (stills, rules, hurls) | counted |
| Ps 74:13-15; Isa 27:1; 51:9-10 | yes (named) | yes (crushed, pierced, slain) | counted |
| Ps 77:17-20; 114:3-6 | yes (see, writhe, flee) | yes (before him) | counted |
| Prov 8:29; Jer 5:22 | yes | yes (bound) | counted |
| Isa 51:15; Jer 31:35 | yes (waves roar) | yes (stirs or stills, D1) | counted |
| Isa 11:15; 44:27; Hab 3:8-15; Zech 10:11 | yes (struck, commanded, trodden) | yes | counted |
| Ezek 29:3-5; 32:2-4; Jer 51:36; Isa 17:12-13 | on reading (a) only | yes | held (B1, H2) |
| Matt 8:23-27; Mark 4:35-41; Luke 8:22-25; Matt 14:22-27; Mark 6:45-52; John 6:16-21 | yes | on reading (a) only | held (B2, H3) |
| Amos 9:3 | on reading (a) only | yes | held (B3, H4) |
| Ps 29:3, 10; 33:7; 95:5; Amos 5:8; 9:6 | no | | set apart |
| Exod 14:21; 15:8, 10; Ps 66:6; 78:13; 136:13; Josh 4:23; Neh 9:11; Isa 43:16; Jer 51:42 | no (route or instrument) | | set apart |
| Ps 46:3-4; 96:11; 98:7; 148:7; Isa 5:30; Jer 6:23; 50:42; Luke 21:25; Jude 13 | yes or no | no | set apart |
| Ps 87:4; Isa 30:7 | | no (a name only) | set apart |
| Exod 7:9-12; Deut 32:33; Ps 91:13; Job 28:8; Jer 51:34 | no | no | set apart |
| Dan 7:2-3, 11; Rev 13:1; Rev 12:7-9; 20:2; 21:1; Matt 14:32-33 | no | | set apart (H6 for the dragon and the beasts) |

## Checks before the queue lines were appended

- `heb_fix.py` was run on the record, handed-on.jsonl and the preview. The record had 369 words in another code-point order, all put in the edition's. The words left "not in edition" are the Qere forms, the lexical forms of section 3, the entry's term בְּנֵי־שָׁחַץ and the Aramaic of the Targum.
- The Targum span was replaced by the library file's own code-point order and then found verbatim.
- `u634/qchk2.py`, run after the "(Ketiv; Qere ...)" notes were removed: every Hebrew and SBLGNT span was found in plain.md with its sigla. The quotes not found there are of Rahlfs, the apparatus, the Targum and the branch's Sirach.
- `bchk.py`: every Rahlfs quote was found. The only Greek not found is the apparatus lines and the branch's «καὶ ἐφύτευσεν αὐτὴν Ἰησοῦς», which is quoted only to show that it differs from Rahlfs.
- No word mixes Latin or Greek with Hebrew letters.
- Each of the 11 queue files ended with a newline and had no line of this study. 33 lines were appended once in 11 books: 32 concept links and one line for the merged record. The diff has insertions only, and every queue file parses.

## Prayer at the close

I prayed in thanks to the One who stills the roaring of the seas, and for those in distress on the waters of their lives, that they may cry to him and find the storm made still.
