# Notes of s-U0108: concept study U0108, Impurity of death and its cleansing

Analyst: s-U0108 (Claude Opus 5.5). Date: 2027-01-02. Clone: /home/user/analysts/study-11, branch pass3. Scratch (outside the repository): /home/user/scratch/study-11/ and its folder u108/.

## Why U0108 was taken up after U0107

This analyst finished U0107 (Clean and unclean, holy and common, and distinguishing between them) as s-U0107. U0108 is contained in U0107 (recorded g01-108, g01-109), and the U0107 study counted the passages of the dead as the contained part of that unit and queued U0107 concept links on them; its matter H11 and its final message named U0108 as the waiting concept on which that reading bore most directly. The coordinator then assigned U0108 to this analyst, in clone study-11, as s-U0108 (the assignment /home/user/tools/studies/U0108.md). It is a study of its own: the passages were read again from the text, not taken over from the U0107 record. The corrections that the second review made to the records of U0064 and U0070 (psalm placement, the removed Leviticus links, the second concept links on a contained concept) were left in place, and the lesson of the third of them is applied here (H01).

## Prayer at the start

I prayed at the start of the study, before reading the passages of Numbers, that God's name be hallowed in it, for wisdom asked in faith to read what Scripture says of the uncleanness of death and its cleansing as its authors meant it, and that the Holy Spirit guide the work and keep it from error and from any change to his word, in the name of Jesus and with thanksgiving.

## What was read first

