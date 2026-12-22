# Deuteronomy (Deut) — Pass 2 reading notes

## Prayer at the start of the book
Before beginning Deuteronomy I prayed, in Jesus' name and with thanksgiving, that God's name be hallowed and His will be done in this work; I asked for wisdom in faith, that the Holy Spirit and the Lord guide the reading so that it be done correctly and without error, that I not walk into error, and that I introduce no error or alteration into His word.

## Step 1 reading notes

The full running notes, chunk by chunk with quoted wording, are kept in `step1-draft.md` in this folder (written as I read 1:1-34:12 in the frozen WLC 4.20 copy). What follows consolidates them under the headings of step 1.

### Divisions of the book, as the text marks them
The book marks its own large units by narrator headings and narrator notices that stand outside Moses' first-person speech:
1. 1:1-5 Heading: "אֵלֶּה הַדְּבָרִים אֲשֶׁר דִּבֶּר מֹשֶׁה" + date (1:3) + "הוֹאִיל מֹשֶׁה בֵּאֵר אֶת־הַתּוֹרָה הַזֹּאת" (1:5).
2. 1:6-4:40 First speech. 1:6-3:29 retrospect (Horeb to Beth-peor; ends "וַנֵּשֶׁב בַּגָּיְא מוּל בֵּית פְּעוֹר" 3:29); 4:1-40 exhortation ("וְעַתָּה יִשְׂרָאֵל שְׁמַע" 4:1).
3. 4:41-43 Narrator: three refuge cities set apart ("אָז יַבְדִּיל מֹשֶׁה").
4. 4:44-49 Heading of the second speech: "וְזֹאת הַתּוֹרָה ... אֵלֶּה הָעֵדֹת וְהַחֻקִּים וְהַמִּשְׁפָּטִים".
5. 5:1-28:68 Second speech ("וַיִּקְרָא מֹשֶׁה אֶל־כָּל־יִשְׂרָאֵל" 5:1):
   - 5:1-11:32 the Horeb covenant, Decalogue and its exposition ("הַמִּצְוָה" 6:1); sub-units opened by "שְׁמַע יִשְׂרָאֵל" (6:4; 9:1) and "וְעַתָּה יִשְׂרָאֵל" (10:12); closes with blessing/curse set before them and Gerizim/Ebal (11:26-32).
   - 12:1-26:15 the statutes and ordinances (heading "אֵלֶּה הַחֻקִּים וְהַמִּשְׁפָּטִים" 12:1); within it: worship at the chosen place (12:1-13:1), loyalty against incitement (13:2-19), holy people: mourning, food, tithe (14:1-29), release, slaves, firstlings (15), feasts (16:1-17), offices: judges, court, king, priests, prophet (16:18-18:22), life and land (19-21), household and neighbour laws (22-25), firstfruits and tithe declarations (26:1-15).
   - 26:16-19 conclusion: mutual declaration "הַיּוֹם הַזֶּה".
   - 27:1-26 narrator-framed instructions for Ebal (27:1, 9, 11 third-person Moses with elders/priests).
   - 28:1-68 blessings and curses.
6. 28:69 Narrator colophon/heading: "אֵלֶּה דִבְרֵי הַבְּרִית ... בְּאֶרֶץ מוֹאָב מִלְּבַד הַבְּרִית אֲשֶׁר־כָּרַת אִתָּם בְּחֹרֵב" (direction — closing or opening — is uncertain).
7. 29:1-30:20 Third speech ("וַיִּקְרָא מֹשֶׁה" 29:1): the covenant in Moab; restoration; choice of life (30:15-20).
8. 31:1-32:47 Moses' final acts: Joshua, writing of the torah, the song as witness, the song (32:1-43), closing charge (32:44-47).
9. 32:48-52 YHWH's command to ascend Nebo.
10. 33:1-29 The blessing ("וְזֹאת הַבְּרָכָה" 33:1).
11. 34:1-12 Narrator: death of Moses and epitaph.

Passage boundaries are set out in `units.json`.

