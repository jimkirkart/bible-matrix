# Review 2 of the concept studies: member d01

Pass 3, phase 4, "Review of the concept studies". Standing council member d01, 2027-01-02. Assignment: `/home/user/tools/council/review2-d01.md`. This is the second review, of the 44 studies finished since the first. d01's share is four studies, and d01 took part in writing none of them: U0198, U0115, U0093 and U0548. They were reviewed in that order.

**What each study was tested against.**
- The Pass 3 instructions: phase 4, "How Scripture is read", "Review of the concept studies" and "Links".
- `instructions/pass3/BRIEF-concept-study.md` and the specification of meaning.
- The rules at the head of the four decision files of review 1 (`council/register/decisions-review1-d01.md`, `-d04.md`, `-d07.md`, `-d10.md`). They are cited below as "d01 rule n", "d04 Rn", "d07 Rn" and "d10 rule n".
- The points from the first review that the studies' assignments added (`/home/user/tools/studies/U0158.md`).

**Texts read.**
- `source/bible/<book>/pass3/prep/plain.md` (WLC/OSHB; SBLGNT), with each book's `prep/matrix.md`, `pass3/links.jsonl` and `queue.jsonl`.
- The Greek Old Testament in the CCAT Rahlfs of the library (`sources/ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/`).
- The SBLGNT apparatus in the library (`sources/raw.githubusercontent.com/LogosBible/SBLGNT/master/data/sblgntapp/text/`).
- The reference of facts (`facts/order-of-writing.json`) for the signatures the studies added.

**How the checks were made.** For each study:
- Every Hebrew, Aramaic and Greek quotation in the record was located in the edition: strictly (NFD), then loosely (without accents, maqaf and marks), and, for the Greek Old Testament, in Rahlfs. Each quotation found only loosely was then read against its verse.
- Each queued concept link was checked for a passage id that exists and a span that lies inside that passage's verses.
- Each queued link between passages was checked for direction and for exact words at both ends.
- Each claim about the Greek or the apparatus was read at its place.
- Each handed-on matter was read against the record.

Scripts located words and printed text. Every finding below was judged by reading. Queue lines added in this review carry the phase "review 2 of the concept studies". Register entries are in `council/register/review2-d01.md`. Notes: `council/notes/2027-01-02-d01-review-2.md`.

---

## U0198. Ḥesed (חסד): loyal kindness within a bond

**What I read.**
- The entry (concept list 21.1.2, with 21.1.2.1-2).
- `concepts/U0198/record.md` (210 passages, 231 verses, sections 1-13), `notes-s-U0198.md` and `handed-on.jsonl` (H1-H10), in full.
- The 158 queue lines of phase "concept study U0198" in 29 books, and the 51 of phase "concept study U0198 (correction)" in 10 books.
- In Hebrew, with context:
  - every passage of group A in section 2a, read at its verse and the verses around it;
  - Gen 19; 24; 1 Sam 20:1-42; 2 Sam 9; 15:19-22; Ruth 1-4; Hos 2; 4; 6; Mic 6:6-8; 7:1-20;
  - the set-aside verses of section 2c, enough of them to judge the line between a designation and the concept (Ps 4:4; 30:5; 37:28; 50:5; 148:14; 149; 1 Sam 2:9; Prov 2:8; 14:34; Esth 2:9, 17; Job 37:13).
- In Greek, the New Testament verses of sections 2a and 2d, and every Greek Old Testament reading the record cites (among them Gen 19:19; 20:13; 21:23; 24:12, 27, 49; 32:11; 40:14; 47:29; Exod 15:13; Jer 3:12; Prov 11:17; 20:6; 2 Chr 35:26; Ruth 2:20), in Rahlfs.
- The link records of Luke 1:51-75 (`luke/pass3/links.jsonl`), for the new link K07.

The quotations stand in the edition, apart from those corrected below. Some quotations differed from the edition only in the order of combining marks (for example «חַסְדְּךָ» with the dagesh after the sheva). These are the same text, and they are not findings. Every queued span lies within its passage. First hearers are kept apart from later disclosure, in K05 and K08 explicitly. The new link Luke 1:72-73 → Mic 7:20 is sound. It points from the later text to the earlier. Four words stand together at both ends: ἔλεος/חֶסֶד, Abraham, "our fathers" and the oath. This is a run of shared words, not one word (d01 rule 2, d10 rule 1), and the Luke analyst already links 1:54-55 to the same verse (Luke.1.51a>L0). The outside sources are marked "citation needed" where the library lacks them (the Targum and Peshitta of Job 6:14; the Hebrew of Sirach). The signatures for Ruth and Esther are the analyst's first under any of its study names.

