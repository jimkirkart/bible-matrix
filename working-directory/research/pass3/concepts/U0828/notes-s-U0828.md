# Notes of s-U0828: concept study of U0828 (The Son of Man, ὁ υἱὸς τοῦ ἀνθρώπου)

Analyst: s-U0828 (Claude Opus 5.5, session_01HfwHj4BumnbFN7CxF5Buta), clone study-01, branch pass3. This is analyst A09 in working-directory/facts/analysts-of-the-concept-studies.md. The same analyst worked earlier as s-U0166, s-U0217, s-U0318, s-U0052, s-U0418, s-U0198, s-U0025, s-U0465 and s-U0590.

Assignment: /home/user/tools/studies/U0828.md, read in full, including its section of points from the reviews. Begun 2027-01-02.

## Why this concept was taken up after U0590

- The U0590 study (Christ seated at the right hand of God) left three groups of matters open, and each of them is a matter of the Son of Man:
  - the standing of the Son of Man at the right hand, Acts 7:56 (U0590.H08; Acts.P3.H-08);
  - the time and direction of the coming with the clouds, Matt 26:64 and Mark 14:62 with Dan 7:13 (U0590 D14; Matt.P3 H-03);
  - the throne of glory of the Son of Man, Matt 19:28 and 25:31, which U0590 did not count.
- 1 Enoch's seated Son of Man was also recorded there (U0590 O4).
- The final report of U0590 named U0828 (item 94, then waiting) for these reasons, and the assigning agent assigned it.

## Prayer at the start

- 2027-01-02: prayed, giving thanks for the Son of Man who came to serve and to give his life a ransom for many, that the Father's name be hallowed and his will be done in this study; I asked for wisdom in faith, for the guidance of the Holy Spirit so that nothing is added to his word or taken from it, for forgiveness, and for deliverance from error and from forced connections, in the name of Jesus.

## Stage 1: reading and locating (2027-01-02)

- **Read in full.**
  - the brief;
  - pass-3-instructions.md, including phase 4, the order and the review of the concept studies;
  - specification-of-meaning.md;
  - order-of-writing.md (the rule, the ranges, the order, the unclear and discrepant books, and the Psalms entry);
  - analysts-of-the-concept-studies.md.
- **The entry and the related entries.**
  - U0828 (concept-list.md section 330), with its open disagreements (a)-(f);
  - U0846 (330.4), with the question raised for the project director;
  - U0788 (222.6);
  - U0542 (121.3.3.17), including its matter (l);
  - U0590 (224.1);
  - U0217 (224.1.1).
- **Merged records.**
  - Matt.P3.concept.06 (7 verses named; it contains Matt.P3.concept.20 and .24);
  - John.P3.concept.30 (6 passages);
  - Mark.P3.concept.son-of-man (13 passages).
  - Luke, Acts, Hebrews and Revelation compiled no Son of Man concept. Luke's sayings are held in Luke.P3.concept.17 (passion) and .36 (the day of the Son of Man), which are merged in other units.
- **Locating.** A script located the verses:
  - Greek υἱ- with (τοῦ) ἀνθρώπου: 82 verses in the NT, with Luke 22:22 found separately because of «μὲν» between the words;
  - Hebrew בן אדם / בן אנוש and Aramaic בר אנש: 111 verses in the OT, 93 of them in Ezekiel;
  - the general plural «τοῖς υἱοῖς τῶν ἀνθρώπων» (Mark 3:28; Eph 3:5).
  - Every verse was then read in its passage. The scripts judged nothing.
- **SBLGNT apparatus.** Read at every located NT verse (the repository copy). The readings that bear on the title:
  - John 9:35 «ἀνθρώπου» WH NA28 ] «θεοῦ» Treg RP;
  - John 3:13 «+ ὁ ὢν ἐν τῷ οὐρανῷ» Treg RP;
  - Rev 1:13 and 14:14 «υἱὸν» ] «υἱῷ» Treg RP;
  - RP alone adds the title at Matt 18:11, Matt 25:13 and Luke 9:56.
- **Book records read.**
  - Dan.P3.reading.1, H-Dan-08, Dan.P3.sense.15 and Dan.P3.title.8;
  - Ezek.tit.1;
  - the link records of every passage located. Each link's status was looked up in matrix.md, in pass3/links.jsonl, including the list records "holds" and "parallel-accounts" (a script, ls.py, prints every record that names a link id in any field), and in queue.jsonl.
- **Writings of the period** (apocrypha-pseudepigrapha branch, read with git show only). Both are English translations only:
  - 1 Enoch 46:1-4; 48:2; 62:5-14; 63:11; 69:26-29; 70:1; 71:14-17 (Charles);
  - 2 Esdras 13:1-3, 25-26, 32, 51-52 (KJV Apocrypha).

## Stage 2: the record and the matters handed on (2027-01-02)