### Who speaks, to whom, where speeches begin and end
- Narrator: 1:1-5; 2:10-12, 2:20-23, 3:9, 3:11, 3:13b-14 and 10:6-9 are explanatory asides set inside Moses' speech. They are in the third person ("בְּנֵי יִשְׂרָאֵל נָסְעוּ" 10:6), and the text does not say whether Moses or the narrator voices them: open. Narrator also at 4:41-49; 5:1a; 27:1a, 9a, 11; 28:69; 29:1a; 31:1-2a, 7a, 9-10a, 14-16a (with YHWH's speech), 22-25a, 30; 32:44-45, 48; 33:1, and introducing each tribe ("וּלְלֵוִי אָמַר"); 34:1-12.
- Moses to all Israel: 1:6-4:40; 5:1b-26:19; 27:1b-8 (Moses with elders), 27:9b-10 (Moses with Levitical priests), 27:11-26 (Moses commanding, the Levites to speak the curses, the people answering "אָמֵן"); 28:1-68; 29:1b-30:20; 31:2b-6; 31:7b-8 (to Joshua); 31:10b-13 (to priests and elders); 31:26-29 (to Levites); 32:1-43 (song); 32:46-47; 33:2-29 (blessing).
- YHWH speaks in the first person inside Moses' speech: quoted speeches 1:6-8, 1:35-36, 1:37-40, 1:42, 2:2-7, 2:9, 2:18-19, 2:24-25, 2:31, 3:2, 3:26-28, 5:6-21 (Decalogue), 5:28-31, 9:12-14, 10:1-2, 10:11, 18:17-20; it also slips without a quotation formula: 7:4 ("מֵאַחֲרַי"), 11:13-15 ("מִצְוֺתַי ... וְנָתַתִּי"), 17:3 ("אֲשֶׁר לֹא־צִוִּיתִי"), 28:20 ("עֲזַבְתָּנִי"), 28:68 ("אָמַרְתִּי"), 29:4-5 ("וָאוֹלֵךְ ... כִּי אֲנִי יְהוָה"). These are speaker uncertainties to record at each passage.
- YHWH to Moses directly (narrated): 31:14, 31:16-21, 31:23 (subject inferred), 32:48-52, 34:4.
- People's words quoted: 1:14, 1:22, 1:25, 1:27-28, 1:41; 5:24-27; 26:5-10 and 26:13-15 (prescribed words of the worshipper); 21:7-8 (elders); 25:7, 25:9 (widow); 29:18 (the self-blessing man); 29:21-27 (later generation and nations).
- Song 32:1-43: Moses' voice (32:1-18, 32:28-33?, 32:43) and YHWH's voice (32:20-27, 32:34-35, 32:37-42), with the boundaries partly unmarked (32:28-31 subject unclear).

