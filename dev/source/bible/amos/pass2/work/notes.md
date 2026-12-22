# Amos: Pass 2 reading notes

Prayer at the start of the book (2026-12-16): I prayed, in the name of Jesus and with thanksgiving, that God's name be hallowed in this work; that He give wisdom asked in faith; that the reading of Amos be guided by the Holy Spirit and done correctly, with reverence for His word; and that I neither walk into error nor introduce any error or alteration into His word.

Text read: the frozen copy /mnt/project-files/matrix/pass2/prep/editions/Amos.tsv (Westminster Leningrad Codex 4.20 via OSHB), read whole, 1.1 to 9.15, before opening the matrix or the authorship record. Quotations below are written ⟦Book c.v|words⟧ and every one was run through `p2.py quote`.

## 1. Divisions of the book, as the text marks them

The text marks its own units by recurring formulas, and the passage boundaries below follow them:

- Superscription 1.1 ⟦Amos 1.1|דִּבְרֵי עָמוֹס⟧, followed by a motto 1.2 ⟦Amos 1.2|יְהוָה מִצִיּוֹן יִשְׁאָג⟧ (introduced by ⟦Amos 1.2|וַיֹּאמַר⟧, the only narrative "and he said" before ch. 7), set off by a petuchah.
- A series of eight oracles against peoples, 1.3 to 2.16, each opening with the same formula ⟦Amos 1.3|כֹּה אָמַר יְהוָה עַל־שְׁלֹשָׁה פִּשְׁעֵי⟧ ... ⟦Amos 1.3|וְעַל־אַרְבָּעָה לֹא אֲשִׁיבֶנּוּ⟧, then a charge introduced by עַל + infinitive, then the punishment ⟦Amos 1.4|וְשִׁלַּחְתִּי אֵשׁ⟧ ... ⟦Amos 1.4|וְאָכְלָה אַרְמְנוֹת⟧ (1.14 varies it: ⟦Amos 1.14|וְהִצַּתִּי אֵשׁ⟧). Damascus 1.3-5; Gaza 1.6-8; Tyre 1.9-10; Edom 1.11-12; Ammon 1.13-15; Moab 2.1-3; Judah 2.4-5; Israel 2.6-16. Five end with ⟦Amos 1.5|אָמַר יְהוָה⟧ (or ⟦Amos 1.8|אָמַר אֲדֹנָי יְהוִה⟧); Tyre, Edom and Judah have no closing formula and only two verses. Israel's oracle is much longer and breaks the pattern: no fire-and-palaces sentence; instead a history of God's acts (2.9-11, ⟦Amos 2.9|וְאָנֹכִי הִשְׁמַדְתִּי⟧, ⟦Amos 2.10|וְאָנֹכִי הֶעֱלֵיתִי⟧) and a punishment of no escape (2.13-16, ⟦Amos 2.13|הִנֵּה אָנֹכִי מֵעִיק⟧), ending ⟦Amos 2.16|בַּיּוֹם־הַהוּא נְאֻם־יְהוָה⟧.
- Within Israel's oracle I read three passages: 2.6-8 the charge (selling the righteous, trampling the poor, father and son to the girl, pledged garments and fined wine at altars); 2.9-12 what God did (destroyed the Amorite, brought up from Egypt, raised prophets and Nazirites) and what Israel did with it (⟦Amos 2.12|וַתַּשְׁקוּ אֶת־הַנְּזִרִים יָיִן⟧); 2.13-16 the punishment. Each makes its own point; the whole is one section.
- Three addresses opening ⟦Amos 3.1|שִׁמְעוּ אֶת־הַדָּבָר הַזֶּה⟧ (3.1), ⟦Amos 4.1|שִׁמְעוּ הַדָּבָר הַזֶּה⟧ (4.1), ⟦Amos 5.1|שִׁמְעוּ אֶת־הַדָּבָר הַזֶּה⟧ (5.1). Compare also ⟦Amos 3.13|שִׁמְעוּ וְהָעִידוּ⟧ and ⟦Amos 8.4|שִׁמְעוּ־זֹאת⟧.
  - 3.1-2: the summons and thesis, ⟦Amos 3.2|רַק אֶתְכֶם יָדַעְתִּי מִכֹּל מִשְׁפְּחוֹת הָאֲדָמָה עַל־כֵּן אֶפְקֹד עֲלֵיכֶם⟧.
  - 3.3-8: seven questions of cause and effect ending in ⟦Amos 3.8|אֲדֹנָי יְהוִה דִּבֶּר מִי לֹא יִנָּבֵא⟧; 3.7 states the principle ⟦Amos 3.7|כִּי אִם־גָּלָה סוֹדוֹ אֶל־עֲבָדָיו הַנְּבִיאִים⟧. One point: the prophet speaks because the Lord has spoken.
  - 3.9-11: heralds to Ashdod and Egypt to witness Samaria's oppression; ⟦Amos 3.11|לָכֵן כֹּה אָמַר אֲדֹנָי יְהוִה⟧ an adversary will surround the land.
  - 3.12: a separate saying with its own ⟦Amos 3.12|כֹּה אָמַר יְהוָה⟧: what is "rescued" will be like two legs or a piece of ear from the lion's mouth.
  - 3.13-15: ⟦Amos 3.13|שִׁמְעוּ וְהָעִידוּ⟧, the altars of Bethel and the houses of winter, summer and ivory. Ends with setumah.
  - 4.1-3: cows of Bashan, sworn oath of deportation.
  - 4.4-5: ironical summons ⟦Amos 4.4|בֹּאוּ בֵית־אֵל וּפִשְׁעוּ⟧.
  - 4.6-11: five strokes, each closed by the refrain ⟦Amos 4.6|וְלֹא־שַׁבְתֶּם עָדַי נְאֻם־יְהוָה⟧ (4.6, 4.8, 4.9, 4.10, 4.11).
  - 4.12-13: ⟦Amos 4.12|לָכֵן כֹּה אֶעֱשֶׂה־לְּךָ⟧ ... ⟦Amos 4.12|הִכּוֹן לִקְרַאת־אֱלֹהֶיךָ יִשְׂרָאֵל⟧, grounded (כִּי) in the hymnic description of 4.13 ending ⟦Amos 4.13|יְהוָה אֱלֹהֵי־צְבָאוֹת שְׁמוֹ⟧.
  - 5.1-3: a lament (⟦Amos 5.1|קִינָה⟧) over fallen virgin Israel; the city decimated.
  - 5.4-6: ⟦Amos 5.4|דִּרְשׁוּנִי וִחְיוּ⟧, not Bethel, Gilgal, Beersheba.
  - 5.7-9: those who ⟦Amos 5.7|הַהֹפְכִים לְלַעֲנָה מִשְׁפָּט⟧ set against the One who ⟦Amos 5.8|וְהֹפֵךְ לַבֹּקֶר צַלְמָוֶת⟧; the same verb הפך joins 5.7 to the hymn of 5.8-9 (⟦Amos 5.8|יְהוָה שְׁמוֹ⟧). I treat 5.7-9 as one passage because the hymn answers the participle of 5.7; doubt recorded.
  - 5.10-13: hatred of the reprover in the gate, trampling the poor; ⟦Amos 5.11|לָכֵן⟧ houses of hewn stone not inhabited; ⟦Amos 5.13|לָכֵן הַמַּשְׂכִּיל בָּעֵת הַהִיא יִדֹּם⟧.
  - 5.14-15: ⟦Amos 5.14|דִּרְשׁוּ־טוֹב וְאַל־רָע לְמַעַן תִּחְיוּ⟧ ... ⟦Amos 5.15|אוּלַי יֶחֱנַן יְהוָה⟧.
  - 5.16-17: ⟦Amos 5.16|לָכֵן⟧ wailing in every square, ⟦Amos 5.17|כִּי־אֶעֱבֹר בְּקִרְבְּךָ⟧.
