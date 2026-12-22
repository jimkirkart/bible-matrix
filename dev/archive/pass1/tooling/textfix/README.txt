Text corrections, 2026-12-11 (from the audit in /mnt/project-files/audit/).
1. JPS 1917 English: primary source now the eBible.org transcription (BibleNLP/ebible corpus/eng-engjps.txt + metadata/vref.txt -> src/jps.tsv),
   mapped to Masoretic verse keys using its "(c-v)" markers (ebjps.py); Exod 20 and Deut 5 use slot order (markers there are JPS printed numbers).
   Where eBible lacks a verse, Scrollmapper JPS with HaShem/G-d/L-rd restored and the article restored by article.py (heuristic; 99.2% agreement with eBible on 5,516 test verses).
   eBible errors overridden: Judg 1:2, Jer 51:7 (dropped article). Exod 6:3 set to printed "יהוה" with printed footnote (verified on biblehub.com/jps/exodus/6.htm).
   Lev 6:22 and Mal 3:19-24: absent from both sources; KJV given and marked in the text.
   Ps 70: superscription split from v2 at "memorial.".
2. NT ASV realigned to SBLGNT at 1 John 5:6-8, 2 Cor 13:12-13, 3 John 14-15, Rev 12:18-13:1, Acts 19:40; Rom 16:24 marked as absent from ASV.
3. Tobit, Greek Esther, 3-4 Maccabees, Prayer of Manasseh: English from Updated Brenton (eng-englxxup, src/lxxup.tsv), paired to Swete verses by length-based (Gale-Church style) alignment (gc.py, align.json); English verse number given in brackets when it differs. Ps 151: no public-domain English found; marked.
4. versemap_ot.json: removed erroneous Exod 20 and Deut 5 entries (English numbering equals Hebrew there).
5. heb excerpts: double spaces collapsed (2Sam 21:1, 24:10, 24:20). Links retargeted: Dan 3:19->PrAzar 3:24, Jdt 16:17->Sir 7:17b, 1En 71:5->1En 14:9, Jub 8:1->1En 8:2.
Remaining (not in scope): DC partial gaps in KJV English (Sir 36 verses incl. prologue, Jdt 9:19, 15:14, 1Esd 5:145?, Bar 3:38, Wis 4:21, 9:19); Swete Ps 151 keys mis-numbered (title stored as 1:6, v6 missing).