### Plainly wrong (corrected)

1. **2 Sam 15:20, the Greek** (section 2a; section 4). The record said that "the Greek does not render the words" «חֶסֶד וֶאֱמֶת». Rahlfs, 2 Kgdms 15:20, ends «καὶ κύριος ποιήσει μετὰ σοῦ ἔλεος καὶ ἀλήθειαν». The Greek renders the words, and it supplies the subject and the verb that the Hebrew leaves unwritten. The correction is marked under the verse. 2 Sam 15:20 is added to section 4's list of places where ἔλεος renders חֶסֶד. No queue line is needed: the queued concept link for 2Sam.15.19a says nothing of the Greek.
2. **1 Sam 20:8, 14-15, the count and the speaker** (section 7, under U0138). The record said that "what Jonathan asks in the covenant of YHWH is called ḥesed four times (1 Sam 20:8, 14, 15)". The noun stands three times, once in each verse. And 20:8 is David's request to Jonathan («וְעָשִׂיתָ חֶסֶד עַל־עַבְדֶּךָ כִּי בִּבְרִית יְהוָה הֵבֵאתָ אֶת־עַבְדְּךָ עִמָּךְ»), not Jonathan's. Corrected and marked. The support for the study's reading (H3) does not change. H3 states the count rightly ("three times") but carries the same slip about the speaker. It is noted in the record and not changed in `handed-on.jsonl`.
3. **Quotations not as the edition prints them.** Each is corrected in place and marked, with the earlier form kept. None of the queue spans is affected.
   - Matt 23:23, twice (sections 1 and 4): «τὴν κρίσιν καὶ τὸ ἔλεος καὶ τὴν πίστιν» left out SBLGNT's marks. Section 2a already quotes it rightly as «τὴν κρίσιν καὶ ⸂τὸ ἔλεος⸃ καὶ τὴν πίστιν».
   - Luke 10:37 (section 1): «ὁ ποιήσας» for the edition's «Ὁ ποιήσας». Section 2a has it right.
   - 1 Pet 1:24 (K10): «πᾶσα δόξα αὐτῆς» for «πᾶσα δόξα ⸀αὐτῆς».
   - Prov 2:8 (section 2c): «וְדֶרֶךְ חסידו יִשְׁמֹר» was quoted without the ketiv marked. The first review's point requires the mark, and the record gives it at 1 Sam 2:9 and Ps 59:11. Marked (ketiv; qere «חֲסִידָיו»).

### Left open by the text (readings added)

1. **D15. 2 Sam 15:20, whose ḥesed.** The record counts the verse as YHWH's ḥesed. The Hebrew names no one. (a) YHWH's, as a wish: 2 Sam 2:6 has the same pair with YHWH as subject, and the Greek supplies «κύριος ποιήσει». (b) David's or Ittai's: the pair stands straight after «שׁוּב וְהָשֵׁב», of a foreigner released from service, and ḥesed is done within such bonds (3:8; 16:17). In either reading the verse names ḥesed within a bond, so the concept link stands.

### Other findings (dispute register)

- **rv2-d01-001.** The 51 correction lines link the U0418 and U0138 passages to U0198 as well. For U0418 they go against the council's d01 rule 5 ("is not given a second concept link"). They follow the first review's point. U0138's containment is disputed, so the two sets are not alike.

### The matters the study handed on

H1-H10 are sound. Each rests on wording correctly quoted, and each states its options fairly. Two notes:
- H3's slip about who asks at 1 Sam 20:8 is corrected in the record (correction 2).
- H9 says the idiom ποιεῖν ἔλεος μετά stands at Jas 2:13. It does not: Jas 2:13 has «τῷ μὴ ποιήσαντι ἔλεος», without μετά. Section 4 of the record states this rightly ("It rests on ποιεῖν ἔλεος"). The option in H9 is not affected.

H10 (passages of U0052 and U0519 linked to U0198 as well) should be decided with rv2-d01-001 and with d01 rule 4 ("one member or word of a formula that another concept holds as a whole, is not a basis").

**Count for U0198: corrections 3; readings added 1; register entries 1.**
