# Notes of s-U0564: concept study U0564, "The hour of Jesus: his departure to be fulfilled in Jerusalem, and his going to the Father"

Analyst: s-U0564 (analyst A10 in `facts/analysts-of-the-concept-studies.md`, whose earlier study names were s-U0278, s-U0290, s-U0291, s-U0196 and s-U0845). Clone: `/home/user/analysts/study-03`, branch pass3. Assignment: `/home/user/tools/studies/U0564.md`. Began 2027-01-02.

## Why U0564 was taken up after U0845

I took up U0564 after U0845 (glory and glorification in John) because the U0845 reading bore directly on it. I advised the assigning agent so in my final report of U0845, and it assigned U0564 to me. The two concepts share passages. The merged John record of U0564 (John.P3.concept.11) holds John 12:23, 12:27 and 17:1, all of which U0845 counted through its own merged record. The merged Luke record of U0564 (Luke.P3.concept.18) holds the «ἔξοδος» of Luke 9:31, which U0845 counted as its passage P01. U0845 also left open whether the glory in John runs through the whole manifestation of the Son or is bounded by the hour (U0845 record, section 9). That bound is this concept's hour. This is a study of its own, made from U0564's own entry and the passages that the entry and its two records cite.

## Prayer at the start

I prayed in secret at the start of the study. I asked that God's name be hallowed and his will be done, for wisdom asked in faith, for the guidance of the Holy Spirit so that the study brings no error into his word and alters nothing in it, and for forgiveness and deliverance from evil; I asked in the name of Jesus and gave thanks.

## Stage 1: reading the brief, the rules and the entry

- `git pull --rebase origin pass3` brought in `council/register/decisions-review2-d07.md`, which is new since U0845. Its seven rules were read. Rule 6 is new to this analyst: events that a text tells as past are a basis for direction between overlapping books. The rules of review 1 (d01, d04, d07, d10) and of review 2 (d02, d05, d08, d11) were read for U0845 earlier on 2027-01-02 and were read again at their heads.
- The brief, the Pass 3 instructions ("Web sources" to "Reference of facts"), and the specification of meaning ("Concepts" and "Kinds of record") were read again.
- The entry is number 223 in `concept-list.md` (line 11974), at the top of the list. It belongs to nothing and contains nothing. Books: Luke, John. Merged records: Luke.P3.concept.18 (g07.E75) and John.P3.concept.11 (g11.019). U0843 was joined into it (d03 question 15).
  - Open disagreement (b) is still open for the concept study: Mark 14:35, 41.
  - The Includes keeps the other uses of ὥρα in John (4:23; 5:25; 16:2, 32) "for the concept study to judge".
- The merged records were read in `luke/pass3/concepts.jsonl` and `john/pass3/concepts.jsonl`.
  - Luke.P3.concept.18 lists passages by reference only (9:31; 9:51 twice; 13:22; 13:33; 17:11; 18:31; 19:28; 24:51).
  - John.P3.concept.11 lists the passage ids John.2.1a, 7.30a, 12.23a, 12.27x, 13.1a and 17.1a.
- Spans in the Luke record lack SBLGNT marks that stand within them: 9:51 «τὸ ⸀πρόσωπον ⸀ἐστήρισεν», 13:22 «⸀Ἱεροσόλυμα», 17:11 «τῷ ⸀πορεύεσθαι», 18:31 «⸀Ἰερουσαλήμ» and 24:51 «⸂[καὶ ἀνεφέρετο εἰς τὸν οὐρανόν]⸃». Its 9:31 span also has a comma that the SBLGNT does not print («αὐτοῦ, ἣν»).
- Reference of facts: signatures counted by analyst with `/home/user/scratch/study-03/acount.py`, which counts and judges nothing. Before signing, Matt stood at 9 analysts. John stood at 9, but A10 has already signed it (as s-U0196), so it is not signed again. Mark, Luke and Acts stood at 10 or more.
- Signed Matt at 09:18 UTC as s-U0564 (commit c7f6867d), after verifying the fact independently:
  - Irenaeus, Against Heresies 3.1.1 (library, newadvent 0103301): Matthew wrote "while Peter and Paul were preaching at Rome".
  - Acts 28:16, 30: Paul at Rome.
  - Jerome, De viris illustribus 5 (library, newadvent 2708): Paul beheaded "in the fourteenth year of Nero on the same day with Peter", which is AD 67/68.
  - The range 60-68 stands as the reference gives it.

## Stage 2: reading the cited passages

I read every passage that the entry and its two records cite, in the SBLGNT with its context:
- Luke 9:28-36, 51-57; 13:22, 31-35; 17:11; 18:31-35; 19:11, 28-45; 22:14-22, 37, 52-53; 24:25-27, 44-53;
- John 2:4; 4:21-23; 5:25-28; 7:6-10, 30; 8:20; 12:23, 27; 13:1; 16:2, 32; 17:1; 19:14, 27;
- Mark 14:32-42;
- Acts 1:1-11.

I also read the record texts of Luke.P3.concept.15 and 17, which name Luke.P3.concept.18 as related, and John.P3.concept.13. The John expression records John.P3.expr.03 and 04 keep "his hour" apart from "an hour is coming".