- Two woe-oracles: ⟦Amos 5.18|הוֹי הַמִּתְאַוִּים אֶת־יוֹם יְהוָה⟧ and ⟦Amos 6.1|הוֹי הַשַּׁאֲנַנִּים בְּצִיּוֹן⟧.
  - 5.18-20: the day of YHWH is darkness, not light.
  - 5.21-24: rejection of feasts and offerings; ⟦Amos 5.24|וְיִגַּל כַּמַּיִם מִשְׁפָּט⟧.
  - 5.25-27: question on sacrifices in the wilderness forty years; carrying of Sikkuth and Kiyyun; exile beyond Damascus, ending ⟦Amos 5.27|יְהוָה אֱלֹהֵי־צְבָאוֹת שְׁמוֹ⟧ with petuchah.
  - 6.1-7: the complacent in Zion and Samaria; ⟦Amos 6.7|לָכֵן עַתָּה יִגְלוּ בְּרֹאשׁ גֹּלִים⟧.
  - 6.8-11: oath ⟦Amos 6.8|נִשְׁבַּע אֲדֹנָי יְהוִה בְּנַפְשׁוֹ⟧; ten men in one house; ⟦Amos 6.10|הָס כִּי לֹא לְהַזְכִּיר בְּשֵׁם יְהוָה⟧.
  - 6.12-14: horses on rock; justice turned to poison; ⟦Amos 6.14|הִנְנִי מֵקִים עֲלֵיכֶם בֵּית יִשְׂרָאֵל⟧ a nation, ⟦Amos 6.14|מִלְּבוֹא חֲמָת עַד־נַחַל הָעֲרָבָה⟧.
- Five visions, introduced ⟦Amos 7.1|כֹּה הִרְאַנִי אֲדֹנָי יְהוִה⟧ (7.1, 7.4, 7.7, 8.1) and ⟦Amos 9.1|רָאִיתִי אֶת־אֲדֹנָי⟧ (9.1).
  - 7.1-3 locusts; 7.4-6 fire: Amos intercedes (⟦Amos 7.2|סְלַח־נָא⟧, ⟦Amos 7.5|חֲדַל־נָא⟧) and ⟦Amos 7.3|נִחַם יְהוָה עַל־זֹאת⟧.
  - 7.7-9 the אֲנָךְ (plumb line or tin; uncertain) and 8.1-3 the basket of summer fruit: the dialogue ⟦Amos 7.8|מָה־אַתָּה רֹאֶה עָמוֹס⟧ and the verdict ⟦Amos 7.8|לֹא־אוֹסִיף עוֹד עֲבוֹר לוֹ⟧ (repeated at 8.2).
  - 7.10-17: a narrative set between visions three and four: Amaziah's report to Jeroboam, his order to Amos, Amos's answer and oracle against Amaziah. One passage: the attempt to silence the prophet and the word that answers it.
  - 8.4-8: ⟦Amos 8.4|שִׁמְעוּ־זֹאת הַשֹּׁאֲפִים אֶבְיוֹן⟧, the traders' words, the oath ⟦Amos 8.7|נִשְׁבַּע יְהוָה בִּגְאוֹן יַעֲקֹב⟧, the land trembling.
  - 8.9-10: ⟦Amos 8.9|וְהָיָה בַּיּוֹם הַהוּא⟧ sun down at noon, feasts turned to mourning.
  - 8.11-14: ⟦Amos 8.11|הִנֵּה יָמִים בָּאִים⟧ famine of hearing the words of YHWH; in that day virgins and young men faint of thirst, those who swear by ⟦Amos 8.14|בְּאַשְׁמַת שֹׁמְרוֹן⟧ fall. Joined by צָמָא in 8.11 and 8.13; doubt recorded whether 8.13-14 is a separate saying.
  - 9.1-4: the Lord at the altar; no fugitive escapes, ⟦Amos 9.4|לְרָעָה וְלֹא לְטוֹבָה⟧.
  - 9.5-6: hymn, ⟦Amos 9.6|יְהוָה שְׁמוֹ⟧.
  - 9.7-10: Israel like the Cushites; the sinful kingdom destroyed ⟦Amos 9.8|אֶפֶס כִּי לֹא הַשְׁמֵיד אַשְׁמִיד אֶת־בֵּית יַעֲקֹב⟧; the sieve; the sinners who say ⟦Amos 9.10|לֹא־תַגִּישׁ וְתַקְדִּים בַּעֲדֵינוּ הָרָעָה⟧ die.
  - 9.11-12: ⟦Amos 9.11|בַּיּוֹם הַהוּא אָקִים אֶת־סֻכַּת דָּוִיד הַנֹּפֶלֶת⟧, with purpose ⟦Amos 9.12|לְמַעַן יִירְשׁוּ אֶת־שְׁאֵרִית אֱדוֹם⟧.
  - 9.13-15: ⟦Amos 9.13|הִנֵּה יָמִים בָּאִים⟧ plenty, return of captivity, planting never uprooted.

