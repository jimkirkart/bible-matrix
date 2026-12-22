# Lamentations (Lam): Pass 2 reading notes

Prayer at the start of the book (2026-12-16): I prayed to the Father in the name of Jesus, hallowing His name and seeking His kingdom and will, asking for wisdom in faith, that the work on Lamentations be guided by the Holy Spirit and the Lord, done correctly and with reverence for His word, that I not walk into error nor introduce any error or alteration into His word; I gave thanks.

Text read: Westminster Leningrad Codex 4.20 via the frozen copy prep/editions/Lam.tsv, read whole (1.1-5.22) through `p2.py text Lam` before opening the matrix or the authorship record. Verse numbering is Masoretic; it agrees with the English in this book. Homographs checked in the word index at this stage: 1.8 לְנִידָה is lemma 5206 (נִידָה), not 5079 (נִדָּה), which stands in 1.17 לְנִדָּה.

## 1. Divisions of the book as the text marks them

- Five poems, each closed by a petuha {פ}: 1.22, 2.22, 3.66, 4.22, 5.22 (with a further {פ} after 5.18).
- Poems 1, 2 and 4 open with אֵיכָה (1.1, 2.1, 4.1; repeated 4.2). Poem 3 opens אֲנִי הַגֶּבֶר; poem 5 opens זְכֹר יְהוָה.
- Poems 1-4 are alphabetic acrostics. In poems 1, 2 and 4 each verse begins with the next letter (22 verses). In poem 3 each letter begins three verses (66 verses), and the setumot {ס} fall after each triplet. Poem 1 has ע before פ (1.16 עַל־אֵלֶּה, 1.17 פֵּרְשָׂה); poems 2, 3 and 4 have פ before ע (2.16 פָּצוּ / 2.17 עָשָׂה; 3.46-48 פ / 3.49-51 ע; 4.16 פְּנֵי / 4.17 עוֹדֵינוּ). Poem 5 has 22 verses but is not an acrostic.
- The acrostic gives the stanza, not the passage. Passages are decided below by the author's point. Where the point runs across a stanza line, the passage follows the point (3.27-28, 3.48-49, 3.60-61, 3.20-21; see units.json).

Movements I read (sections):
- Poem 1: 1.1-11 a narrator speaks of the city in the third person, with the city's own cries breaking in at 1.9c (רְאֵה יְהוָה אֶת־עָנְיִי) and 1.11c (רְאֵה יְהוָה וְהַבִּיטָה); 1.12-22 the city speaks in the first person (to passers-by 1.12, to the peoples 1.18, to YHWH 1.20-22), interrupted by the narrator at 1.17.
- Poem 2: 2.1-10 the narrator tells what אֲדֹנָי did in his anger (third person); 2.11-19 the narrator speaks of his own grief (כָּלוּ בַדְּמָעוֹת עֵינַי), then addresses the daughter of Jerusalem (2.13-17) and calls her to cry to the Lord (2.18-19); 2.20-22 Zion herself prays (רְאֵה יְהוָה וְהַבִּיטָה, בְּתוּלֹתַי וּבַחוּרַי, אֲשֶׁר־טִפַּחְתִּי וְרִבִּיתִי).
- Poem 3: 3.1-20 one man (אֲנִי הַגֶּבֶר) tells what "he" did to him, the agent named only at 3.18 (מֵיְהוָה); 3.21-39 the man turns to hope (זֹאת אָשִׁיב אֶל־לִבִּי עַל־כֵּן אוֹחִיל) and to sayings about YHWH and about man; 3.40-47 first person plural: a call to search and return, a confession, and a complaint to God; 3.48-66 first person singular again: weeping, the pit, the call that was heard, and a petition against the enemies.
- Poem 4: 4.1-16 the narrator contrasts former and present Zion and gives causes (4.6, 4.11, 4.13); 4.17-20 first person plural (עוֹדֵינוּ תִּכְלֶינָה עֵינֵינוּ); 4.21-22 address to the daughter of Edom and the daughter of Zion.
- Poem 5: 5.1-18 first person plural prayer to YHWH describing the community's state; 5.19-22, after the {פ}, address to YHWH on his throne, question, petition and final clause.

## 2. Who speaks, to whom, and where each speech begins and ends