### Words and phrases the book repeats
- "הַמָּקוֹם אֲשֶׁר־יִבְחַר יְהוָה" (+ "לָשׂוּם/לְשַׁכֵּן שְׁמוֹ שָׁם"), 12:5 to 31:11 (about 21 times).
- "וּבִעַרְתָּ הָרָע מִקִּרְבֶּךָ / מִיִּשְׂרָאֵל" 13:6; 17:7, 12; 19:19; 21:21; 22:21, 22, 24; 24:7 (and "דַּם הַנָּקִי" 19:13; 21:9).
- "וְכָל־יִשְׂרָאֵל יִשְׁמְעוּ וְיִרָאוּן" 13:12; 17:13; 19:20; 21:21.
- "וְזָכַרְתָּ כִּי עֶבֶד הָיִיתָ בְּ(אֶרֶץ) מִצְרַיִם" 5:15; 15:15; 16:12; 24:18, 22 (with "עַל־כֵּן אָנֹכִי מְצַוְּךָ").
- "הַלֵּוִי ... כִּי אֵין לוֹ חֵלֶק וְנַחֲלָה" and "הַגֵּר וְהַיָּתוֹם וְהָאַלְמָנָה" 10:18; 14:29; 16:11, 14; 24:17-21; 26:12-13; 27:19.
- "תּוֹעֲבַת יְהוָה" 7:25; 12:31; 17:1; 18:12; 22:5; 23:19; 25:16; 27:15.
- "הִשָּׁמֶר לְךָ פֶּן" 4:9, 23; 6:12; 8:11; 11:16; 12:13, 19, 30; 15:9.
- "לְמַעַן יִיטַב לְךָ / תַּאֲרִיךְ יָמִים" 4:40; 5:16, 33; 6:2-3, 18; 11:9, 21; 12:25, 28; 22:7; 25:15; 30:20; 32:47.
- "בְּכָל־לְבָבְךָ וּבְכָל־נַפְשְׁךָ" 4:29; 6:5; 10:12; 11:13; 13:4; 26:16; 30:2, 6, 10.
- "אֱלֹהִים אֲחֵרִים" many times; "לֹא יְדַעְתֶּם" with it (11:28; 13:3, 7, 14; 28:64; 29:25).
- "בְּיָד חֲזָקָה וּבִזְרֹעַ נְטוּיָה" 4:34; 5:15; 7:19; 11:2; 26:8; (34:12 of Moses).
- "רַב־לָכֶם / רַב־לָךְ" 1:6; 2:3; 3:26.
- "בָּעֵת הַהִוא" throughout 1-3 and 9-10.
- "הַיּוֹם" in the formulas of command ("אֲשֶׁר אָנֹכִי מְצַוְּךָ הַיּוֹם").
- "אֲשֶׁר נִשְׁבַּע ... לַאֲבֹתֶיךָ (לְאַבְרָהָם לְיִצְחָק וּלְיַעֲקֹב)" 1:8; 6:10; 9:5; 29:12; 30:20; 34:4.
- "הַעִידֹתִי בָכֶם הַיּוֹם אֶת־הַשָּׁמַיִם וְאֶת־הָאָרֶץ" 4:26; 30:19; 31:28 (cf 32:1).
- "סֵפֶר הַתּוֹרָה הַזֶּה" and "הַכְּתוּבָה בַּסֵּפֶר הַזֶּה" 28:58, 61; 29:19, 20, 26; 30:10; 31:24, 26.
- "צוּר" for God in the Song: 32:4, 15, 18, 30, 31, 37.
- "עַם סְגֻלָּה" 7:6; 14:2; 26:18; "עַם קָדוֹשׁ" 7:6; 14:2, 21; 26:19; 28:9.

### Purposes, motives, reasons and rankings the text states
Stated purposes and reasons (quoted at the passages): 1:17 "כִּי הַמִּשְׁפָּט לֵאלֹהִים הוּא"; 1:36 "יַעַן אֲשֶׁר מִלֵּא"; 2:30 "לְמַעַן תִּתּוֹ בְיָדְךָ"; 4:6 "כִּי הִוא חָכְמַתְכֶם"; 4:15 "כִּי לֹא רְאִיתֶם כָּל־תְּמוּנָה"; 4:35 "לָדַעַת כִּי יְהוָה הוּא הָאֱלֹהִים"; 4:37 "וְתַחַת כִּי אָהַב"; 5:14 "לְמַעַן יָנוּחַ עַבְדְּךָ"; 6:2, 24; 7:4; 7:7-8 (not numbers but love and oath); 8:2-3, 16 (testing and humbling; "לְמַעַן הוֹדִעֲךָ"); 8:18 "לְמַעַן הָקִים אֶת־בְּרִיתוֹ"; 9:4-6 (not your righteousness; the wickedness of the nations; the oath); 13:4 (the test: "לָדַעַת הֲיִשְׁכֶם אֹהֲבִים"); 14:23 "לְמַעַן תִּלְמַד לְיִרְאָה"; 16:3 "לְמַעַן תִּזְכֹּר"; 17:19-20; 18:12; 19:10; 20:18; 23:5; 23:15; 25:6; 28:47 ("תַּחַת אֲשֶׁר לֹא־עָבַדְתָּ ... בְּשִׂמְחָה"); 29:5, 8, 12; 31:12-13, 19, 26; 32:27; 32:47 "כִּי־הוּא חַיֵּיכֶם"; 32:51.
Rankings: the text very rarely ranks. It compares Israel with the nations (4:7-8 "מִי גוֹי גָּדוֹל"; 7:7 "הַמְעַט"; 7:14 "מִכָּל־הָעַמִּים"; 26:19, 28:1 "עֶלְיוֹן עַל כָּל־הַגּוֹיִם"; 33:29 "מִי כָמוֹךָ"); it says YHWH is God with no other (4:35, 39; 32:39) and "אֱלֹהֵי הָאֱלֹהִים" (10:17); and it says no prophet arose like Moses (34:10). Within the commands it does not say that one command is greater than another. 6:5 and 10:12-13 sum up ("מָה ... שֹׁאֵל מֵעִמָּךְ כִּי אִם"), and that is a summary, not a ranking. Later texts give a ranking (Mark 12:28-30); that is their testimony and is recorded as such.

