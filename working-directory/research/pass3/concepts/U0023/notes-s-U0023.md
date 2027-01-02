# Notes of s-U0023: concept study of U0023, "YHWH remembers his covenant"

Analyst: s-U0023 (Pass 3, phase 4, concept study). Clone: /home/user/analysts/study-03, branch pass3. Begun 2027-01-02.

## Prayer at the start

I prayed that the Lord's name be hallowed in this study, for wisdom and the guidance of the Holy Spirit to read what He says of His remembering of His covenant without adding to His word or altering it, for forgiveness and deliverance from error, in the name of Jesus and with thanksgiving.

## Stage 1: what was read first

- Brief (BRIEF-concept-study.md), pass-3-instructions.md in full (phase 4, the order of studies, the review), specification-of-meaning.md, facts/order-of-writing.md and .json (structure and signatures).
- Entry U0023 at 201.1 of research/pass3/council/concept-list.md, with 4.2 and 200.1 (named-here places), U0518 (200), U0519 (201), and the U0013 unit's lines on U0023 (lines 330-389).
- Order of studies and first-group-d01.md (the selection of U0023, on Gen 9:15; Exod 6:5; Lev 26:42, 45).
- Open questions taken from the entry: (1) whether the idea is a concept (the admission question of g01-023); (2) 2 Kgs 13:23, which lacks זכר: is it the same act in other words?; (3) relation to U0518 (Neh 1:8); (4) placement beneath U0013; (5) the relation "Contains U0921" recorded by g01-023.

## Stage 2: reading the passages the entry cites

Read in Hebrew (plain.md) with the LXX (CCAT): Gen 9:8-17; Exod 2:23-25; 3:7-9, 16; 4:31; 6:2-8; Lev 26:9, 14-15, 25, 31-46; Ps 105:1-11, 42-45; 106:1-8, 19-23, 26-27, 40-48; 111:1-10. Book records read: Gen.P3.C.021, Exod.P3.CON03, Exod.P3.CON20, Lev.P3.concept.21, Ps.P3.CON19.

## Stage 3: finding the other passages

Scripts in /home/user/scratch/study-03/ (pv.py prints verses; find.py locates verses where given consonant strings occur within a window; lxx.py prints LXX verses from the CCAT files; mx.py prints matrix sections). They located occurrences only. Searches run: forms of זכר within two verses of ברית; שכח within two verses of ברית; μνησθ/μνημον within three verses of διαθηκ (NT); the same with ἔλεος, ὅρκος, πατέρες, Ἀβραάμ (NT); the same across all LXX files (OT, Apocrypha, Psalms of Solomon); לאלף דור. Every candidate was then read in context; section 2 of the record gives each admitted passage and the list of passages examined and not admitted, with the reason.

Passages added by reading, beyond the entry: Exod 32:13; Deut 4:31; 9:27; 2 Kgs 13:23; Ps 74:20; Jer 14:21; Ezek 16:60; Luke 1:54-55, 72-73; 1 Chr 16:15 held open.

Decisions taken and why (so the work can be resumed):
- Exod 32:13 and Deut 9:27 admitted although the entry excludes persons, because the construction is זכר לְ (not את), the thing remembered is the oath (relative clause; Deut 9:5), and Ps 106:19-23, 45 calls what is remembered after that event "his covenant". Handed on (item 3).
- 2 Kgs 13:23 admitted as other words; the verse lacks זכר (checked by reading 13:1-25). Handed on (item 2).
- Ps 74:20 admitted with uncertainty (item 9).
- Jer 33:20-26 and Rom 11:27-29 not admitted: the ground is stated but no remembering; recorded as observations.
- Isa 54:9 not admitted: takes up the Noah oath, not the remembering.
- 1 Chr 16:15: MT imperative vs Ps 105:8 perfect; LXX participle. Held open (item 8).
- Order of writing: Gen/Exod/Lev overlap; ordered by the account. Psalms placed by content (105 after the land; 106 and 74 after the exile/destruction; 111 undated, placed with 105). Jer before Ezek before 2 Kgs, as the reference gives.

## Stage 4: matrix tested

Accepted links and queued changes are listed in record.md sections 12-13. Found that Lev.26.40a>L2, L3, L4, L5 point from Leviticus to later books; queued L3 and L5 (bear on this concept); L4 already queued by the Judges analyst; L2 left to the Leviticus re-reading (recorded in the record). Ezek.16.59b>L0 and L1 have target verse None; queued. Missing links queued: Jer 14:19-21 → Lev 26:40-44; Ps 106:44-45 → Exod 2:24-25; Ps 105:8 → Deut 7:9; Ps 111:5 ↔ Ps 105:8; Luke 1:72-73 → Ps 105:8-9, 42; Luke 1:54 → Ps 98:1-3; Deut 9:27 words added to Deut.9.25a>L0; 1Chr.16.14a>L0 note corrected. Nine concept links queued for the passages not named in the entry.

## Stage 5: writings of the same period

CCAT Greek: 1 Macc 4:10; 2 Macc 1:2; 8:15; Pss Sol 10:4 (record section 10). The apocrypha-pseudepigrapha branch was fetched read-only (git fetch; git show FETCH_HEAD:site/data/text/<book>.js) and Jubilees, 1 Enoch, 2 Esdras and the Prayer of Manasseh were searched in English for "remember" with covenant, oath or fathers: nothing bearing on the expression. The Damascus Document (CD 1:4; 6:2, reported to use ברית ראשנים) is not in the source library; marked citation needed, nothing claimed. No web source was fetched.

## Stage 6: outside sources

BDB (Open Scriptures XML), זָכַר p. 269, consulted after the reading, as a comparison. No commentary.

## Concept that may be taken up next

U0519 (God who keeps covenant and steadfast love, and remembers his covenant) contains U0023 and holds Luke 1:72-73 and the Deut 7:9 formula that Ps 105:8 takes up; the present reading bears on it directly. U0519 is not yet placed in order-of-studies.md as it stands; the second-group selection file second-group-d07.md names it with strong dependence on U0013, U0921, U0023 and U0027. U0027 (God's oath: "By myself have I sworn") is waiting at place 14 of the first group and bears on Exod 32:13 («אֲשֶׁר נִשְׁבַּעְתָּ לָהֶם בָּךְ») and Luke 1:73 («ὅρκον ὃν ὤμοσεν»). U0014 (the promise to the fathers) also bears on them, less directly.

## Prayer at the close

I gave thanks to the Lord for His faithfulness in remembering His covenant, asked forgiveness for any error in this record and that nothing in it add to or alter His word, and asked in the name of Jesus that the work serve the understanding of what He has said.

## Reference of facts

Verified from their scriptural basis and signed in facts/order-of-writing.json (2027-01-02, 02:25 UTC): the dates of Genesis, Exodus, Leviticus, Deuteronomy, Psalms, 2 Kings, 1 Chronicles, Nehemiah, Jeremiah, Ezekiel and Luke, and order.canon_fact. No fact was found wrong. Commits: ef8ad1b (record), e45ee71 (signatures).
