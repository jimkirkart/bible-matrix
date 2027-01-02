# Notes of s-U0379: concept study U0379 (YHWH's people and inheritance: pleaded before him and before the nations, their reproach and its return)

Analyst s-U0379, clone `/home/user/analysts/study-02`, branch `pass3`. Date 2027-01-02 (UTC). These notes are kept so that the work can be resumed exactly.

## Why U0379 was taken up after U0130

This analyst worked before as s-U0013, s-U0027, s-U0022, s-U0014, s-U0020 and s-U0130. At the close of U0130 (the inheritance: the land allotted by lot), the analyst named U0379 as the waiting concept on which that reading bears most directly. The one Hebrew word נַחֲלָה carries both ideas; the council joined the land sense into U0130 and left the people as YHWH's own inheritance here (reconcile-r1 section 1 (M1)). The passages that U0130's merged records hold for the people's sense (Mic 7:14, 18; 1 Kgs 8:51, 53) are named in this entry, and U0130's record (section 3) drew the line between the two senses. The coordinator assigned U0379 to this analyst on that ground (order of studies, line 54). The study is done as a study of its own, from U0379's entry and its records; the U0130 record is a point of comparison, not a foundation.

## Prayer at the start (06:13 UTC)

Prayed in secret for wisdom to read what the text says of YHWH's people as his own and of the reproach that falls on his name, without carrying in what U0130 found, and for thanksgiving for his word.

## Read first (06:05-06:13 UTC)

- `/home/user/tools/studies/U0379.md` in full, with "Points from the first review of the concept studies" (Swete is at `working-directory/sources/texts/swete-pass2/`; signatures count independent verifications and are not repeated under a new name).
- `BRIEF-concept-study.md` in full; the Pass 3 instructions from "Web sources" to the end, with phase 4, "The order of the concept studies", "Review of the concept studies" and "Reference of facts"; the specification of meaning, sections "Expressions and idioms" to "Across languages and corpora" (read in full in the earlier studies of this analyst and again here for those sections).
- The entry of U0379 (concept-list.md, section 133) in full, with its four open disagreements; the order of studies line 54.

## Log
- 06:13-06:15. Read the merged records by exact id: Joel.P3.concept.8 (joel/pass3/concepts.jsonl; passages Joel.2.15a, 2.18a, 2.25a, 4.1a, 4.15b), Neh.concept.4 (nehemiah/pass3/concepts.jsonl; Neh 1:3; 2:17; 3:36; 5:9; 6:13; 6:16; 12:43), and, as named in the entry, Mic.P3.concept.8 for Mic 7:14, 18 and 1Kgs.P3.concept.29 for 1 Kgs 8:51, 53. Read the neighbouring entries U0381, U0257, U0334, U0439, U0129 and the headings of U0045 and U0053 where they touch this concept.
- 06:15-06:20. Located candidates by scripts that only find words (scratch `u0379/locate.py`, `loc2.py`): the forms of חרף/חֶרְפָּה and גדף; נַחֲלָה with a suffix for YHWH; חֵלֶק יְהוָה, חֶבֶל נַחֲלָתוֹ, עַם נַחֲלָה; "where is (their) God"; "why should (Egypt, the nations) say"; עַמְּךָ in pleas; כְּלִמָּה, לַעַג with the nations; "the nations shall know"; "for your name's sake"; Greek ὀνειδ-, λαὸς αὐτοῦ, βλασφημεῖται ἐν τοῖς ἔθνεσιν, κληρονομία αὐτοῦ. Also the U0130 list of every נחלה verse, read again for the people's sense. Read each candidate in its context and decided it by the tests in the record (section 1); judgements kept in scratch `u0379/judg.txt` and the record section 7. 220 + 140 candidates read; the study counts 69 entries.
- 06:20-06:22. Checked each candidate relation in the matrix, links.jsonl and queue.jsonl of the later book (scratch `u0379/chk.py`, which prints only). All held or removed by the book analysts with reasons; none queued by this study (record section 9).
- 06:22. Checked the reference of facts: every book used has 10 or more signatures except Joel (8), which this analyst signed as s-U0130; no fact is signed under this name. Checked INDEX.md: the SBLGNT apparatus of Ephesians and Romans and the CCAT Rahlfs text are in the library and were read; Swete was not needed.
- 06:22-06:23. Mapped each entry's words to its matrix passages (scratch `u0379/linkmap.py`): 69 entries in 94 passages, 14 held by the merged records, 80 to be queued. Neh 6:13 (held) and Joel 4:16 (held) do not meet the tests and are recorded as such, not counted.
- 06:23-06:28. Wrote the record (sections 1-14) from scratch `u0379/rows.tsv`, `linkmap.txt` and the readings above; checked every WLC and SBLGNT quote with `u0027/quotecheck.py` (all found) and the Rahlfs, apparatus and Targum quotes against the library files by reading. Found that Ps.79.11a>L0 (Ps 79:10 with Joel 2:17), which the matrix still prints, was removed by the Psalms analyst; corrected section 9 before committing. Read the SBLGNT apparatus of Eph 1 and Targum Jonathan on Joel 2:17 (library). Wrote handed-on.jsonl (HO-U0379-01..04; item 04 joins the council's open item d08, item 254). Pulled (nothing new); no other U0379 line in any queue. Appended the 80 concept-link lines (scratch `u0379/appendq.py`); git diff shows 80 lines added, none removed, each with phase "concept study U0379" and analyst s-U0379. The first pull --rebase conflicted in six queue.jsonl files (2 Chronicles, 2 Kings, Daniel, Isaiah, Numbers, Psalms), where other studies had appended; every line from both sides was kept, checked against origin/pass3.

## Prayer at the close

Prayed in secret in thanksgiving that YHWH has not cast off his people whom he foreknew, and that what is handed on be judged from his word and not from this study's leanings.
