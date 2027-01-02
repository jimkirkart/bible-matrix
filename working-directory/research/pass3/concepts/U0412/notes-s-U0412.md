# Notes of s-U0412: concept study of U0412, permanence pledged by the order of creation: Israel, David and the Levites

Analyst: s-U0412 (concept analyst, Pass 3, phase 4). Clone: /home/user/analysts/study-07, branch pass3. Begun 2027-01-02.

## Why this study was taken up after U0015

I took up U0412 directly after I finished U0015 (the seed), as the same analyst (then s-U0015). Two of the passages I counted there, Jer 31:35-37 and Jer 33:23-26, are the core of this unit. I had read them closely for the seed:
- «גַּם זֶרַע יִשְׂרָאֵל יִשְׁבְּתוּ מִהְיוֹת גּוֹי» (31:36);
- «גַּם־זֶרַע יַעֲקוֹב וְדָוִד עַבְדִּי אֶמְאַס» (33:26), with its Ketiv אשוב and Qere אָשִׁ֥יב;
- the absence of Jer 33:14-26 from Rahlfs and Swete;
- Rahlfs' «τὸ γένος Ισραηλ» at 38:35-37.

My U0015 report named U0412 as the waiting concept on which that reading bears directly, and the coordinator assigned it to me. I study it as a study of its own, from its own entry and record, and every passage is read again for this unit.

## Prayer at the start

I prayed in secret to the Father, who gives the sun for light by day and has not cast off the seed of Israel, that his name be hallowed and his will be done in this study. I asked for wisdom in faith to read his word as its authors meant it, guided by his Spirit, adding nothing and altering nothing, in the name of Jesus, with thanksgiving.

## The library index (asked by the coordinator)

When I added two rows in the U0015 study, I rewrote the index in address order. The coordinator asked me to check that no other analyst's row was lost. I read the index in full (333 lines, 327 rows) and checked it three ways:
- **Row count.** The file had 326 lines before my first write and 328 after it. That is exactly my two rows, so no row was dropped by the rewrite. My second write only inserted rows.
- **Files on disk.** I walked the library one host folder at a time and looked for a saved file with no row. The only such files are:
  - files inside folders already entered as a whole ("and every page or file inside it", or a folder row);
  - `.failed-attempt` copies;
  - files whose rows give the same address under another path form.
  All of these are dated before my edit, so none points to a lost row.
- **Rows I found as they stand, and changed nothing:**
  - Two rows with the same address, Targum_Jonathan_on_Hosea.11, saved at 03:23 and 05:42, both before my edit.
  - One row added at the end after my edit (the Gallio inscription, en.wikipedia.org), out of sorted order.

## State of the work (kept so the study can be resumed exactly)

**Stage 1, the reference of facts.** I pulled, then read `facts/order-of-writing.json`.
- The counted passages lie in Psalms, Isaiah and Jeremiah, which all have ten signatures.
- The observations whose order I do not use are in Gen, Deut, Num, 1 Kgs, 2 Sam, Ezek, Mal, Heb, Matt and Luke. Malachi has eight signatures, but I use no date of it, so I signed nothing.
- Psalms and Jeremiah overlap in the reference, because the Psalms' end is open. So I take no direction of dependence between Ps 89 and Jer 33 from the order (U0412.H5).

**Stage 2, the reading.** I read:
- the assignment and its review points;
- the entry (concept list 157; named also at 4.4.4 and 4.7), with decision d06 Q48;
- the merged record Jer.P3.concept.25, and the Jeremiah hand-ons H-01, H-07 and H-08;
- the finished studies of U0025 (record and hand-ons) and U0013 (its queue lines on Jer 33:20, 22 and Isa 54:9).

Every passage was read in plain.md, with its matrix links, its `links.jsonl` record and its `queue.jsonl` lines.
- Rahlfs: Ps 88:3, 30, 37-38 (MT 89); Isa 54:9-10; 66:22; Jer 38:35-37 (MT 31:35-37); Jer 40:13 and 41:1.
- Swete: Ps 88:30, 37-38; Isa 54:10; 66:22; Jer 38:35-37; 40:13-14; 41:1.
- Ketiv and Qere in the OSHB XML: Jer 33:26; Ps 89:18, 29; Ps 72:17.
- The Apocrypha branch (`git show FETCH_HEAD:`): Sir 45:15, 24; Bar 1:11.

## The tests (stated before counting)