- **Written.** record.md and handed-on.jsonl (U0828.H01-H10).
- **Counts.**
  - 72 passages are counted, 80 verses, in 5 books.
    - T1: Matthew 25 passages (28 verses), Luke 22 (25), Mark 13 (13), John 11 (12).
    - T2: Daniel 1 passage (2 verses).
  - 4 are left open and not counted: Acts 7:56; Heb 2:6; Rev 1:13; 14:14.
  - 25 were read and not counted.
- **Tests.** Every counted passage meets T1 or T2, and none fails them.
  - Two T1 verses are reports of Jesus' own saying by others: Luke 24:7 (the men at the tomb) and John 12:34 (the crowd). The record states this at each.
- **Psalms.** Each psalm is placed by its heading or content, with the basis stated in the heading of its group (Ps 8, 144: David; Ps 80: Asaph, with the other reading of the heading; Ps 146: no heading, no time in its content).
- **Links.** The status of every link named was taken from links.jsonl in every form it uses. The list records "Mark.P3.links.holds", "Matt.P3.links.holds", "Rev.P3.links.hold" and Luke's "holds" were read as holds.
  - The check found a link held that I had first taken for an observation: Rev.1.7a>L1 → Matt 24:30. The record was written with it held (section 6, O2).
- **Span checks.**
  - Hebrew and Aramaic: fix_text; no misses.
  - NT Greek: gchk.py and gfix.py in the scratch folder.
    - The marks of variation were put back where they stand within a span, including a mark standing just before a span's first word (Luke 22:22 «⸂ὅτι»; Matt 16:13 «⸀Τίνα»; Mark 14:21 «⸀ὅτι»; John 3:15 «⸂ἐν αὐτῷ⸃»; Matt 25:32 «⸀συναχθήσονται»).
    - The spans that the checker does not find in plain.md are Rahlfs, the apparatus, or lists of forms. Each was checked by hand.
- **Russell, The Parousia** (library, INDEX line 22), read at lines 2325-2345, 4805-4830 and 7337-7372 for D02.

## Stage 3: the queue (2027-01-02)

- **Lines appended.** 50 lines in 5 books (daniel 1, luke 23, matthew 19, john 6, mark 1), phase "concept study U0828", analyst s-U0828. Append only; the diff has no removed line, and every file parses.
  - **46 concept links**, one for each counted passage that no merged record holds. Each gives the span as printed (with its marks), the edition and the test.
    - Before writing, I checked each span against the book's plain.md by a locating script.
    - For Luke 22:22 and Matt 16:13 the span begins with a mark of variation, which the locator leaves off; both spans stand verbatim in plain.md.
  - **1 link**, Luke.17.22a → Luke.9.18b (17:25 repeats 9:22), within one book. The passage of 9:22 is Luke.9.18b.
  - **3 readings**: John.9.35a (D06), Matt.24.29a (D09), Mark.10.41a (D10, added to Mark.P3.H-06 and the removed link Mark.10.41a>L2).
- **Spans checked.** The Greek of the reading lines was checked against plain.md. The Rahlfs span of Isa 53:12 was checked in CCAT through lxxa.py.
- **Not queued.**
  - No concept link for the four passages left open.
  - No link between the Gospels, since they overlap and the texts give no direction.
  - No link resting on an open reading.

## Stage 4: facts (2027-01-02)

- **Method.** Signatures in working-directory/facts/order-of-writing.json were counted one per analyst, with identifiers mapped to analysts by analysts-of-the-concept-studies.md. Identifiers not in that table (council and director identifiers) were each counted as their own.
- **Books whose dates the record uses.**
  - Dan, Luke, Matt, John and Mark each have 10 analysts, and A09 has already signed each under an earlier study name.
- **Books named only in the headings of the passages read or left open.**
  - Gen, Num, Prov, Isa, Jer, Ezek, Eph, Heb, Acts and Rev each have 10 or more analysts, all already signed by A09.
  - Ps has 10 analysts.
  - Job has 8 analysts, but A09 has already signed it under an earlier study name.
- **Result.** No fact was signed.

## Related waiting concepts

- **U0846, "The Son of Man must suffer and be lifted up"** (item 95). It is contained in U0828. The announcements and the lifting up are counted here (Mark 8:31; 9:31; 10:33; John 3:14; 8:28; 12:34). The director's question also stands: do Luke's announcements (U0560) and the handing over (U0788) go with U0846? This is the closest.
- **U0542** (item 91): the placement is disputed (H01).
- **U0788** (item 132): the handing over, and Isa 53:12 Greek (D10).

## Close

- 2027-01-02: prayed, giving thanks to the Father for the Son of Man, who came to seek and to save the lost and will come in the glory of his Father. I asked forgiveness for what I have missed or misread in this study, and asked that what is recorded serve the truth of his word and not my own notions, in the name of Jesus.
- **Commits.** 222b7af8 (stage 1), ad7a7f09 (stage 2), f7878e3e (stage 3), and this commit (stage 4 and close).