Larger sections: (A) 1.1-2 heading; (B) 1.3-2.16 oracles against the nations, climaxing in Israel; (C) 3.1-6.14 words and woes addressed to Israel (sub-sections 3.1-15, 4.1-13, 5.1-17, 5.18-27, 6.1-14); (D) 7.1-9.15 visions with the narrative and further oracles (sub-sections 7.1-8.3 [four visions with narrative], 8.4-14, 9.1-10, 9.11-15).

## 2. Who speaks, to whom

- 1.1 the narrator (editorial voice) about Amos. 1.2 Amos (⟦Amos 1.2|וַיֹּאמַר⟧, subject Amos from 1.1) speaking of YHWH in the third person.
- 1.3-2.16: YHWH in the first person, through the messenger formula; addressed nominally about the nations; from 2.10 Israel is addressed in the second person (⟦Amos 2.10|הֶעֱלֵיתִי אֶתְכֶם⟧).
- 3.1 the prophet speaks of "the word YHWH spoke" and passes into YHWH's first person (⟦Amos 3.1|אֲשֶׁר הֶעֱלֵיתִי⟧). 3.3-8 the prophet's own argument (YHWH in third person). 3.9-15 YHWH; heralds addressed in plural imperatives (⟦Amos 3.9|הַשְׁמִיעוּ⟧, ⟦Amos 3.13|שִׁמְעוּ וְהָעִידוּ⟧). Unidentified addressees of these imperatives: an uncertainty.
- 4.1-3 to the "cows of Bashan" (feminine plural verbs and suffixes, with masculine ⟦Amos 4.2|עֲלֵיכֶם⟧ mixed in); they quote their own words ⟦Amos 4.1|הָבִיאָה וְנִשְׁתֶּה⟧ to ⟦Amos 4.1|לַאֲדֹנֵיהֶם⟧. 4.4-13 YHWH to ⟦Amos 4.5|בְּנֵי יִשְׂרָאֵל⟧; 4.13 hymnic third person.
- 5.1 the prophet (⟦Amos 5.1|אֲשֶׁר אָנֹכִי נֹשֵׂא עֲלֵיכֶם קִינָה⟧). 5.4-6 YHWH then the prophet (5.6 speaks of YHWH in the third person). 5.7-13 alternates; 5.12 YHWH (⟦Amos 5.12|כִּי יָדַעְתִּי⟧). 5.14-15 the prophet. 5.16-17 YHWH.
- 5.18-20 the prophet; 5.21-27 YHWH in the first person.
- 6.1-7 the prophet (Woe), 6.8 YHWH's oath reported; 6.10 a small dialogue between a kinsman and a survivor; 6.13 the boasters quoted ⟦Amos 6.13|הֲלוֹא בְחָזְקֵנוּ לָקַחְנוּ לָנוּ קַרְנָיִם⟧.
- 7.1-9 and 8.1-3: Amos narrates in first person (⟦Amos 7.2|וָאֹמַר⟧); dialogue between Amos and the Lord. 7.10-17: third-person narrative; Amaziah speaks to Jeroboam (by message) and to Amos; Amos answers. Amaziah quotes Amos: ⟦Amos 7.11|כִּי־כֹה אָמַר עָמוֹס בַּחֶרֶב יָמוּת יָרָבְעָם⟧, which differs from what Amos reports YHWH saying in 7.9, ⟦Amos 7.9|וְקַמְתִּי עַל־בֵּית יָרָבְעָם בֶּחָרֶב⟧ (the house of Jeroboam, not Jeroboam himself). This is a difference the text lets stand.
- 8.4-14 YHWH and the prophet; traders quoted (8.5-6); swearers quoted (8.14).
- 9.1 Amos reports the Lord's command (⟦Amos 9.1|וַיֹּאמֶר הַךְ הַכַּפְתּוֹר⟧; the addressee of הַךְ is unnamed: uncertainty). 9.1-4 YHWH first person; 9.5-6 hymnic third person; 9.7-15 YHWH; the last words ⟦Amos 9.15|אָמַר יְהוָה אֱלֹהֶיךָ⟧ address Israel in the singular.

## 3. Words and phrases the book repeats