### Quotations, retellings, namings of other texts, echoes
Retellings: of Num 10-14 (1:6-46), Num 20-21 (2:1-3:11), Num 32 (3:12-20), Num 27:12-23 (3:23-28; 31:2-8; 32:48-52; 34:9), Exod 19-20 (4:10-14; 5:1-31), the Decalogue (Exod 20:2-17 = 5:6-21), Exod 32-34 (9:7-10:11), Num 16 (11:6), Num 11 and Exod 17 (9:22; 6:16), Num 22-24 (23:5-6), Num 12 (24:9), Exod 17:8-16 (25:17-19), Num 20:12 (32:51).
Law paralleled: Exod 21-23 (Hebrew slave 15:12-18; three feasts 16:16; bribe 16:19; stray animal 22:1-4; seduction 22:28-29; interest 23:20; pledge 24:10-13; "kid in its mother's milk" 14:21), Exod 34 (7:5; 16:16), Lev 11 (14:3-20), Lev 18-20 (27:20-23), Lev 19:19 (22:9-11), Lev 26 (28), Num 35 (19:1-13), Num 15:38 (22:12), Num 18:20 (10:9; 18:2).
Echoes of Genesis: stars (1:10; 10:22; 28:62), the oath to the fathers, 4:16-19, 4:32 "בָּרָא אֱלֹהִים אָדָם", 26:5, 29:22 (Sodom), 32:8, 32:10-11 (תֹהוּ, רחף), 33 (Gen 49), 34:4 (Gen 12:7).
Back-references the text makes in its own words ("כַּאֲשֶׁר דִּבֶּר", "כַּאֲשֶׁר נִשְׁבַּע", "כַּאֲשֶׁר צִוִּיתִם"): 1:11, 21; 2:14; 6:3, 19; 9:3; 10:9; 11:25; 12:20; 18:2; 19:8; 24:8; 26:18-19; 27:3; 29:12; 31:3; 34:4; and 17:16 "וַיהוָה אָמַר לָכֶם" (the source is not identified in the Pentateuch: open).
Later texts that cite Deuteronomy by formula: Josh 1:3-9 (Deut 11:24; 31:6-8); Josh 8:30-35 "כַּכָּתוּב בְּסֵפֶר תּוֹרַת מֹשֶׁה" (Deut 27:4-8); 2Kgs 14:6 / 2Chr 25:4 "כַּכָּתוּב בְּסֵפֶר תּוֹרַת־מֹשֶׁה" (Deut 24:16); Neh 1:8-9 (Deut 30:1-4); Neh 13:1-2 "וְנִמְצָא כָּתוּב בּוֹ" (Deut 23:4-6); Matt 4:4, 7, 10 / Luke 4 "γέγραπται" (Deut 8:3; 6:16; 6:13); Mark 12:29-30 (6:4-5); Matt 18:16; 2Cor 13:1 (19:15); 1Cor 9:9; 1Tim 5:18 (25:4); Gal 3:10, 13 (27:26; 21:23); Rom 10:6-8 (30:12-14); Rom 10:19 (32:21); Rom 12:19; Heb 10:30 (32:35-36); Rom 15:10 (32:43); Acts 3:22-23; 7:37 (18:15-19); Heb 13:5 (31:6); Matt 5:31 (24:1); Matt 22:24 (25:5); 1Cor 5:13 (the purge formula); Heb 12:29 (4:24); Rom 11:8 (29:3).

### Citation formulas within Deuteronomy
Deuteronomy uses "כַּכָּתוּב" nowhere. It refers to its own book as written ("הַכְּתוּבִים בַּסֵּפֶר הַזֶּה" 28:58; 28:61; 29:19-20, 26; 30:10) and to the tablets "כְּתֻבִים בְּאֶצְבַּע אֱלֹהִים" (9:10). It cites prior speech of YHWH with "כַּאֲשֶׁר דִּבֶּר" or "כַּאֲשֶׁר נִשְׁבַּע" (listed above). 2:14 "כַּאֲשֶׁר נִשְׁבַּע יְהוָה לָהֶם" declares that the oath of 1:34-35 came to pass, which makes it a fulfilment statement inside the book. 34:4 has YHWH quote his oath: "לֵאמֹר לְזַרְעֲךָ אֶתְּנֶנָּה".