1. The assignment in full, with its "Points from the first review of the concept studies" (grown since U0107: the lookup of links in every form, the check of INDEX.md and working-directory/sources/, the count of signatures by analyst, psalm placement, direct links between overlapping books only on a basis the texts give, no new link on a reading left open, the handing on of open matters, a concept link for every counted passage not held, and the tests applied to every counted passage). The brief and the Pass 3 instructions were read again in full; their last commit (3e7ee0ec) is unchanged. The Concepts section of the specification was read again.
2. The entry U0108 at 50.2 of the concept list, with its Includes, Excludes, Belongs to (U0107), Contains (none) and Books (Numbers), and no open disagreement; the order of studies (place 17, second group, rank 1, whose reason cites U0039 and Num 5:3; 19:13, 20); and decision 47 of d02 (Num 19:13, 20 named in U0110, Num.P3.C.016 kept merged here; Num 9:13 held by no Numbers record).
3. The merged record Num.P3.C.016 (Num.5.1b, Num.6.1b, Num.9.6b, Num.19.1b, Num.31.19b; other Scripture Lev 21:1-4, Hag 2:13, Zech 13:1, Heb 9:13-14; "threatens" Num.P3.C.001, U0039).
4. The record of U0107 (this analyst's), the records of U0070 and U0064 as corrected by review 2, and the finished records that bear (U0039, U0111, U0436, U0606), with the register of review 1 (rule 5 and the U0064/U0128 precedent, rv2-d07-004).

## Method

- Every passage was read in its context in the edition (each book's `pass3/prep/plain.md`, WLC (OSHB) and SBLGNT). A locating script (scratch u108/loc.py) listed, from the macula-hebrew table in the library, the verses where a lemma of טמא, טהר, נדה or חטא stands within one verse of a lemma of death or the dead (182 verses, loc-heb.txt), printed in heb-print.txt and read. The Greek New Testament was searched by word in the plain.md files and the verses read in context. The scripts located words and printed text only; every judgement of meaning, of counting and of links was made by reading.
- The links of every passage read were dumped from the matrix, each book's pass3/links.jsonl (in every form: `id`, `link`, `link_id`, from/passage fields) and the queues (scratch u108/links-dump.txt, 412 lines) and read before any link was judged.
- The LXX was read in the CCAT text (scratch lxx.py) for every Hebrew passage counted or weighed; the SBLGNT apparatus for Heb 9:13, 14 and Matt 23:27; the Apocrypha (Tobit, Sirach, 2 Maccabees) from the branch apocrypha-pseudepigrapha by `git show FETCH_HEAD:<path>`, fetched again before use; BDB for פֶּגֶר, אָוֶן and אוֹן.
- The library's INDEX.md and working-directory/sources/ were checked before any fetch. Three Mishnah files were downloaded in full from Sefaria (Oholot 1, Parah 3, Maaser Sheni 5; HTTP 200), their rows appended to INDEX.md and read again eleven seconds later. Their Hebrew is stated as copyright (Kehati), so they are cited by reference only and not quoted. Josephus is read in Whiston's English (public domain). Philo, De specialibus legibus 1, is not in the library (the Philo files held do not contain the passage) and is marked citation needed. No request met a 403 or a security check. No file from the library was committed.
- Hebrew and Greek spans were checked against the editions by script (scratch u280/fixquotes.py, u64/grk.py), which compares and normalizes code points only. The spans not found in the editions are, by reading, the LXX, Apocrypha and apparatus quotations (checked by printing the sources); the lemma and Qere forms are written without quotation marks.

## The tests applied

T1 (the state), T2 (the removal) and T3 (the bound) of section 1 were applied to every counted passage in its own wording. All 24 pass at least one; none failed. The record gives the tests met at each passage. Three are counted as described and not named (2 Kgs 23:19-20, Ezek 39:11-16, Hag 2:14 with 2:13), each on its own words; Ezek 43:7-9 is counted on the Hebrew of the edition, with the Greek and the pointing recorded (D06).

## Decisions

1. **Bounds.** A passage counts where its wording names the dead with the uncleanness, defiling or cleansing that comes of them. Mourning rites, the uncleanness of beasts' carcasses, purifications where the dead are not named, and the touching of the dead without words of uncleanness are read and not counted (2a, items 1, 2, 5, 6). Readings that an outside source would support (Luke 10:31-32; Acts 21; John 11:55) are not counted and are marked citation needed.
2. **Passages outside Numbers.** The Books field names Numbers only; the text shows the same concept in seven other books, and those passages are counted and their links queued; the scope is handed on (H02).
3. **Rule 5 of review 1 and the U0107 links.** The U0107 study queued U0107 concept links on passages of this contained unit. Under rule 5 a passage of the narrower concept is linked to the broader only where its own words show what the broader adds. By reading, some of those passages show only the uncleanness of the dead (Num 6:9-12; 9:6-12; 19; 31:19-24; Ezek 39:11-16; 44:25-27; 2 Kgs 23:15-18; Matt 23:27), and others name also another uncleanness or the distinguishing of clean and unclean (Num 5:1-4; Hag 2:10-14; Heb 9:13-14; Ezek 43:7-9; 2 Chr 34). This study does not edit the U0107 record and queues no withdrawal; the matter is handed on (H01), since the same analyst wrote both.
4. **No new link.** Every relation found that the wording does not make a take-up is recorded as an observation (O01-O06). No link is queued that rests on a reading left open (D01-D09).
5. **Concept links.** One queue line for each of the 19 counted passages not held by Num.P3.C.016, in eight books.

## Facts

No fact was signed in this study. Each book used has ten or more distinct analysts already (Leviticus, Numbers, Deuteronomy, Ezekiel, 2 Kings and Haggai ten; Hebrews ten distinct among twelve signatures; Matthew twelve), counted one per analyst by facts/analysts-of-the-concept-studies.md; Haggai is already signed by this analyst's identifier A11 (as s-U0107), and a fact already signed under an earlier identifier is not signed again.

## Counts

- Passages counted: 24 (Leviticus 3, Numbers 11, Deuteronomy 1, Ezekiel 4, 2 Kings 2, Haggai 1, Hebrews 1, Matthew 1); 5 held by Num.P3.C.016.
- Passages read and not counted: listed in section 2a of the record, in seven groups.
- Readings left open: D01-D09. Observations: O01-O06.
- Queue lines: 19 in 8 books (Numbers 6, Ezekiel 4, Leviticus 3, 2 Kings 2, Deuteronomy 1, Haggai 1, Hebrews 1, Matthew 1).
- Matters handed on: H01-H08.
- Library rows added: 3 (Sefaria Mishnah Oholot 1, Maaser Sheni 5, Parah 3).
- Refusals by a tool or a permission check: none.

## Stages

1. Record and notes begun (commit 3a8393be).
2. 19 concept links of U0108 queued in eight books (commit d82cb741), built by scratch u108/genq108.py from the record's spans, each line checked as JSON and its passage found in the book's matrix.
3. Eight matters handed on (handed-on.jsonl, H01-H08), with these notes completed.

## Prayer at the close

I prayed at the close of the study with thanksgiving for the work given, asking that what is recorded here be true to God's word and serve its right reading, that its errors be found and corrected, and that the name of the Lord be hallowed, in the name of Jesus.