- פֶּשַׁע / פשׁע: ⟦Amos 1.3|פִּשְׁעֵי⟧ in all eight oracles; ⟦Amos 3.14|פִשְׁעֵי־יִשְׂרָאֵל⟧; ⟦Amos 4.4|וּפִשְׁעוּ⟧; ⟦Amos 5.12|רַבִּים פִּשְׁעֵיכֶם⟧.
- Fire and palaces: ⟦Amos 1.4|וְאָכְלָה אַרְמְנוֹת⟧ (seven times in 1.4-2.5); אַרְמוֹן again 3.9-11, 6.8 (⟦Amos 6.8|וְאַרְמְנֹתָיו שָׂנֵאתִי⟧).
- The poor: ⟦Amos 2.6|צַדִּיק וְאֶבְיוֹן⟧; ⟦Amos 2.7|בְּרֹאשׁ דַּלִּים⟧; ⟦Amos 4.1|הָעֹשְׁקוֹת דַּלִּים⟧; ⟦Amos 5.11|עַל־דָּל⟧; ⟦Amos 5.12|צֹרְרֵי צַדִּיק⟧; ⟦Amos 8.4|הַשֹּׁאֲפִים אֶבְיוֹן⟧; ⟦Amos 8.6|לִקְנוֹת בַּכֶּסֶף דַּלִּים וְאֶבְיוֹן בַּעֲבוּר נַעֲלָיִם⟧ repeats 2.6 nearly word for word (⟦Amos 2.6|בַּכֶּסֶף צַדִּיק וְאֶבְיוֹן בַּעֲבוּר נַעֲלָיִם⟧) and 8.4 ⟦Amos 8.4|הַשֹּׁאֲפִים⟧ repeats 2.7 ⟦Amos 2.7|הַשֹּׁאֲפִים⟧.
- מִשְׁפָּט וּצְדָקָה: ⟦Amos 5.7|מִשְׁפָּט וּצְדָקָה⟧, ⟦Amos 5.24|מִשְׁפָּט וּצְדָקָה⟧, ⟦Amos 6.12|לְרֹאשׁ מִשְׁפָּט וּפְרִי צְדָקָה לְלַעֲנָה⟧; also ⟦Amos 5.15|וְהַצִּיגוּ בַשַּׁעַר מִשְׁפָּט⟧. לַעֲנָה at 5.7 and 6.12. הפך: 4.11, 5.7, 5.8, 6.12, 8.10.
- דרשׁ ... וִחְיוּ: 5.4, 5.6, 5.14.
- The hymnic refrain ⟦Amos 4.13|יְהוָה אֱלֹהֵי־צְבָאוֹת שְׁמוֹ⟧, ⟦Amos 5.8|יְהוָה שְׁמוֹ⟧, ⟦Amos 9.6|יְהוָה שְׁמוֹ⟧, and ⟦Amos 5.27|יְהוָה אֱלֹהֵי־צְבָאוֹת שְׁמוֹ⟧. 5.8 and 9.6 share a whole line: ⟦Amos 5.8|הַקּוֹרֵא לְמֵי־הַיָּם וַיִּשְׁפְּכֵם עַל־פְּנֵי הָאָרֶץ⟧ = ⟦Amos 9.6|הַקֹּרֵא לְמֵי־הַיָּם וַיִּשְׁפְּכֵם עַל־פְּנֵי הָאָרֶץ⟧. 8.8 and 9.5 share ⟦Amos 8.8|וְאָבַל כָּל־יוֹשֵׁב בָּהּ⟧ / ⟦Amos 9.5|וְאָבְלוּ כָּל־יוֹשְׁבֵי בָהּ⟧ and the Nile rising and sinking.
- Oaths of the Lord: ⟦Amos 4.2|נִשְׁבַּע אֲדֹנָי יְהוִה בְּקָדְשׁוֹ⟧, ⟦Amos 6.8|נִשְׁבַּע אֲדֹנָי יְהוִה בְּנַפְשׁוֹ⟧, ⟦Amos 8.7|נִשְׁבַּע יְהוָה בִּגְאוֹן יַעֲקֹב⟧; and גְּאוֹן יַעֲקֹב is also what he abhors at 6.8.
- The lion: ⟦Amos 1.2|יִשְׁאָג⟧, ⟦Amos 3.4|הֲיִשְׁאַג אַרְיֵה⟧, ⟦Amos 3.8|אַרְיֵה שָׁאָג⟧, ⟦Amos 3.12|מִפִּי הָאֲרִי⟧, ⟦Amos 5.19|מִפְּנֵי הָאֲרִי⟧. Carmel 1.2 and 9.3. The serpent 5.19 and 9.3 (⟦Amos 9.3|אֲצַוֶּה אֶת־הַנָּחָשׁ וּנְשָׁכָם⟧ / ⟦Amos 5.19|וּנְשָׁכוֹ הַנָּחָשׁ⟧).
- Exile (גלה): 1.5, 1.6, 1.15, 5.5, 5.27, 6.7, 7.11, 7.17 (⟦Amos 7.17|וְיִשְׂרָאֵל גָּלֹה יִגְלֶה מֵעַל אַדְמָתוֹ⟧ = 7.11), 9.4 (שְׁבִי).
- "Bring up from the land of Egypt": ⟦Amos 2.10|הֶעֱלֵיתִי אֶתְכֶם מֵאֶרֶץ מִצְרָיִם⟧, ⟦Amos 3.1|הֶעֱלֵיתִי מֵאֶרֶץ מִצְרַיִם⟧, ⟦Amos 9.7|הֶעֱלֵיתִי מֵאֶרֶץ מִצְרַיִם⟧. "Forty years in the wilderness": 2.10 and 5.25.
- Bethel: 3.14, 4.4, 5.5, 5.6, 7.10, 7.13; Gilgal 4.4, 5.5; Beersheba 5.5, 8.14.
- "Day": בַּיּוֹם הַהוּא 2.16, 8.3, 8.9, 8.13, 9.11; יוֹם יְהוָה 5.18-20; יָמִים בָּאִים 4.2, 8.11, 9.13.
- Building/planting/drinking reversed: ⟦Amos 5.11|כַּרְמֵי־חֶמֶד נְטַעְתֶּם וְלֹא תִשְׁתּוּ אֶת־יֵינָם⟧ against ⟦Amos 9.14|וְנָטְעוּ כְרָמִים וְשָׁתוּ אֶת־יֵינָם⟧.
- קום / נפל: ⟦Amos 5.2|נָפְלָה לֹא־תוֹסִיף קוּם⟧; ⟦Amos 7.2|מִי יָקוּם יַעֲקֹב⟧; ⟦Amos 8.14|וְנָפְלוּ וְלֹא־יָקוּמוּ עוֹד⟧; reversed ⟦Amos 9.11|אָקִים אֶת־סֻכַּת דָּוִיד הַנֹּפֶלֶת⟧. Also ⟦Amos 2.11|וָאָקִים מִבְּנֵיכֶם לִנְבִיאִים⟧ and ⟦Amos 6.14|הִנְנִי מֵקִים עֲלֵיכֶם⟧.
- שׁוב: the oracle formula ⟦Amos 1.3|לֹא אֲשִׁיבֶנּוּ⟧; ⟦Amos 4.6|וְלֹא־שַׁבְתֶּם עָדַי⟧ x5; ⟦Amos 9.14|וְשַׁבְתִּי אֶת־שְׁבוּת⟧.
- Remnant: ⟦Amos 1.8|שְׁאֵרִית פְּלִשְׁתִּים⟧, ⟦Amos 5.15|שְׁאֵרִית יוֹסֵף⟧, ⟦Amos 9.12|שְׁאֵרִית אֱדוֹם⟧.

## 4. Statements of purpose, motive or reason, and rankings