A passage is counted when:
- **Test 1, named.** YHWH pledges the continuance of his people (their seed or name), of David's seed or throne, or of the Levitical priests, and states the fixed order of creation as its measure or surety. The forms are:
  - "if the ordinances depart ... then";
  - "as the days of heaven", "as the sun", "as the moon";
  - "as the new heavens ... so".
- **Test 1, with the pledge that the measure grounds.** A pledge in the same word of YHWH as the measure that grounds it, when the two stand in adjacent passages (Jer 33:17-18 with 33:20-21).
- **Test 2, described.** YHWH sets the pledge in the heavens, or makes the oath that keeps the earth after the flood its pattern, without the "as long as" form (Ps 89:3; Isa 54:9-10).

Not counted by themselves (observations, with hand-ons where the matter is open):
- the fixed order itself, with no pledge to another (Gen 8:22; Ps 119:89-91; 148:6; Jer 5:22);
- a prayer or wish for a king, not YHWH's pledge (Ps 72:5, 7, 17);
- a conditioned blessing of long days (Deut 11:21);
- the heavens contrasted as perishing, without a pledge to Israel, David or the Levites (Ps 102:26-29; Isa 51:6; Matt 5:18; 24:35);
- the pledge formula without creation (Jer 35:19; 1 Kgs 2:4; Num 25:13).

## Stages 2 to 4, and the close

- Stage 1 done (no book's place needed signing). The library index check is done (see above).
- Stage 2: reading done. The counted passages and spans are in /home/user/scratch/study-07/p412.py (outside the repository): 8 passages, 0 span misses.
- Stage 3: the record was written in `record.md`, and its quotations were checked against plain.md and the printed Rahlfs, Swete and Apocrypha lines (lxxq412.txt, chk412.py): 130 quotations, 0 misses.
- Stage 4: 4 concept links were appended (psalms 2, isaiah 2; q412.py), and 7 hand-ons were written to `handed-on.jsonl` (47 quotations, 0 misses). On pull, psalms/queue.jsonl conflicted twice; every line from both sides was kept, and every line parses.

## Decisions taken in the study, and why

- **Ps 89:29-38 is counted and queued.** The entry names Ps 89:30, 37-38 among its places, but no merged record holds it for U0412. By the review's rule, a concept link is queued for every counted passage that no merged record holds. U0025's entry also includes these verses; that is a shared holding, not a reason to leave the link out.
- **Ps 89:2-5, Isa 54:9-10 and Isa 66:22 are counted by the tests and handed on (H1).** They fall outside the entry's Books field, so the extent is the council's to decide.
- **No link is queued between Jer 33 and Ps 89.** The books overlap in the order of writing, and the measures differ; I hand this on in H5. The Jeremiah record's "allusion" to Ps 89:37-38 is a connection in prose, not a link.
- **Jer 33:17-18 is counted by test 1 with 33:20-21.** The merged record holds it under its own passage id.
- **The condition of Ps 89:31-34 is not made a test.** It is recorded as bearing on H4.
- **Observations are not counted:**
  - prayers in the same measure (Ps 72; Ps 102);
  - the order of creation stated alone (Gen 8:22; Ps 119:89-91; 148:6; Jer 5:22);
  - the formula without creation (Jer 35:19; 1 Kgs 2:4).
- **Readings favoured and left open.**
  - On H7, the reading "Jacob and David" has the nearest support (33:26). All three readings are recorded and none is closed.
  - On H3, I rest on the Hebrew, as the base text, without a claim on the editions.
- **No fact was signed.** Psalms, Isaiah and Jeremiah already have ten signatures. Malachi, with 8, is used only as an observation, with no date drawn from it.

## Related waiting concepts

- **U0408** (the new and everlasting covenant) is waiting, with no record. It is the closest: Jer 31:35-37 directly follows 31:31-34, and the merged record Jer.P3.concept.25 names it as "follows and guards: the new covenant". A study of U0408 would read the same verses and would have to say how the pledge of 31:35-37 bears on the new covenant.
- **U0777** (Israel: God's word has not failed) is waiting. Rom 11:1-2 «μὴ ἀπώσατο ὁ θεὸς τὸν λαὸν αὐτοῦ» answers the question that Jer 31:37 and 33:24-26 answer. No link between them is in the matrix or the queues, and I queued none (not read to a judgment).
- U0418, U0424, U0425, U0512, U0013 and U0025 already have records.

## Prayer at the close

I prayed in secret at the close, giving thanks that the God who fixed day and night has bound his word to them, and asking that what I have recorded be true to the text and be corrected where it is not.