- 1.1-9b narrator about the city (third person feminine). 1.9c the city: רְאֵה יְהוָה אֶת־עָנְיִי כִּי הִגְדִּיל אוֹיֵב. 1.10-11b narrator; 1.10 addresses YHWH in the second person (אֲשֶׁר צִוִּיתָה). 1.11c the city: רְאֵה יְהוָה וְהַבִּיטָה כִּי הָיִיתִי זוֹלֵלָה.
- 1.12-16 the city to כָּל־עֹבְרֵי דֶרֶךְ, about what YHWH did; 1.17 narrator (third person, פֵּרְשָׂה צִיּוֹן בְּיָדֶיהָ); 1.18-19 the city to כָל־הָעַמִּים (qere); 1.20-22 the city to YHWH.
- 2.1-10 narrator about אֲדֹנָי / יְהוָה and Zion; 2.11-12 narrator in the first person (עֵינַי, מֵעַי, כְּבֵדִי, בַּת־עַמִּי); 2.13-17 narrator to the daughter of Jerusalem (second person feminine), quoting the passers-by (2.15 הֲזֹאת הָעִיר...) and the enemies (2.16 בִּלָּעְנוּ...); 2.18a "their heart cried to the Lord" (צָעַק לִבָּם); 2.18b-19 imperatives to חוֹמַת בַּת־צִיּוֹן; 2.20-22 Zion to YHWH. Who "their heart" (2.18a) refers to is not stated.
- 3.1-20 the man (הַגֶּבֶר), of an unnamed "he"; 3.19 he addresses God (זְכָר־עָנְיִי, imperative or infinitive); 3.21-24 the man to himself (אָמְרָה נַפְשִׁי), with 3.23 addressed to YHWH (אֱמוּנָתֶךָ); 3.25-39 general sayings in the third person; 3.40-47 "we" (3.40-41 cohortatives, 3.42 confession, 3.42b-45 "you"); 3.46-47 "we"; 3.48-66 "I" to YHWH (3.55-66).
- 4.1-16 narrator (בַּת־עַמִּי 4.3, 4.6, 4.10), quoting a cry at 4.15 (סוּרוּ טָמֵא...) and a saying among the nations (אָמְרוּ בַּגּוֹיִם); 4.17-20 "we"; 4.21-22 the speaker addresses the daughter of Edom and the daughter of Zion. 4.21-22 states what YHWH will do, but no formula names it as YHWH's word.
- 5.1-22 "we" to YHWH throughout.

## 3. Words and phrases the book repeats

- אֵיכָה 1.1, 2.1, 4.1, 4.2.
- אֵין מְנַחֵם / מְנַחֵם: 1.2, 1.9, 1.16 (רָחַק מִמֶּנִּי מְנַחֵם), 1.17, 1.21; 2.13 וַאֲנַחֲמֵךְ.
- רְאֵה יְהוָה / הַבִּיטָה: 1.9, 1.11 (רְאֵה יְהוָה וְהַבִּיטָה), 1.12 (הַבִּיטוּ וּרְאוּ, to passers-by), 1.20, 2.20 (רְאֵה יְהוָה וְהַבִּיטָה), 3.50 (וְיֵרֶא יְהוָה), 3.59-60 (רָאִיתָה twice), 3.63 (הַבִּיטָה), 5.1 (הַבִּיטָה וּרְאֵה); negated 3.36 (אֲדֹנָי לֹא רָאָה) and 4.16 (לֹא יוֹסִיף לְהַבִּיטָם).
- עֳנִי: 1.3, 1.7, 1.9, 3.1, 3.19; 1.7 עָנְיָהּ וּמְרוּדֶיהָ = 3.19 עָנְיִי וּמְרוּדִי.
- יגה (hiphil, "afflict"): 1.5 הוֹגָהּ, 1.12 הוֹגָה, 3.32 הוֹגָה, 3.33 וַיַּגֶּה; 1.4 נּוּגוֹת.
- עלל: noun עוֹלָל "child" 1.5, 2.11, 2.19, 2.20, 4.4; verb עוֹלֵל "deal with" 1.12, 1.22 (twice), 2.20, 3.51.
- יוֹם אַף: 1.12 (בְּיוֹם חֲרוֹן אַפּוֹ), 2.1 (בְּיוֹם אַפּוֹ), 2.21 (בְּיוֹם אַפֶּךָ), 2.22 (בְּיוֹם אַף־יְהוָה); אַף also 2.3, 2.6, 3.43, 3.66, 4.11.
- מוֹעֵד: 1.4, 1.15, 2.6 (twice), 2.7, 2.22.
- לֹא חָמַל: 2.2, 2.17, 2.21, 3.43.
- בִּלַּע: 2.2, 2.5 (twice), 2.8, 2.16.
- כְּאוֹיֵב / כְּצָר: 2.4, 2.5.
- אֵשׁ: 1.13, 2.3, 2.4, 4.11.
- שָׁפַךְ: 2.4, 2.11, 2.12, 2.19, 4.1, 4.11, 4.13.
- שֶׁבֶר בַּת־עַמִּי: 2.11, 3.48, 4.10; שִׁבְרֵךְ 2.13.
- tears and eyes: 1.2, 1.16 (עֵינִי עֵינִי יֹרְדָה מַּיִם), 2.11, 2.18, 3.48-49, 3.51, 4.17, 5.17.
- פֶּשַׁע / פשע: 1.5, 1.14, 1.22, 3.42. חטא: 1.8, 3.39, 4.6, 4.13, 4.22, 5.7, 5.16. עָוֺן: 2.14, 4.6, 4.13, 4.22 (twice), 5.7. מרה: 1.18, 1.20 (twice), 3.42.
- שוב in many senses: 1.8, 1.11, 1.13, 1.16, 1.19, 2.3, 2.8, 2.14, 3.3, 3.21, 3.40, 3.64, 5.21.
- עֹבְרֵי דֶרֶךְ 1.12, 2.15. פָּצוּ עָלַיִךְ פִּיהֶם כָּל־אוֹיְבַיִךְ 2.16 = פָּצוּ עָלֵינוּ פִּיהֶם כָּל־אֹיְבֵינוּ 3.46.
- דָּרַךְ קַשְׁתּוֹ 2.4, 3.12. בָּדָד 1.1, 3.28. מִימֵי קֶדֶם 1.7, 2.17; כְּקֶדֶם 5.21. זנח 2.7, 3.17, 3.31. שָׁמֵם 1.4, 1.13, 1.16, 3.11, 5.18. דָּוֶה / דַוָּי 1.13, 1.22, 5.17. חוּצוֹת 2.19, 2.21, 4.1, 4.5, 4.8, 4.14; בְּרֹאשׁ כָּל־חוּצוֹת 2.19, 4.1. לֹא יוֹסִיף 4.15, 4.16, 4.22. חֶרְפָּה 3.30, 3.61, 5.1. כֹּהֲנִים and נְבִיאִים 1.4, 1.19, 2.6, 2.9, 2.14, 2.20, 4.13, 4.16. זכר 1.7, 1.9, 2.1, 3.19-20, 5.1.