Purpose or reason, as the text states it:
- ⟦Amos 1.13|לְמַעַן הַרְחִיב אֶת־גְּבוּלָם⟧: Ammon's motive. ⟦Amos 1.6|לְהַסְגִּיר לֶאֱדוֹם⟧: Gaza's purpose.
- ⟦Amos 2.7|לְמַעַן חַלֵּל אֶת־שֵׁם קָדְשִׁי⟧: stated as purpose/result of father and son going to the girl (לְמַעַן here may mark result rather than intention; uncertainty).
- ⟦Amos 2.10|לָרֶשֶׁת אֶת־אֶרֶץ הָאֱמֹרִי⟧: purpose of the wilderness leading.
- ⟦Amos 3.2|עַל־כֵּן אֶפְקֹד⟧: the reason for punishment is the knowing.
- ⟦Amos 3.7|כִּי לֹא יַעֲשֶׂה אֲדֹנָי יְהוִה דָּבָר כִּי אִם־גָּלָה סוֹדוֹ⟧: reason for the prophet's speaking.
- ⟦Amos 4.5|כִּי כֵן אֲהַבְתֶּם⟧: motive of their worship is their own liking.
- ⟦Amos 4.12|עֵקֶב כִּי־זֹאת אֶעֱשֶׂה־לָּךְ⟧ and the ground (4.13 כִּי).
- ⟦Amos 5.5|כִּי הַגִּלְגָּל גָּלֹה יִגְלֶה⟧: reason not to seek Gilgal. ⟦Amos 5.6|פֶּן־יִצְלַח כָּאֵשׁ⟧.
- ⟦Amos 5.11|לָכֵן יַעַן בּוֹשַׁסְכֶם⟧; ⟦Amos 5.12|כִּי יָדַעְתִּי⟧; ⟦Amos 5.13|כִּי עֵת רָעָה הִיא⟧.
- ⟦Amos 5.14|לְמַעַן תִּחְיוּ⟧: purpose of seeking good.
- ⟦Amos 5.17|כִּי־אֶעֱבֹר בְּקִרְבְּךָ⟧.
- ⟦Amos 6.10|כִּי לֹא לְהַזְכִּיר בְּשֵׁם יְהוָה⟧.
- ⟦Amos 7.2|כִּי קָטֹן הוּא⟧ (7.5): the ground of the plea.
- ⟦Amos 7.13|כִּי מִקְדַּשׁ־מֶלֶךְ הוּא⟧: Amaziah's reason. ⟦Amos 7.14|כִּי־בוֹקֵר אָנֹכִי⟧ and 7.15: Amos's reason for prophesying is YHWH's taking and command.
- ⟦Amos 8.5|לְהַקְטִין אֵיפָה וּלְהַגְדִּיל שֶׁקֶל⟧ and ⟦Amos 8.6|לִקְנוֹת בַּכֶּסֶף דַּלִּים⟧: the traders' purpose.
- ⟦Amos 9.12|לְמַעַן יִירְשׁוּ אֶת־שְׁאֵרִית אֱדוֹם⟧: purpose of raising the booth.

Rankings or comparisons the text makes:
- ⟦Amos 3.2|רַק אֶתְכֶם יָדַעְתִּי מִכֹּל מִשְׁפְּחוֹת הָאֲדָמָה⟧: Israel singled out from all families; the consequence is greater accountability, not privilege.
- ⟦Amos 6.2|הֲטוֹבִים מִן־הַמַּמְלָכוֹת הָאֵלֶּה אִם־רַב גְּבוּלָם מִגְּבֻלְכֶם⟧: a comparison by question.
- ⟦Amos 6.1|רֵאשִׁית הַגּוֹיִם⟧ and ⟦Amos 6.7|בְּרֹאשׁ גֹּלִים⟧: first of the nations, first of the exiles (wordplay, not a ranking of value).
- ⟦Amos 9.7|הֲלוֹא כִבְנֵי כֻשִׁיִּים אַתֶּם לִי⟧: a likening, not a ranking.
- 5.21-24: YHWH rejects feasts and offerings and asks for justice to roll. The text sets the two against one another (rejection beside demand); it does not state in a comparative form that one is greater. I record contrast, not a ranking.
- ⟦Amos 5.14|דִּרְשׁוּ־טוֹב וְאַל־רָע⟧ and ⟦Amos 5.15|שִׂנְאוּ־רָע וְאֶהֱבוּ טוֹב⟧: contrast.

## 5. Places where the book quotes, retells, names or seems to echo another text

Named persons and events: Uzziah, Jeroboam son of Joash, "the earthquake" (1.1); Hazael and Ben-hadad (1.4); Amorite conquest, exodus, forty years (2.9-10; 5.25); Nazirites (2.11-12); Sodom and Gomorrah overthrown (4.11); David (6.5; 9.11); Isaac (7.9, 7.16); Joseph (5.6, 5.15, 6.6); Jacob (3.13, 6.8, 7.2, 8.7, 9.8); Caphtor and Kir (9.7).