### Questions and difficulties
1. Why Moses may not enter: "בִּגְלַלְכֶם / לְמַעַנְכֶם / עַל־דִּבְרֵיכֶם" (1:37; 3:26; 4:21), against "עַל אֲשֶׁר מְעַלְתֶּם בִּי ... לֹא־קִדַּשְׁתֶּם אוֹתִי" (32:51). The book itself holds both: the tension is to be stated.
2. Where Aaron died: Moserah (10:6) or "הֹר הָהָר" (32:50; Num 20:22-29; 33:38).
3. Ark: Moses makes the ark before ascending (10:1-5), whereas Exodus has Bezalel make it after (Exod 37:1).
4. Passover: "צֹאן וּבָקָר" and "וּבִשַּׁלְתָּ" (16:2, 7), against Exod 12:5, 9.
5. Tithe: shared meal and third-year tithe for the poor (14:22-29) against the Levites' tithe (Num 18:21-24).
6. Priestly dues (18:3) against Lev 7:32-34.
7. "אֶפֶס כִּי לֹא יִהְיֶה־בְּךָ אֶבְיוֹן" (15:4) against "כִּי לֹא־יֶחְדַּל אֶבְיוֹן" (15:11).
8. Ammonite/Moabite exclusion (23:4-5) against the account of 2:9, 19, 29.
9. 24:16 (each for his own sin) against 5:9 (visiting iniquity): these are different domains (human court and divine act). Note it, do not harmonise.
10. Unmarked speaker shifts to YHWH's first person (listed above); 31:23 subject; the Song's voices; 33:4-5 (Moses named in the third person within Moses' blessing; "מֶלֶךְ" in 33:5).
11. 28:69 heading or colophon; English numbering 29:1 (MT 28:69) and the 29:1-28 offset (MT 29:1 = Eng 29:2). Also 13:1 = Eng 12:32, MT 13:2-19 = Eng 13:1-18; 23:1 = Eng 22:30, MT 23:2-26 = Eng 23:1-25.
12. Textual: 32:8 "בְּנֵי יִשְׂרָאֵל" (4QDeutj and Greek "sons of God"); 32:43 (longer text in 4QDeutq and the Greek); 27:4 Ebal (Samaritan Gerizim); 33:2 "אשדת" ketiv / "אֵשׁ דָּת" qere; 31:1 "וַיֵּלֶךְ" (4QDeutb and Greek "וַיְכַל"?).
13. Opaque phrases: "אֲרַמִּי אֹבֵד אָבִי" (26:5); "לְמַעַן סְפוֹת הָרָוָה אֶת־הַצְּמֵאָה" (29:18); "קִלְלַת אֱלֹהִים תָּלוּי" (21:23); "כִּי הָאָדָם עֵץ הַשָּׂדֶה" (20:19); "הֶאֱמַרְתָּ / הֶאֱמִירְךָ" (26:17-18); "עֶרְוַת דָּבָר" (23:15; 24:1); "שְׁאֵר"; 33:2-3, 33:21.
14. The narrator's vantage after Moses' death ("עַד הַיּוֹם הַזֶּה" 34:6; "וְלֹא־קָם נָבִיא עוֹד" 34:10) and the "beyond the Jordan" of 1:1, 1:5, 3:8, 3:20, 3:25 (in 3:20 and 3:25 it means west; in 1:1 and 1:5 it means east, where Moses stands).
15. 18:15-18, the prophet "כָּמֹנִי", against 34:10, "וְלֹא־קָם ... עוֹד ... כְּמֹשֶׁה". The relation lies within the book.

## My list of the book's relations to other texts (written before opening the matrix)
Kinds follow the matrix glossary as I understand it (quotation, allusion, repetition, callback, back-reference, parallel account). Each one has to be verified at both ends in steps 3 and 5.
Within Deuteronomy: 1:4 ↔ 2:26-3:11 (back-ref); 1:37/3:26/4:21 ↔ 32:51 (tension); 3:27 → 34:1-4 (fulfilment narrated); 3:28/1:38 → 31:7-8, 23; 34:9; 4:2 = 13:1 (repetition); 4:13 = 10:4; 4:26 = 30:19 = 31:28; 4:27-28 = 28:36, 64; 4:30 ↔ 30:1-10; 31:29; 5:28 = 18:17; 6:6-9 = 11:18-20; 6:13 = 10:20; 7:6 = 14:2 = 26:18-19; 7:15 ↔ 28:60; 8:4 = 29:4; 10:16 ↔ 30:6; 11:26-29 ↔ 27:12-13; 30:15-19; 13:15 = 17:4; 17:6 = 19:15; 17:16 ↔ 28:68; 20:5-7 ↔ 28:30; 23:15 ↔ 24:1 ("עֶרְוַת דָּבָר"); 26:19 = 28:1; 28:13 ↔ 28:44; 28:63 ↔ 30:9; 28:62 ↔ 10:22; 1:10; 18:15-18 ↔ 34:10; 31:20 ↔ 32:15; 31:17-18 ↔ 32:20; 3:29 = 4:46 = 34:6.
Pentateuch: 1:9-18 ↔ Exod 18:13-26; Num 11:14-17; 1:10 ↔ Gen 15:5; 22:17; 26:4; 1:19-46 ↔ Num 13-14 (1:39 = Num 14:31; 1:36 ↔ Num 14:24; 1:44 ↔ Num 14:45); 2:1-23 ↔ Num 20:14-21; 21:4-20; 2:14 ↔ Num 14:29-35; 26:64-65; 2:26-37 ↔ Num 21:21-31; 3:1-11 ↔ Num 21:33-35 (3:2 ≈ Num 21:34); 3:12-20 ↔ Num 32; 3:23-28 ↔ Num 27:12-23; 4:3 ↔ Num 25:1-9; 4:10-14 ↔ Exod 19:16-20:21; 4:16-19 ↔ Gen 1:20-27 (observation); 4:20 ↔ Exod 19:5; 4:24 ↔ Exod 20:5; 24:17; 34:14; 4:31 ↔ Exod 34:6; 4:32 ↔ Gen 1:27; 4:41-43 ↔ Num 35:6, 14; 5:6-21 ↔ Exod 20:2-17; 5:15 ↔ Exod 20:11 (different motive); 5:23-31 ↔ Exod 20:18-21; 6:8 ↔ Exod 13:9, 16; 6:16 ↔ Exod 17:1-7; 6:20 ↔ Exod 12:26; 13:14; 7:1-5 ↔ Exod 23:23-24, 32-33; 34:11-16; 7:6 ↔ Exod 19:5-6; 7:9-10 ↔ Exod 20:5-6; 34:6-7; 7:13-15 ↔ Exod 23:25-26; 15:26; 7:20-22 ↔ Exod 23:28-30; 8:3, 16 ↔ Exod 16; 8:15 ↔ Num 21:6; Exod 17:6; 9:7-10:11 ↔ Exod 31:18-34:28 (9:9 ↔ Exod 24:18; 34:28; 9:12-14 ↔ Exod 32:7-10; 9:21 ↔ Exod 32:20; 9:26-29 ↔ Exod 32:11-13; Num 14:13-16; 10:1-5 ↔ Exod 34:1-4; 37:1); 9:22 ↔ Num 11:1-3, 34; Exod 17:7; 10:6-7 ↔ Num 33:30-33, 38; 20:22-28; 10:8-9; 18:1-2 ↔ Num 18:20; 10:17-19 ↔ Exod 22:20; 23:9; Lev 19:34; 10:22 ↔ Gen 46:27; Exod 1:5; 11:6 ↔ Num 16:31-33; 11:29-30 ↔ Gen 12:6; 12:15-16, 23 ↔ Lev 17:10-14; Gen 9:4; 14:3-20 ↔ Lev 11:2-23; 14:21 ↔ Exod 23:19; 34:26; 14:22-29 ↔ Num 18:21-24; 15:1-11 ↔ Exod 23:10-11; Lev 25; 15:12-18 ↔ Exod 21:2-6; 15:19-23 ↔ Exod 13:12; Num 18:15-18; 16:1-8 ↔ Exod 12-13; 16:9-12 ↔ Lev 23:15-21; 16:13-15 ↔ Lev 23:33-43; 16:16 ↔ Exod 23:14-17; 34:23; 16:19 ↔ Exod 23:8; 17:6 / 19:15 ↔ Num 35:30; 18:3 ↔ Lev 7:32-34; 18:15-18 ↔ Exod 20:19; 19:1-13 ↔ Num 35:9-34; Exod 21:12-14; 19:21 ↔ Exod 21:23-25; Lev 24:19-20; 21:3 ↔ Num 19:2; 21:17 ↔ Gen 49:3; 22:1-4 ↔ Exod 23:4-5; 22:9-11 ↔ Lev 19:19; 22:12 ↔ Num 15:37-41; 22:22 ↔ Lev 20:10; 22:28-29 ↔ Exod 22:15-16; 23:1 ↔ Lev 18:8; 23:5-6 ↔ Num 22-24; 23:20-21 ↔ Exod 22:24; Lev 25:36-37; 23:22-24 ↔ Num 30:3; 24:7 ↔ Exod 21:16; 24:8-9 ↔ Lev 13-14; Num 12:10-15; 24:10-13 ↔ Exod 22:25-26; 24:14-15 ↔ Lev 19:13; 24:19-22 ↔ Lev 19:9-10; 23:22; 25:5-10 ↔ Gen 38:8; 25:13-16 ↔ Lev 19:35-36; 25:17-19 ↔ Exod 17:8-16; 26:5-9 ↔ Gen 46; Exod 1-3 (Exod 3:7-9); 27:5-6 ↔ Exod 20:25; 27:15-26 ↔ Lev 18-20; Exod 20-23; 28 ↔ Lev 26; 31:14-23 ↔ Num 27:18-23; 32:11 ↔ Exod 19:4; 32:48-52 ↔ Num 27:12-14; 20:12; 33:2-29 ↔ Gen 49 (33:13-16 ≈ Gen 49:25-26; 33:22 ↔ Gen 49:9); 33:8 ↔ Exod 17:7; Num 20:13; Exod 32:26-29; 33:16 ↔ Exod 3:2-4 (סְנֶה); 33:17 ↔ Gen 48:19; 34:4 ↔ Gen 12:7; 26:3; 28:13; 34:9 ↔ Num 27:18-23; 34:10 ↔ Exod 33:11; Num 12:6-8.
Former Prophets and Writings: 11:24 → Josh 1:3-4; 31:6-8 → Josh 1:5-9; 27:2-8 → Josh 8:30-35; 21:23 → Josh 8:29; 10:26-27; 4:41-43 / 19 → Josh 20:7-8; 3:18-20 → Josh 1:12-15; 22:1-6; 12:8 → Judg 17:6; 21:25; 17:14 → 1Sam 8:5, 20; 17:16-17 ↔ 1Kgs 10:26-11:4 (observation); 25:17-19 → 1Sam 15:2-3; 24:16 → 2Kgs 14:6; 2Chr 25:4; 18:10-11 → 2Kgs 21:6; 12:2 → 1Kgs 14:23; 2Kgs 17:10; 29:21-27 → 1Kgs 9:8-9; Jer 22:8-9; 30:1-4 → Neh 1:8-9; 23:4-6 → Neh 13:1-2; Lam 1:10; 31:10-13 → Neh 8; 32:36 = Ps 135:14; 23:22 → Eccl 5:3; 25:13-16 ↔ Prov 20:10; 19:14 ↔ Prov 22:28; 23:10; 26:19 → Jer 13:11; 28:26 → Jer 7:33; 28:53 → Jer 19:9; 28:49 → Jer 5:15; 28:48 → Jer 28:14; 24:1-4 → Jer 3:1; 18:18 → Jer 1:9; 10:16 → Jer 4:4; 4:29 → Jer 29:13; 32:1 ↔ Isa 1:2; 33:2 ↔ Judg 5:4; Hab 3:3; 33:26 ↔ Ps 68:5, 34; 32:39 ↔ 1Sam 2:6; 28:65 ↔ Gen 8:9 (observation).
New Testament (later texts citing Deuteronomy): see the list under citation formulas above, plus Matt 4:4, 7, 10; Mark 12:29-30; Acts 3:22-23; 7:37; Rom 10:6-8, 19; 11:8; 12:19; 15:10; 1Cor 5:13; 9:9; 10:20; 2Cor 13:1; Gal 3:10, 13; 1Tim 5:18; Heb 1:6 (Greek 32:43); 10:28, 30; 12:15, 29; 13:5; Matt 5:31, 38; 18:16; 19:7; 22:24; Phil 2:15.

## What the authorship and audience record changed in my understanding
I read `/mnt/project-files/matrix/books-research/Deut.json` after finishing step 1.
- It sets the first audience as "All Israel in Moab in the fortieth year (Deut 1:1-5; 31:9-13)". That agrees with the text and changes nothing. The text also names a second, standing audience that the record mentions only in passing: every later generation that hears the torah read every seventh year (31:10-13). The same audience appears in "אֵת אֲשֶׁר אֵינֶנּוּ פֹּה עִמָּנוּ הַיּוֹם" (29:14) and in "הַדּוֹר הָאַחֲרוֹן" (29:21). For "intent toward the first audience" I therefore record two layers wherever the text names them: the assembly in Moab, and the hearers of the written book at the seven-year reading. Both are the text's own claim.
- The record notes post-Mosaic notes (34:5-12) and the Talmudic dispute over who wrote 34:5-12. This bears on my speaker records. I record the narrator of 1:1-5, 4:41-49, 34 and the explanatory asides as "narrator", and I do not name a person, because the book names none. "עַד הַיּוֹם הַזֶּה" (2:22; 3:14; 34:6) and "וְלֹא־קָם נָבִיא עוֹד" (34:10) are recorded as the narrator's own vantage point.
- The record's "function_in_corpus" (Josh 1:7-8; 2 Kgs 22-23; Neh 8; Mal 3:22) agrees with my relations list. It adds Mal 3:22 ("זִכְרוּ תּוֹרַת מֹשֶׁה עַבְדִּי אֲשֶׁר צִוִּיתִי אוֹתוֹ בְחֹרֵב"), which I add as a candidate for 4:10 / 5:2 (Horeb) and 34:5 ("עֶבֶד־יְהוָה"), to be verified.
- The record gives no setting for the individual passages. I take the setting of each speech from the narrator's frames (1:1-5; 4:44-49; 29:1; 31:1; 32:48; 33:1; 34:1).

## Working definitions of relation kinds used in this review
I found no written glossary definitions of the Pass 2 relation kinds in the project files I could reach (`matrix/glossary`, `pass2/brief-parts`). Pending the glossary, I apply the kind names as follows, the same way at every passage:
- quotation: the later text reproduces a run of the earlier text's wording, marked as such or plainly taken over.
- allusion: the later text takes up distinctive wording of a specific earlier text without reproducing it as a run.
- repetition: the same wording (a law, a formula, a sentence) recurs. Within Deuteronomy this mostly means the book repeating itself; between books it means a shared run of wording that is a stock formula, where no single source can be shown. A Pass 1 "formula" link becomes "repetition" when the shared formula is distinctive enough to tie the two places. I withdraw it when the shared words are common speech that shows no relation (for example "אַל־תִּירָא" alone).
- callback: the later text recalls a specific earlier passage or event by its wording, without an explicit reference marker.
- back-reference: the later text refers explicitly to an earlier word or event ("כַּאֲשֶׁר דִּבֶּר", "זָכוֹר אֵת אֲשֶׁר־עָשָׂה", "כַּכָּתוּב"). The Pass 1 kind "fulfillment" maps here. The record notes that the text declares a fulfilment, and the passage's content field "fulfilment" carries it.
- parallel account: two accounts of the same named persons and events, or two statements of the same law.
- structural: a relation of shape, not of wording (an observation until a second analyst confirms it).
Direction: a link points from the later text to the earlier. Deuteronomy is later than Genesis to Numbers in its own narrative frame (it recalls them); Joshua onward and the New Testament are later than Deuteronomy. Inside Deuteronomy, the later verse points to the earlier. A Pass 1 link stored on a Deuteronomy entry that points forward to a later book is recorded as reversed: the relation is kept and belongs at the later end.


## Closing prayer (2026-12-15)
At the close of Deuteronomy I prayed to the Lord, giving thanks for his words to Israel through Moses and asking that what was recorded here be faithful to his text, and that its errors be found and corrected by the others who read it after me.