## 4. Statements of purpose, motive or reason; rankings

Reasons stated:
- 1.5 כִּי־יְהוָה הוֹגָהּ עַל רֹב־פְּשָׁעֶיהָ (reason for the enemies' rise).
- 1.8 חֵטְא חָטְאָה יְרוּשָׁלִַם עַל־כֵּן לְנִידָה הָיָתָה; כִּי־רָאוּ עֶרְוָתָהּ.
- 1.9 לֹא זָכְרָה אַחֲרִיתָהּ (her failure to consider her end, stated before her fall).
- 1.11 נָתְנוּ מַחֲמַדֵּיהֶם בְּאֹכֶל לְהָשִׁיב נָפֶשׁ (purpose); 1.19 כִּי־בִקְשׁוּ אֹכֶל לָמוֹ וְיָשִׁיבוּ אֶת־נַפְשָׁם (purpose).
- 1.15 קָרָא עָלַי מוֹעֵד לִשְׁבֹּר בַּחוּרָי (purpose of the Lord's appointed time).
- 1.16 כִּי־רָחַק מִמֶּנִּי מְנַחֵם; כִּי גָבַר אוֹיֵב.
- 1.18 צַדִּיק הוּא יְהוָה כִּי פִיהוּ מָרִיתִי (ground for declaring YHWH righteous).
- 1.20 כִּי מָרוֹ מָרִיתִי. 1.21 כִּי אַתָּה עָשִׂיתָ. 1.22 כַּאֲשֶׁר עוֹלַלְתָּ לִי עַל כָּל־פְּשָׁעָי (measure); כִּי־רַבּוֹת אַנְחֹתַי (ground of the plea).
- 2.8 חָשַׁב יְהוָה לְהַשְׁחִית חוֹמַת בַּת־צִיּוֹן (YHWH's purpose, stated).
- 2.14 וְלֹא־גִלּוּ עַל־עֲוֺנֵךְ לְהָשִׁיב שְׁבוּתֵךְ (the purpose the prophets failed to serve).
- 2.17 עָשָׂה יְהוָה אֲשֶׁר זָמָם בִּצַּע אֶמְרָתוֹ אֲשֶׁר צִוָּה מִימֵי־קֶדֶם (YHWH did what he planned; he fulfilled a word commanded from days of old).
- 2.19 עַל־נֶפֶשׁ עוֹלָלַיִךְ (for the life of her children: the object of the plea).
- 3.21 / 3.24 עַל־כֵּן אוֹחִיל (ground of hope); 3.22 כִּי לֹא־תָמְנוּ כִּי לֹא־כָלוּ רַחֲמָיו.
- 3.28 כִּי נָטַל עָלָיו. 3.31-33 כִּי לֹא יִזְנַח לְעוֹלָם אֲדֹנָי / כִּי אִם־הוֹגָה וְרִחַם / כִּי לֹא עִנָּה מִלִּבּוֹ (grounds; 3.33 states the Lord's disposition: he does not afflict "from his heart").
- 3.39 עַל־חֲטָאָיו (qere). 3.42 נַחְנוּ פָשַׁעְנוּ וּמָרִינוּ אַתָּה לֹא סָלָחְתָּ.
- 3.44 מֵעֲבוֹר תְּפִלָּה (purpose of the cloud: so that prayer not pass).
- 4.6 the iniquity of the daughter of my people greater than the sin of Sodom (a ranking; see below).
- 4.11 כִּלָּה יְהוָה אֶת־חֲמָתוֹ. 4.13 מֵחַטֹּאת נְבִיאֶיהָ עֲוֺנוֹת כֹּהֲנֶיהָ (cause). 4.15 כִּי נָצוּ גַּם־נָעוּ. 4.16 פְּנֵי יְהוָה חִלְּקָם.
- 4.22 תַּם־עֲוֺנֵךְ ... לֹא יוֹסִיף לְהַגְלוֹתֵךְ; פָּקַד עֲוֺנֵךְ בַּת־אֱדוֹם גִּלָּה עַל־חַטֹּאתָיִךְ.
- 5.7 אֲבֹתֵינוּ חָטְאוּ ... וַאֲנַחְנוּ עֲוֺנֹתֵיהֶם סָבָלְנוּ; 5.16 אוֹי־נָא לָנוּ כִּי חָטָאנוּ; 5.17 עַל־זֶה ... עַל־אֵלֶּה; 5.20 לָמָּה; 5.22 כִּי אִם־מָאֹס מְאַסְתָּנוּ.

Rankings the text makes:
- 4.6 וַיִּגְדַּל עֲוֺן בַּת־עַמִּי מֵחַטַּאת סְדֹם (greater than; ground: Sodom was overturned in a moment).
- 4.9 טוֹבִים הָיוּ חַלְלֵי־חֶרֶב מֵחַלְלֵי רָעָב (better than; ground: the famine-slain waste away).
Comparisons that are not rankings of importance (gradation or simile): 4.7-8 (זַכּוּ ... מִשֶּׁלֶג, חָשַׁךְ מִשְּׁחוֹר), 4.19 (קַלִּים ... מִנִּשְׁרֵי שָׁמָיִם), 2.13 (גָדוֹל כַּיָּם שִׁבְרֵךְ), 1.12 (אִם־יֵשׁ מַכְאוֹב כְּמַכְאֹבִי, a question). The three טוֹב sayings of 3.25-27 are statements that a thing is good, not rankings.

## 5. Places where the book quotes, retells or names another text, or seems to echo one (my list, before the matrix)

Named: 4.6 Sodom (סְדֹם הַהֲפוּכָה) names the account of Genesis 19. 4.20 מְשִׁיחַ יְהוָה (a title used in the books of Samuel). 5.6 Egypt and Assyria. 4.21 Edom and Uz.

Commands or words referred to by the text:
- 1.10 אֲשֶׁר צִוִּיתָה לֹא־יָבֹאוּ בַקָּהָל לָךְ: refers to a command of YHWH that certain nations not enter his assembly; to be read against Deut 23:4.
- 2.17 בִּצַּע אֶמְרָתוֹ אֲשֶׁר צִוָּה מִימֵי־קֶדֶם: refers to a word YHWH commanded long ago; the text does not say which. Candidates to read: Lev 26, Deut 28, Deut 32, 2 Kgs 21:13.
- 1.17 צִוָּה יְהוָה לְיַעֲקֹב סְבִיבָיו צָרָיו (a command, not a citation).

Echoes to test in step 3 (wording at both ends to be read and quoted):
- Deut 28 and Lev 26 (the covenant curses): 1.3 (בַגּוֹיִם ... מָנוֹחַ / Deut 28:65), 1.5 (לְרֹאשׁ / Deut 28:44; הָלְכוּ שְׁבִי / Deut 28:41), 1.14 and 5.5 (עֹל ... עַל־צַוָּאר / Deut 28:48), 2.20 and 4.10 (eating children / Deut 28:53-57, Lev 26:29), 4.16 and 5.12 (לֹא נָשָׂאוּ פְּנֵי ... זְקֵנִים לֹא חָנָנוּ / Deut 28:50), 4.19 (נֶשֶׁר / Deut 28:49), 5.7 (עֲוֺנוֹת אֲבֹתֵינוּ / Lev 26:39-40), 5.22 (מָאַס / Lev 26:44).
- Deut 32: 1.20 (מִחוּץ שִׁכְּלָה־חֶרֶב / Deut 32:25), 4.11 (fire and foundations / Deut 32:22).
- Lev 19:32 and 5.12 (וְהָדַרְתָּ פְּנֵי זָקֵן / פְּנֵי זְקֵנִים לֹא נֶהְדָּרוּ). Lev 13:45 and 4.15 (טָמֵא טָמֵא יִקְרָא / סוּרוּ טָמֵא קָרְאוּ). Exod 20:5 / 34:7 and 4.22, 5.7 (פֹּקֵד עֲוֺן אָבוֹת). Exod 34:6 and 3.22-32 (רַחוּם, רַב־חֶסֶד). Num 11:1 and 3.39 (the only other hithpolel of אנן). Num 6:25-26 and 4.16 (face of YHWH; lifting the face).
- Gen 19:24-25 and 4.6 (named). Gen 8:9 and 1.3 (לֹא־מָצְאָה ... מָנוֹחַ).
- Kings and Chronicles, same events: 2 Kgs 21:13 and 2.8 (נָטָה קָו on Jerusalem); 2 Kgs 24:3-4 and 3.42, 4.13 (לִסְלֹחַ; shed blood); 2 Kgs 25:4-7 / Jer 52:7-11 / Jer 39:4-7 and 1.3, 4.19-20 (pursuit and capture of the king); 2 Kgs 25:9 / 2 Chr 36:19 and 1.10, 2.7, 4.11 (מַחֲמַדֶּיהָ, burning); 2 Kgs 23:27 and 5.22 (וּמָאַסְתִּי אֶת־הָעִיר הַזֹּאת); 2 Kgs 6:28-29 and 4.10 (בשל children).
- Psalms: Ps 143:3 and 3.6 (הוֹשִׁיבַנִי בְמַחֲשַׁכִּים כְּמֵתֵי עוֹלָם); Ps 102:13 and 5.19 (וְאַתָּה יְהוָה לְעוֹלָם תֵּשֵׁב ... לְדֹר וָדֹר), with Ps 102:20-21 and 3.34, 3.50; Ps 89:39-52 and 2.2-7, 2.17, 3.22-23, 4.20, 5.22 (נֵאַרְתָּה, זָנַחְתָּ, חִלַּלְתָּ לָאָרֶץ, מִבְצָרָיו, הֲרִימוֹתָ ... צָרָיו הִשְׂמַחְתָּ ... אוֹיְבָיו, חַסְדֵי יְהוָה ... אֱמוּנָתְךָ, מְשִׁיחֶךָ); Ps 74 and 79 and 1.10, 2.6-9, 5.1, 5.20 (communal laments over the sanctuary); Ps 77:8-10 and 3.31-32 (יִזְנַח אֲדֹנָי, חֶסֶד, רַחֲמִים); Ps 42 and 3.20-24 (עָלַי נַפְשִׁי תִשְׁתּוֹחָח, הוֹחִילִי); Ps 48:3 and 50:2 and 2.15 (מְשׂוֹשׂ כָּל־הָאָרֶץ, מִכְלַל־יֹפִי, introduced as what was said: שֶׁיֹּאמְרוּ); Ps 22:14 and 2.16, 3.46 (פָּצוּ עָלַי פִּיהֶם); Ps 35 and 2.16, 3.52, 3.58-59, 1.21 (חִנָּם, חָרַק שֵׁן, רָאֲתָה עֵינֵינוּ, רִיב, שְׂמֵחִים רָעָתִי); Ps 88:7 and 3.6, 3.55 (בּוֹר תַּחְתִּיּוֹת, מַחֲשַׁכִּים); Ps 119:57 and 3.24 (חֶלְקִי יְהוָה); Ps 28:4 and 3.64 (כְּמַעֲשֵׂה יְדֵיהֶם ... הָשֵׁב גְּמוּלָם); Ps 33:9 and 3.37 (אָמַר וַיֶּהִי ... צִוָּה); Ps 106:45 and 3.32 (כְּרֹב חֲסָדָו); Ps 31:14, 23 and 2.22, 3.54-56; Ps 137:6-7 and 4.4, 4.21; Ps 80:4 and 5.21 (הֲשִׁיבֵנוּ); Ps 13:2, Ps 74:1 and 5.20; Ps 9:14, 25:18, 119:153 (רְאֵה עָנְיִי) and 1.9.
- Job: 3.7-9 and Job 19:7-8; 3.12-13 and Job 16:12-13; 3.14 and Job 30:9 (נְגִינָתָם); 3.15 and Job 9:18 (יַשְׂבִּעַנִי מַמְּרֹרִים); 3.30 and Job 16:10 (בְּחֶרְפָּה הִכּוּ לְחָיָי); 2.10 and Job 2:12-13; 2.11 and Job 16:13 (יִשְׁפֹּךְ לָאָרֶץ); 5.16 and Job 19:9 (עֲטֶרֶת רֹאשִׁי); 3.2 and Job 12:25 (חֹשֶׁךְ וְלֹא־אוֹר).
- Isaiah: Isa 47:1-9 and 1.1, 1.8-9 (לֹא זָכַרְתְּ אַחֲרִיתָהּ, widow, nakedness, sitting); Isa 52:11 and 4.15 (סוּרוּ סוּרוּ ... טָמֵא אַל־תִּגָּעוּ); Isa 51:17-23 and 2.13, 2.19, 3.47, 4.21 (מִי אֲנַחֲמֵךְ, הַשֶּׁבֶר, בְּרֹאשׁ כָּל־חוּצוֹת, the cup passed on); Isa 49:14-15 and 5.20 (עֲזָבַנִי ... שְׁכֵחָנִי); Isa 40:1-2 and 1.2 etc., 4.22 (נַחֲמוּ, עֲוֺנָהּ); Isa 50:6 and 3.30 (לְמַכִּים וּלְחָיַי); Isa 59:3 and 4.14 (נְגֹאֲלוּ בַדָּם); Isa 30:7 and 4.17 (הֶבֶל ... יַעְזֹרוּ); Isa 24:17 and 3.47 (פַּחַד וָפַחַת); Isa 3:26 and 1.4, 2.10 (gates mourn, sitting on the ground); Isa 63:15-64:11 and 3.50, 5.1-22 (הַבֵּט מִשָּׁמַיִם וּרְאֵה, אַל־תִּקְצֹף ... עַד־מְאֹד, Zion a desolation); Isa 1:5 and 1.22 (לֵבָב דַּוָּי); Isa 13:13 (בְּיוֹם חֲרוֹן אַפּוֹ) and 1.12.
- Jeremiah: Jer 14:17-22 and 1.16, 2.18, 3.48-49, 5.1, 5.7, 5.16, 5.19, 5.22 (tears day and night, not ceasing, שֶׁבֶר ... בַּת־עַמִּי, הֲמָאֹס מָאַסְתָּ, עֲוֺן אֲבוֹתֵינוּ כִּי חָטָאנוּ, זְכֹר, כִּסֵּא); Jer 8:11, 8:18-23 and 1.22, 2.11, 2.13-14 (לִבִּי דַוָּי, שֶׁבֶר בַּת־עַמִּי, false healing by prophet and priest); Jer 6:25, 20:3, 20:10, 46:5, 49:29 and 2.22 (מָגוֹר מִסָּבִיב); Jer 31:18 and 5.21 (הֲשִׁיבֵנִי וְאָשׁוּבָה); Jer 9:14, 23:15 and 3.15, 3.19 (לַעֲנָה, רֹאשׁ); Jer 13:18, 13:22, 13:26 and 1.8-9, 5.16 (שׁוּלַיִךְ, עֲטֶרֶת); Jer 4:13 and 4.19, 5.16 (קַלּוּ מִנְּשָׁרִים, אוֹי לָנוּ); Jer 25:15-21, 49:12 and 4.21 (the cup; Edom; Uz); Jer 30:12-17 and 2.13 (שִׁבְרֵךְ, healing, lovers forgetting); Jer 37:5-10 and 4.17 (Egypt's army as help); Jer 2:18, 2:36 and 5.6 (Egypt and Assyria); Jer 15:17 and 3.28 (בָּדָד יָשַׁבְתִּי); Jer 14:2 and 2.8 (אָבְלָה ... אֻמְלָלוּ); Jer 38:6 and 3.53 (the pit; to be read, not presumed).
- Ezekiel: Ezek 7 (2-6 קֵץ בָּא; 15 sword outside, famine inside; 18 sackcloth; 19 gold in the streets, נִדָּה, day of wrath; 26 חָזוֹן ... נָבִיא, תּוֹרָה) and 1.20, 2.9-10, 4.1, 4.18; Ezek 12:13, 17:20, 19:4, 19:8 and 1.13, 4.20 (net spread, captured in their pit); Ezek 13:6-10, 22:25-28 and 2.14, 4.13 (חָזוּ שָׁוְא, תָפֵל, prophets and priests, shedding blood); Ezek 16:36-37, 23 and 1.8, 1.19 (lovers seeing nakedness); Ezek 16:46-51 and 4.6 (Jerusalem compared with Sodom); Ezek 36:17 and 1.8-9, 1.17 (טֻמְאַת הַנִּדָּה); Ezek 37:11 and 3.18, 3.54 (אָבְדָה תִקְוָתֵנוּ נִגְזַרְנוּ, introduced as what they say); Ezek 27:30-31 and 2.10 (mourning formulas).
- Minor prophets: Amos 5:18-20 and 3.2 (חֹשֶׁךְ וְלֹא־אוֹר of the day of YHWH); Amos 8:2, 8:10 and 4.18, 5.15 (בָּא הַקֵּץ; הָפַכְתִּי ... לְאֵבֶל); Hos 2:13 and 2.6, 5.15 (מוֹעֵד, שַׁבָּת, מָשׂוֹשׂ ceased); Hos 14:2 and 3.40 (שׁוּבָה ... עַד יְהוָה); Hab 2:16 and 4.21 (the cup passing, also you); Zeph 2:2-3 and 2.22, 3.29 (יוֹם אַף־יְהוָה, אוּלַי); Mic 3:12 and 5.18 (Zion and the temple mount laid waste); Mic 7:9 and 3.58-59 (יָרִיב רִיבִי וְעָשָׂה מִשְׁפָּטִי); Obad 16 and 4.21; Jonah 2:3-7 and 3.54-56 (water over the head, I called, you heard my voice).
- Later texts that may take up Lamentations: Matt 5:39 and 3.30 (the cheek given to the smiter) is to be checked through the Greek; no relation will be recorded from the theme alone.

## 6. Citation formulas ("as it is written", "to fulfil")

No "as it is written" formula occurs in Lamentations. The nearest are 2.17 (בִּצַּע אֶמְרָתוֹ אֲשֶׁר צִוָּה מִימֵי־קֶדֶם: YHWH fulfilled a word he commanded long ago) and 1.10 (אֲשֶׁר צִוִּיתָה: a command YHWH gave). In both, the text says that an earlier word exists without naming where it was written. 2.15 introduces a saying with שֶׁיֹּאמְרוּ ("the city of which they said...").

## 7. Questions and difficulties

- 1.8 לְנִידָה (lemma 5206, from נוד, "an object of head-shaking" or "a wanderer") against 1.17 לְנִדָּה (5079, "impurity"). The two are spelled alike apart from the yod. Which sense does 1.8 carry, given טֻמְאָתָהּ in 1.9?
- 1.14 נִשְׂקַד (hapax) and יִשְׂתָּרְגוּ: the image of the yoke bound by his hand.
- 1.21 הֵבֵאתָ יוֹם־קָרָאתָ וְיִהְיוּ כָמוֹנִי: a perfect followed by a jussive. Is the day past (brought on Zion) or prayed for (to come on the enemies)?
- 2.6 וַיַּחְמֹס כַּגַּן שֻׂכּוֹ: "his booth" (שֹׂךְ, a variant of סֻכָּה), the temple or the festal booth?
- 2.18a צָעַק לִבָּם אֶל־אֲדֹנָי: whose heart? Then חוֹמַת בַּת־צִיּוֹן is addressed as a person.
- 3.1-20: who is הַגֶּבֶר? The text gives no name. The "he" who acts is named only at 3.18.
- 3.21 זֹאת: does it point back or forward? The repetition עַל־כֵּן אוֹחִיל in 3.21 and 3.24 suggests forward, to 3.22-23.
- 3.22 לֹא־תָמְנוּ (qal perfect 1cp of תמם, "we are not consumed") against the parallel לֹא־כָלוּ רַחֲמָיו (3cp, "they have not ceased"). Do the ancient witnesses read differently?
- 3.36 אֲדֹנָי לֹא רָאָה: a statement ("the Lord does not approve") or a question ("does the Lord not see?"). Compare 3.59 רָאִיתָה יְהוָה עַוָּתָתִי.
- 3.55-62: do the perfects (קָרָאתִי, שָׁמָעְתָּ, קָרַבְתָּ, רַבְתָּ, גָּאַלְתָּ, רָאִיתָה) recount a past deliverance, or are they petitions phrased as perfects? 3.56b (אַל־תַּעְלֵם) and 3.59b (שָׁפְטָה) are imperatives.
- 4.3 תַּנִּים / כַּיְעֵנִים (qere): jackals and ostriches.
- 4.7 נְזִירֶיהָ: nazirites (Num 6) or princes (Gen 49:26 נְזִיר אֶחָיו)?
- 4.13 מֵחַטֹּאת נְבִיאֶיהָ: the phrase depends on what precedes (4.11-12). The passage line at 4.12/4.13 may divide the causal phrase from what it explains.
- 4.20 the anointed of YHWH captured: which king, the text does not say.
- 5.7 (the fathers sinned, we bore their iniquities) beside 5.16 (we have sinned).
- 5.22 כִּי אִם: "unless", "but", or "even if"? The book ends on this clause.

## 8. My list of the book's relations to other texts, before the matrix

Strongest by wording (to be confirmed in step 3): Gen 19:24-25 (4.6, named); Deut 23:4 (1.10, a command referred to); Deut 28:48 (1.14); Deut 28:50 (4.16); Deut 28:53-57 (2.20, 4.10); Deut 28:65 (1.3); Deut 32:25 (1.20); Lev 19:32 (5.12); Lev 13:45 (4.15); 2 Kgs 21:13 (2.8); 2 Kgs 25:4-7 (4.19-20, same events); 2 Chr 36:19 (1.10, same events); Ps 143:3 (3.6); Ps 102:13 (5.19); Ps 89:39-52 (2.2-7, 2.17); Ps 77:8 (3.31); Ps 48:3 (2.15); Ps 22:14 (2.16); Ps 28:4 (3.64); Ps 33:9 (3.37); Ps 42:6-7 (3.20-24); Ps 119:57 (3.24); Ps 106:45 (3.32); Job 19:8 (3.7-9); Job 16:12-13 (3.12-13); Job 30:9 (3.14); Job 9:18 (3.15); Job 16:10 and Isa 50:6 (3.30); Isa 47:7 (1.9); Isa 52:11 (4.15); Isa 59:3 (4.14); Isa 30:7 (4.17); Isa 24:17 (3.47); Isa 64:8 (5.22); Isa 49:14 (5.20); Jer 14:17-22 (2.18, 3.48-49, 5.22); Jer 8:11, 8:18-21 (1.22, 2.11, 2.13-14); Jer 6:25 and the other מָגוֹר מִסָּבִיב verses (2.22); Jer 31:18 (5.21); Jer 9:14 (3.15, 3.19); Jer 4:13 (4.19); Jer 25:15-21, 49:12 (4.21); Hab 2:16 (4.21); Ezek 7:26 (2.9); Ezek 7:2-6 and Amos 8:2 (4.18); Ezek 12:13, 17:20 (1.13); Ezek 19:4, 8 (4.20); Ezek 22:28 and 13:6-10 (2.14); Ezek 36:17 (1.17); Ezek 37:11 (3.18, 3.54); Amos 5:18-20 (3.2); Amos 8:10 (5.15); Hos 2:13 (2.6); Jonah 2:3-7 (3.54-56); Mic 7:9 (3.58-59).

Book-internal relations noted: 2.16 = 3.46; 3.36 and 3.58-59 (עות, ריב, ראה); 1.7 and 3.19 (עֳנִי וּמְרוּדִים); 1.1 and 3.28 (יָשַׁב בָּדָד); 2.10 and 3.28 (ישב, דמם); 2.11, 3.48, 4.10 (שֶׁבֶר בַּת־עַמִּי); 3.40 and 5.21 (וְנָשׁוּבָה); 1.3 and 4.22 (גלה); 1.12 and 2.15 (עֹבְרֵי דֶרֶךְ); 1.7, 2.17 and 5.21 (קֶדֶם).

## 9. What the authorship and audience record changed

(Written after reading /mnt/project-files/matrix/books-research/Lam.json; see below.)
Read 2026-12-16, after the notes above were written. The record changed my understanding in these points only:
- It confirms what the reading showed: the Hebrew text names no author and has no heading, and the speakers are a narrator, Zion personified, one man (ch. 3) and a community "we". The attribution to Jeremiah comes from early versions and Jewish tradition (the Greek preface, Baba Bathra 15a) and is not a statement of the text. I therefore keep the speaker of 3.1 as "the man" (הַגֶּבֶר) and do not identify him.
- The setting it gives (after the deportation and the burning of the sanctuary, 2 Kgs 25; Jer 52) agrees with what the text itself states at 1.3, 2.7, 2.9 and 4.20. It changes the reading of the far texts only in this: Kings, Chronicles and Jeremiah 39 and 52 narrate the same events, so relations with them are relations of event, and I record them as such only where the wording also meets.
- It raises two comparisons I had already listed as questions: 3.53-54 with Jer 38:6 (the cistern without water), and 4.17 with Jer 37:7 (Egypt's army). The record uses them in arguments about authorship. I read them only as relations of wording and do not use them to decide the speaker.
- It names 1 Cor 4:13 against 3.45 as a possible later echo. I will check it through the Greek of Swete in step 3.
- It reports Zech 7:3-5 (mourning in the fifth month during the exile) as possible evidence of the setting in which such laments were used. The text of Lamentations does not say this, so I record it only as a witness to the first audience's setting, not as a statement of the book's purpose.

## 10. Closing record (2026-12-16)

Quote check of these notes. Every quotation in the records marked with «» was checked with the quote check of p2.py (entries, units, review, outbound notes, rejected; none failed). The Hebrew in these reading notes, written before the matrix was opened, was checked against the verses cited. Four citations are given in a dictionary or summary form, not in the exact wording of the text, and are corrected here; the notes above are left as written:
- Ps 35 and Lamentations: the Psalm reads «שְׂמֵחֵי רָעָתִי» (Ps 35.26), not שְׂמֵחִים רָעָתִי; "חָרַק שֵׁן" is the dictionary form of Ps 35.16 חָרֹק עָלַי שִׁנֵּימוֹ and Lam 2.16 וַיַּחַרְקוּ־שֵׁן.
- 5.7 and Lev 26.39-40: "עֲוֺנוֹת אֲבֹתֵינוּ" joins two words of Lam 5.7 (אֲבֹתֵינוּ ... עֲוֺנֹתֵיהֶם); Lev 26.39 reads בַּעֲוֺנֹת אֲבֹתָם.
- 4.16 and 5.12: "לֹא נָשָׂאוּ פְּנֵי" summarises Lam 4.16 פְּנֵי כֹהֲנִים לֹא נָשָׂאוּ.
Two passage ids in review.jsonl point to the wrong passage of the far book and are corrected in the entries: the Ezekiel relation of Lam.4.1a is to Ezek.7.19a (not Ezek.7.14a), and the Psalm relation of Lam.5.1a is to Ps.79.1b (Ps 79.4; not Ps.79.1a).

Sources. No edition or outside source was consulted beyond those named in the brief; sources.jsonl is therefore empty. The working set on Bible Gateway and the Leon Levy Dead Sea Scrolls Digital Library were refused by the network (HTTP 403 from the proxy). Every reading that would have needed them is recorded as openly unresolved in the entry concerned.

Prayer at the close of the book (2026-12-16): I prayed to the Father in the name of Jesus, giving thanks for His word and for the work on Lamentations, asking forgiveness for any error in it, that nothing I have recorded add to or alter His word, and that the work be corrected wherever it is wrong; I ended with thanksgiving.