Echoes and shared wording (to be tested in step 3):
- 1.2 ⟦Amos 1.2|יְהוָה מִצִיּוֹן יִשְׁאָג וּמִירוּשָׁלִַם יִתֵּן קוֹלוֹ⟧ = ⟦Joel 4.16|וַיהוָה מִצִּיּוֹן יִשְׁאָג וּמִירוּשָׁלִַם יִתֵּן קוֹלוֹ⟧.
- 9.13 ⟦Amos 9.13|וְהִטִּיפוּ הֶהָרִים עָסִיס⟧ and ⟦Joel 4.18|יִטְּפוּ הֶהָרִים עָסִיס⟧.
- The fire formula ⟦Amos 2.5|וְשִׁלַּחְתִּי אֵשׁ בִּיהוּדָה וְאָכְלָה אַרְמְנוֹת⟧ and ⟦Hos 8.14|וְשִׁלַּחְתִּי־אֵשׁ בְּעָרָיו וְאָכְלָה אַרְמְנֹתֶיהָ⟧, also concerning Judah.
- 1.3 Gilead threshed, and ⟦2Kgs 13.7|וַיְשִׂמֵם כֶּעָפָר לָדֻשׁ⟧ (Aram under Hazael); 2 Kgs 10:32-33 Hazael smiting Gilead. 1.13 ⟦Amos 1.13|בִּקְעָם הָרוֹת הַגִּלְעָד⟧ and ⟦2Kgs 8.12|וְהָרֹתֵיהֶם תְּבַקֵּעַ⟧ (Hazael).
- 1.5 ⟦Amos 1.5|וְגָלוּ עַם־אֲרָם קִירָה⟧ and ⟦2Kgs 16.9|וַיַּגְלֶהָ קִירָה⟧; with ⟦Amos 9.7|וַאֲרָם מִקִּיר⟧.
- 1.11 Edom pursuing ⟦Amos 1.11|אָחִיו⟧; Num 20:14 ⟦Num 20.14|אָחִיךָ יִשְׂרָאֵל⟧.
- 2.7 ⟦Amos 2.7|לְמַעַן חַלֵּל אֶת־שֵׁם קָדְשִׁי⟧ and ⟦Lev 20.3|לְמַעַן טַמֵּא אֶת־מִקְדָּשִׁי וּלְחַלֵּל אֶת־שֵׁם קָדְשִׁי⟧.
- 2.8 ⟦Amos 2.8|בְּגָדִים חֲבֻלִים⟧ and the law of the pledged garment ⟦Exod 22.25|אִם־חָבֹל תַּחְבֹּל שַׂלְמַת רֵעֶךָ⟧.
- 2.10 ⟦Amos 2.10|וָאוֹלֵךְ אֶתְכֶם בַּמִּדְבָּר אַרְבָּעִים שָׁנָה⟧ and ⟦Deut 29.4|וָאוֹלֵךְ אֶתְכֶם אַרְבָּעִים שָׁנָה בַּמִּדְבָּר⟧.
- 2.11-12 Nazirites and wine (Num 6).
- 3.2 ⟦Amos 3.2|מִכֹּל מִשְׁפְּחוֹת הָאֲדָמָה⟧ and ⟦Gen 12.3|כֹּל מִשְׁפְּחֹת הָאֲדָמָה⟧, ⟦Gen 28.14|כָּל־מִשְׁפְּחֹת הָאֲדָמָה⟧.
- 3.15 ⟦Amos 3.15|בָּתֵּי הַשֵּׁן⟧ and ⟦1Kgs 22.39|וּבֵית הַשֵּׁן אֲשֶׁר בָּנָה⟧ (Ahab).
- 4.4 and 5.5 with Hosea: ⟦Hos 4.15|וְאַל־תָּבֹאוּ הַגִּלְגָּל וְאַל־תַּעֲלוּ בֵּית אָוֶן⟧ against ⟦Amos 5.5|וְהַגִּלְגָּל לֹא תָבֹאוּ⟧ and ⟦Amos 5.5|וּבֵית־אֵל יִהְיֶה לְאָוֶן⟧.
- 4.9 ⟦Amos 4.9|הִכֵּיתִי אֶתְכֶם בַּשִּׁדָּפוֹן וּבַיֵּרָקוֹן⟧ = ⟦Hag 2.17|הִכֵּיתִי אֶתְכֶם בַּשִּׁדָּפוֹן וּבַיֵּרָקוֹן⟧, with Haggai's ⟦Hag 2.17|וְאֵין־אֶתְכֶם אֵלַי⟧ answering Amos's ⟦Amos 4.9|וְלֹא־שַׁבְתֶּם עָדַי⟧. Also ⟦Deut 28.22|וּבַשִּׁדָּפוֹן וּבַיֵּרָקוֹן⟧ and ⟦1Kgs 8.37|שִׁדָּפוֹן יֵרָקוֹן⟧.
- 4.11 ⟦Amos 4.11|כְּמַהְפֵּכַת אֱלֹהִים אֶת־סְדֹם וְאֶת־עֲמֹרָה⟧ = ⟦Isa 13.19|כְּמַהְפֵּכַת אֱלֹהִים אֶת־סְדֹם וְאֶת־עֲמֹרָה⟧; ⟦Deut 29.22|כְּמַהְפֵּכַת סְדֹם וַעֲמֹרָה⟧. And ⟦Amos 4.11|כְּאוּד מֻצָּל מִשְׂרֵפָה⟧ against ⟦Zech 3.2|אוּד מֻצָּל מֵאֵשׁ⟧.
- 4.13 ⟦Amos 4.13|וְדֹרֵךְ עַל־בָּמֳתֵי אָרֶץ⟧ and ⟦Mic 1.3|וְדָרַךְ עַל⟧ with qere בָּמֳתֵי אָרֶץ.
- 5.8 ⟦Amos 5.8|עֹשֵׂה כִימָה וּכְסִיל⟧ and ⟦Job 9.9|עֹשֶׂה־עָשׁ כְּסִיל וְכִימָה⟧.
- 5.11 ⟦Amos 5.11|בָּתֵּי גָזִית בְּנִיתֶם וְלֹא־תֵשְׁבוּ בָם⟧ against ⟦Deut 28.30|בַּיִת תִּבְנֶה וְלֹא־תֵשֵׁב בּוֹ⟧ and ⟦Zeph 1.13|וּבָנוּ בָתִּים וְלֹא יֵשֵׁבוּ וְנָטְעוּ כְרָמִים וְלֹא יִשְׁתּוּ אֶת־יֵינָם⟧.
- 5.21 ⟦Amos 5.21|וְלֹא אָרִיחַ⟧ and ⟦Lev 26.31|וְלֹא אָרִיחַ בְּרֵיחַ נִיחֹחֲכֶם⟧.
- 5.25-27: quoted in the New Testament by Stephen (Acts 7:42-43), from a Greek form. To be read.
- 6.1 ⟦Amos 6.1|רֵאשִׁית הַגּוֹיִם⟧ and ⟦Num 24.20|רֵאשִׁית גּוֹיִם עֲמָלֵק⟧ (phrase shared; whether drawn upon is doubtful).
- 6.14 ⟦Amos 6.14|מִלְּבוֹא חֲמָת עַד־נַחַל הָעֲרָבָה⟧ and ⟦2Kgs 14.25|מִלְּבוֹא חֲמָת עַד־יָם הָעֲרָבָה⟧ (Jeroboam II's restored border, said to be by the word of Jonah).
- 7.3, 7.6 ⟦Amos 7.3|נִחַם יְהוָה עַל־זֹאת⟧ and ⟦Exod 32.14|וַיִּנָּחֶם יְהוָה עַל־הָרָעָה⟧ (intercession answered).
- 7.11, 7.17 ⟦Amos 7.17|וְיִשְׂרָאֵל גָּלֹה יִגְלֶה מֵעַל אַדְמָתוֹ⟧ and ⟦2Kgs 17.23|וַיִּגֶל יִשְׂרָאֵל מֵעַל אַדְמָתוֹ⟧, where Kings says this was ⟦2Kgs 17.23|כַּאֲשֶׁר דִּבֶּר בְּיַד כָּל־עֲבָדָיו הַנְּבִיאִים⟧, the same phrase as ⟦Amos 3.7|עֲבָדָיו הַנְּבִיאִים⟧.
- 7.10-17 (a prophet from Judah speaking against the altar at Bethel and opposed there) and 1 Kgs 13: shape only; to be held as possible structural relation.
- 9.2 ⟦Amos 9.2|וְאִם־יַעֲלוּ הַשָּׁמַיִם⟧ with ⟦Amos 9.2|בִשְׁאוֹל⟧ and ⟦Ps 139.8|אִם־אֶסַּק שָׁמַיִם שָׁם אָתָּה וְאַצִּיעָה שְּׁאוֹל⟧: shared pairing, different verbs.
- 9.7 ⟦Amos 9.7|וּפְלִשְׁתִּיִּים מִכַּפְתּוֹר⟧ and ⟦Deut 2.23|כַּפְתֹּרִים הַיֹּצְאִים מִכַּפְתּוֹר⟧.
- 9.8 ⟦Amos 9.8|בַּמַּמְלָכָה הַחַטָּאָה וְהִשְׁמַדְתִּי אֹתָהּ מֵעַל פְּנֵי הָאֲדָמָה⟧ and ⟦1Kgs 13.34|לְחַטַּאת בֵּית יָרָבְעָם וּלְהַכְחִיד וּלְהַשְׁמִיד מֵעַל פְּנֵי הָאֲדָמָה⟧.
- 9.11-12: quoted by James in Acts 15:16-17, from a Greek form. To be read.
- 9.14 ⟦Amos 9.14|וְשַׁבְתִּי אֶת־שְׁבוּת עַמִּי⟧: a phrase frequent in later prophets and Deut 30:3.

## 6. Citation formulas ("as it is written", "to fulfil")

Amos itself contains no formula of the kind "as it is written" or "to fulfil". The nearest are internal reports of speech: ⟦Amos 5.14|כַּאֲשֶׁר אֲמַרְתֶּם⟧ (what the people have said, not a written text); ⟦Amos 7.11|כִּי־כֹה אָמַר עָמוֹס⟧ (Amaziah's report of Amos); ⟦Amos 2.12|לֵאמֹר לֹא תִּנָּבְאוּ⟧ and ⟦Amos 7.16|אַתָּה אֹמֵר לֹא תִנָּבֵא⟧ (the prohibition quoted twice, by YHWH of Israel and by Amos of Amaziah). Formulas at the other end point to Amos: Acts 7:42 (Stephen: "as it is written in the book of the prophets") and Acts 15:15 (James: "the words of the prophets agree, as it is written"); and 2 Kgs 17:23, which states that Israel's exile came about "as he spoke by all his servants the prophets" without naming Amos.

## 7. Questions and difficulties

1. 1.1 ⟦Amos 1.1|אֲשֶׁר חָזָה עַל־יִשְׂרָאֵל⟧: "the words ... which he saw". Words "seen" (cf. Isa 2:1). The book's visions (7-9) bear this out.
2. 1.3 ⟦Amos 1.3|לֹא אֲשִׁיבֶנּוּ⟧: the object "it" is unstated (the decree, the punishment, the wrath?). Leave the referent open.
3. 1.11 ⟦Amos 1.11|וְשִׁחֵת רַחֲמָיו⟧: "destroyed his compassion" or "his allies/womb-kin"? Lexical doubt.
4. 2.1 burning the bones of the king of Edom to lime: no narrative of this event in Scripture that I know.
5. 2.4: Judah's charge is rejecting ⟦Amos 2.4|תּוֹרַת יְהוָה⟧ and being misled by ⟦Amos 2.4|כִּזְבֵיהֶם⟧; it alone is a charge about torah rather than violence.
6. 2.7 ⟦Amos 2.7|הַנַּעֲרָה⟧: the definite "the girl": who? Cultic or domestic? The text does not say; leave open. ⟦Amos 2.8|וְיֵין עֲנוּשִׁים⟧: wine of the fined.
7. 2.13 ⟦Amos 2.13|מֵעִיק⟧: hapax-like verb עוק; "press down" or "make totter"? Lexical doubt.
8. 3.9 the LXX is reported to read "Assyria" for Ashdod; check Swete.
9. 3.12 ⟦Amos 3.12|בִּפְאַת מִטָּה וּבִדְמֶשֶׁק עָרֶשׂ⟧: obscure; "Damascus" or a word for a couch-fabric?
10. 4.3 ⟦Amos 4.3|הַהַרְמוֹנָה⟧: unknown place or word.
11. 5.26 ⟦Amos 5.26|סִכּוּת מַלְכְּכֶם⟧ and ⟦Amos 5.26|כִּיּוּן⟧: common nouns ("booth of your king") or names of astral deities? Vocalisation; Greek differs (Acts 7:43).
12. 5.25: is the question expecting "no" (no sacrifices in the wilderness) or a different point? Uncertain.
13. 6.10 ⟦Amos 6.10|וּמְסָרְפוֹ⟧: "the one who burns him"? Hapax. Dialogue speakers uncertain.
14. 6.12 ⟦Amos 6.12|אִם־יַחֲרוֹשׁ בַּבְּקָרִים⟧: a division "בַּבָּקָר יָם" proposed by some; the text as written.
15. 7.7-8 ⟦Amos 7.7|אֲנָךְ⟧: plumb line, or tin? Single occurrence word in Scripture.
16. 7.14 ⟦Amos 7.14|לֹא־נָבִיא אָנֹכִי⟧: verbless; past or present ("I was not" / "I am not")?
17. 8.2 ⟦Amos 8.2|כְּלוּב קָיִץ⟧ / ⟦Amos 8.2|בָּא הַקֵּץ⟧: a wordplay of sound.
18. 8.3 ⟦Amos 8.3|שִׁירוֹת הֵיכָל⟧: "songs" or (with different vowels) "singing women"? 
19. 8.14 ⟦Amos 8.14|בְּאַשְׁמַת שֹׁמְרוֹן⟧: "the guilt of Samaria" or a deity name? ⟦Amos 8.14|וְחֵי דֶּרֶךְ בְּאֵר־שָׁבַע⟧: "the way of Beersheba".
20. 9.1 who is commanded ⟦Amos 9.1|הַךְ הַכַּפְתּוֹר⟧? Which altar?
21. 9.11 suffix discord: ⟦Amos 9.11|פִּרְצֵיהֶן⟧ (fem. pl.), ⟦Amos 9.11|וַהֲרִסֹתָיו⟧ (masc. sg.), ⟦Amos 9.11|וּבְנִיתִיהָ⟧ (fem. sg.).
22. 9.8 and 9.10 against 9.1-4: total destruction, then ⟦Amos 9.8|לֹא הַשְׁמֵיד אַשְׁמִיד⟧. A tension the text holds; state it, do not smooth it.
23. 7.9 against 7.11: Amaziah reports Jeroboam's own death by sword; Amos's report of YHWH speaks of the house of Jeroboam.

## 8. My list of the book's relations to other texts (written before opening the matrix)

Inside the book: 1.2 ↔ 3.4, 3.8 (lion's roar); 2.6-7 ↔ 8.4-6 (repetition); 4.13 ↔ 5.8-9 ↔ 9.5-6 (hymns; 5.8 and 9.6 share a whole line); 8.8 ↔ 9.5 (repetition); 5.7 ↔ 6.12 (justice to wormwood); 5.11 ↔ 9.14 (reversal); 7.8 ↔ 8.2 (repeated verdict); 7.11 ↔ 7.17 (repeated); 1.5 ↔ 9.7 (Kir); 3.15 ↔ 6.4 (ivory); 4.2 ↔ 6.8 ↔ 8.7 (oaths); 5.2 / 8.14 ↔ 9.11 (fall and raise); 2.12 ↔ 7.12-16 (silencing prophets).

To other books, by kind (to be tested):
- Repetition / shared wording with the Twelve: Joel 4:16 (Amos 1.2); Joel 4:18 (Amos 9.13); Hos 8:14 (Amos 2.5 fire formula); Hos 4:15 (Amos 4.4, 5.5, 8.14); Hag 2:17 (Amos 4.9: later text quoting); Zeph 1:13 (Amos 5.11); Mic 1:3 (Amos 4.13); Zech 3:2 (Amos 4.11).
- Torah: Deut 29:4 (Amos 2.10); Exod 22:25-26 (Amos 2.8); Lev 20:3 (Amos 2.7); Num 6:1-4 (Amos 2.11-12); Gen 12:3 / 28:14 (Amos 3.2); Deut 28:22, 28:30 (Amos 4.9, 5.11); Lev 26:31 (Amos 5.21); Deut 29:22 and Gen 19 (Amos 4.11); Num 20:14 (Amos 1.11); Deut 2:23 (Amos 9.7); Exod 32:14 (Amos 7.3, 7.6); Num 24:20 (Amos 6.1, doubtful).
- Histories: 2 Kgs 14:23-29 (Jeroboam II; Amos 1.1, 6.14, 7.9-11); 2 Kgs 8:12, 10:32-33, 13:7 (Hazael; Amos 1.3-4, 1.13); 2 Kgs 16:9 (Amos 1.5); 2 Kgs 17:23 (Amos 7.11, 7.17); 1 Kgs 12:28-33 and 13 (Bethel altar; Amos 3.14, 7.10-13, 9.1); 1 Kgs 13:34 (Amos 9.8); 1 Kgs 22:39 (Amos 3.15); 2 Kgs 15:8-10 (the end of Jeroboam's house; Amos 7.9) as possible fulfilment, not stated; Zech 14:5 names "the earthquake in the days of Uzziah" (Amos 1.1).
- Writings: Job 9:9, 38:31 (Amos 5.8); Ps 139:7-8 (Amos 9.2, doubtful).
- Later prophets: Isa 13:19 and Jer 49:18, 50:40 (overthrow of Sodom formula); Jer 7:25 etc. (servants the prophets).
- New Testament: Acts 7:42-43 (Amos 5.25-27, quotation with formula); Acts 15:16-17 (Amos 9.11-12, quotation with formula).
- Deuterocanon: Tobit 2:6 names Amos's prophecy and quotes 8.10 (to be checked whether the matrix holds Tobit).

## 9. What the authorship and audience record changed

Read after step 1 (2026-12-16). The record changes little in my reading; it confirms and adds the following:
- It confirms from the text that the oral addressees are the northern kingdom at Bethel and Samaria, with Zion included at 6.1, and that 7.10-17 is third-person narrative, so the book has a narrator other than Amos there. This agrees with my speaker notes (section 2).
- It adds canonical testimony I had listed only in part: Zech 14:5 recalls "the earthquake in the days of Uzziah" (the earthquake of 1.1); Tobit 2:6 names Amos and recalls 8.10; Acts 7:42-43 and Acts 15:15-17 cite 5.25-27 and 9.11-12 with citation formulas. Sir 49:10 and 2 Esd 1:39-40 concern the Twelve as a group and do not bear on any single passage.
- It notes the Damascus Document (CD 7:14-21) quoting 5.26-27 and 9.11. That is Second Temple reception (third tier); it is recorded as a later reading and not used to interpret the text.
- Its scholarship positions (later editions, 9.11-15 as an addition) are critical claims (critical scholarship tier) and are not brought to the reading. The text of 9.11-15 is read as it stands, as the book's close.
- It does not give a setting or audience for individual passages; those I take from the text alone (for example 4.1 the women of Samaria; 7.10-13 the royal sanctuary at Bethel; 6.1 Zion and Samaria).

## Close of the book

Prayer at the close of the book (2026-12-16): I prayed, in the name of Jesus and with thanksgiving, that God's name be hallowed and His kingdom and will be served by this work on Amos; I asked forgiveness for any error I have made in reading or recording His word, that such errors be found and corrected by those who review it, and that the work be kept from evil and from any false teaching or false correlation.