## Stage 3: finding the other passages

The scripts printed verses and listed passage ids. `pid.py` and `u0564_rng.py` gave the ids and ranges; `u0845_links.py` listed the links with their status in `links.jsonl` and the queue. Every judgement was made by reading.

The searches, by reading the context of each word already known to express the concept:
- ὥρα and καιρός of Jesus in the four Gospels;
- ὑπάγω, πορεύομαι, ἀπέρχομαι, μεταβαίνω, ἀναβαίνω and ἔρχομαι πρός of Jesus' going in John;
- ἀναβαίνω / πορεύομαι / ἀπέρχομαι εἰς Ἱεροσόλυμα of Jesus in the Synoptics;
- ἔξοδος, ἀνάλημψις and ἀναλαμβάνω across the New Testament;
- the going into heaven in the letters and in Revelation.

I then read the usage of ἔξοδος, ἀνάλημψις / ἀναλαμβάνω and στηρίζω τὸ πρόσωπον in the LXX and in the Apocrypha it contains, from the library's CCAT text (`lxxlem.py`, `lxx.py`). Hebrew was read from the WLC.

Decisions of scope, made by reading and recorded in the record (section 1):
- John's sayings of the going to the Father meet the entry's name and Description in their own words, so they are counted under T3. The Includes names none of them (H2).
- The ascension outside Luke-Acts meets the Includes ("the ascension") where its own words tell of the going into heaven, so it is counted under T4. Each such passage is outside the Books (H1).
- Where the count turns on a reading the text leaves open, the passage is held (decisions-review2-d07, rule 3), and like passages are held alike. This covers:
  - the Synoptic hour (open disagreement (b));
  - the other hours of John;
  - "my time" (7:6-8);
  - the images of the day and the light;
  - John 3:13;
  - Luke 23:46;
  - Mark 16:19;
  - Rev 12:5.
- The journey notices are not linked to one another. Their shared wording is the common wording of going to the city, so it does not point to one passage (decisions-review2-d11 rule on one shared word). They are recorded as the book's structure.
- No Old Testament passage shows the concept in its own words. Old Testament usage is recorded in the record, section 8.

Before calling any link held, removed or missing, I looked each one up in `prep/matrix.md`, `pass3/links.jsonl` and `queue.jsonl`. Among them:
- Luke.9.51b>L1 (to Ezek 21:7) and L4 (to 2 Kgs 2:11): removed.
- Luke.9.51b>L3 (to Acts): removed; the Acts analyst's line is the first line of the Luke queue.
- Acts.1.1a>L1 (to Luke 24:51): holds.
- Acts.1.9a>L0: holds.
- The John links among the going sayings and the hour passages all stand: John.13.33a>L0, L1; 14.28a>L0; 16.5a>L1; 16.16a>L0, L1; 7.30a>L0; 12.23a>L0, L1; 13.1a>L0; 17.1a>L0, L1; 20.17a>L0.
- No link to U0564 or U0843 stood anywhere.

## Stage 4: the record

`record.md` was written, with 49 counted passages and 18 held at the boundary. Every span was checked with two scripts, both of which judge nothing:
- `/home/user/scratch/study-03/strict.py` prints any Greek New Testament span that is not verbatim in the SBLGNT, marks included. It showed nine misses, all of accent, capital or mark; each was corrected.
- `gcheck.py` and `qcheck.py` check Greek (LXX included) and Hebrew, normalized. After the corrections, all three printed no misses; the only lines strict.py still printed were LXX spans, which gcheck found.

## Stage 5: handed-on matters and the queue

- `handed-on.jsonl`: eleven matters, H1-H11, written by `/home/user/scratch/study-03/u0564_h.py`. The script wrote down the text I composed and judged nothing.
- The queue: 42 lines, appended by `/home/user/scratch/study-03/u0564_q.py` (commit dda8ce80).
  - 35 concept links: luke 3, john 19, matthew 3, mark 2, acts 3, 1-peter 1, hebrews 2, ephesians 1, 1-timothy 1.
  - 7 span corrections to the merged records: luke 6, john 1.
  - The script printed the lines for a dry run first. Each span was checked verbatim against the SBLGNT, and each old span was checked in the book's `concepts.jsonl`.
  - Every changed queue file parses as JSON, and the diff shows additions only.
- No link between passages was queued (record, section 6).

## Reference of facts

- Signed: Matt (s-U0564, 2027-01-02 09:18).
- Used without signing, each standing at 10 or more analysts: Luke, Mark, Acts, 1Pet, Heb, Eph, 1Tim and Rev.
- John stands at 9 analysts, but A10 signed it as s-U0196. It is not signed again, and it awaits another analyst.

## The next concept

U0675 (the Father who sent the Son) is waiting. This reading of John's sayings of the going to «τὸν πέμψαντά με» and of the going out and back (13:3; 16:28) bears directly on it (record, section 12).

## Prayer at the close

I prayed in secret at the close of the study. I gave thanks for the work done, asked forgiveness for any error in it and that no error it holds should stand in the reading of his word, asked that the council be given wisdom for the matters handed on, and asked all in the name of Jesus.
