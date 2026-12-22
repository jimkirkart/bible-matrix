exec(open('/tmp/fix3/correct.py').read())
TH='The link rested on theme alone: the two passages share no wording, and the text does not itself draw the connection.'
FU='The link was typed as a fulfilment, but the text names no fulfilment and the passages share no wording; the connection was the analyst\'s, not the text\'s.'
MQ='The wording quoted as shared does not stand in the target verse; the note now quotes what each text actually says.'
MV='The wording quoted as shared stands in a neighbouring verse, not the verse linked; the link now points to that verse.'
# ---- links (criterion 4)
rmlink('1Kgs.2.26a','1Sam.2.35',FU+' 1 Kgs 2:27 names fulfilment only of the word against the house of Eli (1 Sam 2:31), which remains linked.')
renote('1Kgs.12.12a','1Kgs.12.5',"שׁוּבוּ אֵלַי, with the explicit back-reference כַּאֲשֶׁר דִּבֶּר הַמֶּלֶךְ (12.5 has עֹד שְׁלֹשָׁה יָמִים, 12.12 בַּיּוֹם הַשְּׁלִישִׁי)",MQ)
rmlink('1Kgs.20.38a','1Kgs.22.35',FU+' 1 Kgs 22:38 cites only the word about the dogs.')
rmlink('1Kgs.22.29a','1Kgs.20.42',FU)
renote('1Kgs.22.19a','Isa.6.1',"a prophet sees the deity seated on a throne: shared יֹשֵׁב עַל־כִּסֵּא and the verb ראה (1 Kgs 22:19 רָאִיתִי אֶת־יְהוָה; Isa 6:1 וָאֶרְאֶה אֶת־אֲדֹנָי)",MQ)
rmlink('1Sam.3.2a','Exod.27.21','The only shared word, נֵר, is absent from Exod 27:21, and מֵעֶרֶב עַד־בֹּקֶר is absent from 1 Sam 3; the link read the Exodus lamp ordinance into the narrative.')
rmlink('1Sam.28.15a','1Sam.31.6',FU+' The note\'s "the next day" is also not established by the text, since chapters 29-30 intervene.')
rmlink('1Sam.31.1a','1Sam.28.19',FU)
rmlink('1Sam.30.21a','Num.31.27','חצה occurs only in Num 31:27 and חלק only in 1 Sam 30:24; the link imported a Torah spoil law into a passage that presents David\'s ruling as a statute "from that day".')
retarget('2Kgs.11.17a','Deut.26.17','Deut.26.18',"לִהְיוֹת לְעָם לַיהוָה (2 Kgs 11:17) / לִהְיוֹת לוֹ לְעַם סְגֻלָּה (Deut 26:18)",MV)
rmlink('2Kgs.11.9a','Deut.17.18',TH+' עֵדוּת does not occur in Deut 17:18, and the note read "a written copy of the law" into the undefined הָעֵדוּת.')
retarget('2Kgs.14.8a','Judg.9.8','Judg.9.15',"a plant fable with the thorn and the cedars of Lebanon: הַחוֹחַ אֲשֶׁר בַּלְּבָנוֹן ... הָאֶרֶז (2 Kgs 14:9) / אָטָד ... אַרְזֵי הַלְּבָנוֹן (Judg 9:15)",'The note claimed אָטָד and בַּלְּבָנוֹן in Judg 9:8, where neither occurs; the thorn and the cedars of Lebanon stand in Judg 9:15, so the link now points there with the actual wording of each.')
rmlink('2Kgs.22.14a','2Kgs.25.9',FU)
rmlink('2Sam.15.19a','Ruth.1.16',TH+' The quoted "בַּאֲשֶׁר … שָׁם" occurs in neither verse as quoted.')
retarget('Deut.1.16a','Exod.18.22','Exod.18.26',"the hard case brought to Moses: אֶת־הַדָּבָר הַקָּשֶׁה יְבִיאוּן אֶל־מֹשֶׁה (Exod 18:26) / וְהַדָּבָר אֲשֶׁר יִקְשֶׁה מִכֶּם תַּקְרִבוּן אֵלַי (Deut 1:17)",MV+' Exod 18:22 reads הַדָּבָר הַגָּדֹל.')
retarget('Deut.19.20a','Exod.21.23','Exod.21.24',"עַיִן ... שֵׁן ... יָד ... רֶגֶל (Exod 21:24 with תַּחַת; Deut 19:21 with בְּ)",MV+' The note also put תַּחַת in Deuteronomy, which uses בְּ.')
rmlink('Deut.31.10a','Neh.8.18',FU+' Neh 8:18 neither cites Deut 31 nor contains סֻכּוֹת.')
rmlink('Deut.33.22a','Judg.18.29',TH+' The blessing speaks of a lion\'s whelp leaping from Bashan; the link read the later Danite migration into it.')
rmlink('Exod.6.20a','Lev.18.12',TH+' Lev 18:12 has עֶרְוַת אֲחוֹת־אָבִיךָ, not דֹּדָתוֹ, and the note\'s "later prohibited" was an evaluation the text does not make here.')
rmlink('Exod.10.2a','Exod.12.26',TH)
renote('Exod.10.2a','Exod.13.8',"telling the son: shared בִּנְךָ (10:2 תְּסַפֵּר בְּאָזְנֵי בִנְךָ; 13:8 וְהִגַּדְתָּ לְבִנְךָ)",MQ)
rmlink('Exod.12.31a','Exod.10.29','The link rested on narrative irony, not shared wording; the quoted phrase does not occur in 12:31-32.')
rmlink('Gen.1.6a','Gen.7.11','The note itself conceded that the wording does not recur; the link was thematic.')
rmlink('Gen.1.26a','Gen.11.7','The link rested on a shared grammatical feature (a divine first-person plural), not on any shared word.')
renote('Gen.12.11a','Gen.26.7',"אֲחֹתִי הִוא, with the wife's appearance as the reason (12:11 יְפַת־מַרְאֶה; 26:7 טוֹבַת מַרְאֶה)",MQ)
renote('Gen.22.15a','Gen.15.5',"the stars and the heavens as the measure of the seed: הַכּוֹכָבִים, הַשָּׁמַיְמָה (15:5) / כְּכוֹכְבֵי הַשָּׁמַיִם (22:17)",MQ)
rmlink('Gen.27.37a','2Kgs.8.20','The entry itself conceded no shared wording; the oracle does not name Edom, and the link read a later event into it.')
rmlink('Gen.35.21a','Lev.18.8',TH+' Gen 35:22 contains neither עֶרְוָה nor אֵשֶׁת.')
rmlink('Gen.37.9a','Gen.50.18',TH+' The dream\'s verb is השתחוה; 50:18 has וַיִּפְּלוּ לְפָנָיו.')
rmlink('Gen.44.14a','Gen.42.21','The link paired two different words (אֲשֵׁמִים / עֲוֺן) by the theme of guilt; no lexeme is shared.')
retarget('Gen.48.17a','Num.6.23','Num.6.26',"blessing with the verb שׂים: יְשִׂמְךָ אֱלֹהִים (Gen 48:20) / וְיָשֵׂם לְךָ שָׁלוֹם (Num 6:26)",MV)
rmlink('Gen.49.5a','Josh.19.1',FU)
rmlink('Gen.49.5a','Josh.21.41',FU)
retarget('Gen.49.13a','Deut.33.18','Deut.33.19',"Zebulun and the seas: לְחוֹף יַמִּים (Gen 49:13) / שֶׁפַע יַמִּים יִינָקוּ (Deut 33:19, continuing the saying on Zebulun of 33:18)",MV)
rmlink('Gen.49.16a','Judg.18.27',TH+' Judg 18:27 names neither Dan nor the serpent of the saying.')
rmlink('Gen.49.27a','Judg.20.16',TH+' Judg 20:16 does not name Benjamin.')
rmlink('Gen.50.15a','Gen.37.7',FU+' The verbs differ (וַיִּפְּלוּ / תִּשְׁתַּחֲוֶיןָ); the note itself said only "cf.".')
renote('Judg.1.14a','Josh.15.19',"near-verbatim request: בְרָכָה ... גֻּלֹּת עִלִּית / עִלִּיּוֹת ... גֻּלֹּת תַּחְתִּית / תַּחְתִּיּוֹת (Judg 1:15 הָבָה־לִּי; Josh 15:19 תְּנָה־לִּי)",MQ)
retarget('Judg.9.28a','Gen.34.2','Gen.34.6',"חֲמוֹר אֲבִי־שְׁכֶם, the name pair",MV)
renote('Judg.11.19a','Num.21.23',"near-verbatim refusal: וְלֹא־נָתַן סִיחֹן אֶת־יִשְׂרָאֵל עֲבֹר בִּגְבֻלוֹ (Num 21:23) / וְלֹא־הֶאֱמִין סִיחוֹן אֶת־יִשְׂרָאֵל עֲבֹר בִּגְבֻלוֹ (Judg 11:20), and יָהְצָה",MQ)
retarget('Lev.9.15a','Exod.29.38','Num.28.23',"מִלְּבַד עֹלַת הַבֹּקֶר (Lev 9:17; Num 28:23)",'עֹלַת הַבֹּקֶר does not occur in Exod 29:38; the exact phrase מִלְּבַד עֹלַת הַבֹּקֶר stands in Num 28:23, so the link now points there.')
renote('Lev.19.35a','Exod.20.2',"self-identification with the exodus: אָנֹכִי יְהוָה אֱלֹהֶיךָ אֲשֶׁר הוֹצֵאתִיךָ מֵאֶרֶץ מִצְרַיִם (Exod 20:2) / אֲנִי יְהוָה אֱלֹהֵיכֶם אֲשֶׁר־הוֹצֵאתִי אֶתְכֶם מֵאֶרֶץ מִצְרָיִם (Lev 19:36)",MQ)
renote('Num.11.11a','Exod.33.1',"the land sworn to the fathers: הָאֲדָמָה אֲשֶׁר נִשְׁבַּעְתָּ לַאֲבֹתָיו (Num 11:12) / הָאָרֶץ אֲשֶׁר נִשְׁבַּעְתִּי לְאַבְרָהָם לְיִצְחָק וּלְיַעֲקֹב (Exod 33:1)",MQ)
rmlink('Num.24.12a','Num.31.16',TH+' The link read the later attribution of the Peor apostasy to Balaam back into 24:14.')
rmlink('Num.25.16a','Num.31.2',FU+' Num 31:2 is a new command (נְקֹם נִקְמַת), not the execution of צָרוֹר ... וְהִכִּיתֶם.')
rmlink('Num.31.1a','Num.25.17',FU)
rmlink('2Kgs.3.16a','Deut.20.19','The only shared word is עֵץ, and the note\'s "contrary to the Deuteronomic prohibition" was a verdict that 2 Kgs 3 does not give.')
# ---- meta / evidence
m=[x for x in E['Exod.1.11a']['meta'] if x['key']=='pi_ramesses'][0];old=m['note']
m['note']="Pi-Ramesses at Qantir was built by Ramesses II in the 13th century BCE, corroborating Raamses as a royal Delta city of that period. Papyrus Leiden I 348 mentions 'apiru dragging stone for the great pylon of a Ramesses II building, usually located at Memphis, not Pi-Ramesses. The witness bears on dating the tradition to the 13th century or later and does not attest Israelite labour."
log('Exod.1.11a','Corrected the external-evidence note on Papyrus Leiden I 348 (it had said the papyrus mentions \'apiru hauling stone for Pi-Ramesses).','The papyrus speaks of \'apiru dragging stone for a pylon of a Ramesses II building that is usually located at Memphis; the earlier note misstated its place.')
for i,k in [('Exod.2.3a','sargon_birth_legend'),('Exod.7.20a','egyptian_papyri_other')]:
    m=[x for x in E[i]['meta'] if x['key']==k][0];m['relation']='silent'
    m['note']=m['note'].replace('corroborating this literary motif; that is the extent of it.','a parallel literary motif that gives no evidence for the event itself.').replace("corroborating the image in Egyptian literature.","a parallel image in Egyptian literature.")
    log(i,'Changed the relation of the evidence from "corroborates" to "silent".','The witness is a literary parallel; as the note itself says, it offers no evidence for the event, so it cannot corroborate it.')
E['Exod.21.28a']['metaCandidate']=E['Exod.21.28a']['metaCandidate'].replace('30 shekels for a slave in LH 252','one-third mina, i.e. 20 shekels, for a slave in LH 252')
log('Exod.21.28a','Corrected the value for a slave in Laws of Hammurabi §252 from 30 shekels to one-third mina (20 shekels).','LH §252 sets one-third mina of silver for a slave; the earlier figure was an error and contradicted the entry\'s own evidence note.')
e=E['Josh.15.16a'];e['divergence']='LXX Josh 15:18 has Achsah counselling Othniel, saying that she will ask her father for a field (συνεβουλεύσατο αὐτῷ λέγουσα Αἰτήσομαι τὸν πατέρα μου ἀγρόν), where the MT has her inducing him to ask. The reversed subject (Othniel urging her) belongs to the LXX of Judg 1:14, not to Joshua.'
e['ambiguity']="Subject of the asking: in the MT Achsah induces Othniel (וַתְּסִיתֵהוּ) to ask her father for a field, but it is she who then asks Caleb."
log('Josh.15.16a','Corrected the divergence and ambiguity fields on the Septuagint of Josh 15:18.','The reversed subject (Othniel urging Achsah) is the reading of LXX Judg 1:14; LXX Josh 15:18 has Achsah counselling Othniel. The variant had been assigned to the wrong book.')
# ---- claims / speakers / ambiguity (criteria 2 and 3)
e=E['1Kgs.11.32a'];old=e['claim']
e['claim']="YHWH, through Ahijah, declares that one tribe will remain to Solomon for the sake of David and Jerusalem; the reason he gives in 11:33 (they forsook YHWH, worshipped Ashtoreth, Chemosh and Milkom, and did not walk in his ways as David did) is the reason for tearing the kingdom from Solomon (11:31), not for the tribe that remains."
log('1Kgs.11.32a',f'Rewrote the claim (was: "{old}").','The earlier claim attached the causal clause of 11:33 to the tribe that remains, reversing the text\'s logic: in the oracle that clause gives the reason for tearing the kingdom away.')
e=E['2Kgs.17.21a'];old=e['gloss']
e['gloss']=old.replace('For Israel tore away from the house of David','For he tore Israel from the house of David')
e['ambiguity']="The subject of קָרַע (3ms) is not stated: YHWH (the subject of 17:20) tearing Israel from the house of David, as JPS 1917 reads and as 1 Kgs 11:31 has YHWH tearing the kingdom; or Israel tearing itself away. The gloss follows the nearer subject, YHWH."
log('2Kgs.17.21a','Changed the gloss from "For Israel tore away from the house of David" to "For he tore Israel from the house of David" and recorded the ambiguity.','The gloss had silently settled who tore; the grammar allows YHWH (subject of 17:20) as the one who acts, which changes who acted.')
e=E['Num.18.21a'];old=e['claim']
e['claim']=old.replace("bear the people's iniquity","bear their iniquity (עֲוֺנָם)")
e['ambiguity']="Whose iniquity the Levites bear in 18:23 (עֲוֺנָם, 'their iniquity') is not stated: the Levites' own, or that of the Israelites who approach the tent."
log('Num.18.21a','Changed "bear the people\'s iniquity" to "bear their iniquity (עֲוֺנָם)" in the claim and recorded the ambiguity.','The claim had silently resolved the referent of the suffix, which decides whether the bearing is vicarious.')
e=E['Deut.12.8a'];old=e['claim']
e['claim']="Moses commands that Israel shall not do as 'we' are doing here today, each what is right in his own eyes, for they have not yet come to the rest and the inheritance; once YHWH gives rest from enemies across the Jordan, all offerings are to be brought to the place where YHWH causes his name to dwell, and the household with the Levite are to rejoice there, since the Levite has no portion."
log('Deut.12.8a',f'Rewrote the opening of the claim (was: "{old[:120]}...").','The verse is a prohibition (לֹא תַעֲשׂוּן), which the earlier claim had softened into a description of present practice.')
for i in ['Gen.16.10a']:
    E[i]['speaker']={'type':'god','name':'YHWH','mediator':'messenger of YHWH'}
    log(i,'Changed the speaker from the messenger in his own voice (other being) to God, with the messenger of YHWH as mediator.','The promise אַרְבֶּה ("I will multiply") is in the divine first person; the matrix rule records such speech as God speaking through the messenger. The flag on the identity of the speaker is kept.')
E['Gen.31.10a']['speaker']={'type':'god','name':'God (the God of Bethel)','mediator':'messenger of God (as reported by Jacob)'}
log('Gen.31.10a','Changed the speaker from the messenger in his own voice (other being) to God, with the messenger as mediator.','The speaker says אָנֹכִי הָאֵל בֵּית־אֵל, divine first-person speech; this also makes the entry consistent with the unit\'s other divine self-identifications. The flag is kept.')
# evaluations of the wrong figure
for i in ['Deut.7.17a','Deut.8.17a','Deut.9.4a']:
    ev=E[i]['evaluations'][0];ev['of']='Israel (its anticipated inner speech)'
    log(i,'Changed the figure evaluated from Moses to Israel.','The inner speech that the text rebuts (כִּי תֹאמַר בִּלְבָבְךָ / וְאָמַרְתָּ בִּלְבָבֶךָ / אַל־תֹּאמַר בִּלְבָבְךָ) is put in Israel\'s mouth, not Moses\'.')
addeval('Deut.9.4a',{'evaluator':'Moses','of':'Israel','ref':'Deut.9.6','note':'כִּי עַם־קְשֵׁה־עֹרֶף אָתָּה ("for you are a stiff-necked people")'},'Moses\' own explicit evaluation of Israel in 9:6 had not been recorded.')
ev=E['Deut.9.25a']['evaluations'][0];ev['of']="Egypt ('the land'), its hypothetical speech";ev['evaluator']='Moses (in prayer)'
log('Deut.9.25a','Changed the figure evaluated from Moses to Egypt, whose hypothetical speech Moses\' prayer cites.','The note concerns the speech of "the land" (פֶּן־יֹאמְרוּ הָאָרֶץ, 9:28), not Moses.')
V=lambda i,ev,r='A verdict that the text gives was missing from the evaluations.':addeval(i,ev,r)
V('Deut.9.12a',{'evaluator':'God','of':'Israel','ref':'Deut.9.12','note':'כִּי שִׁחֵת עַמְּךָ ... עַם־קְשֵׁה־עֹרֶף הוּא ("your people have acted corruptly ... it is a stiff-necked people", 9:12-13)'})
V('Deut.31.16a',{'evaluator':'God','of':'Israel','ref':'Deut.31.16','note':'וְזָנָה אַחֲרֵי אֱלֹהֵי נֵכַר־הָאָרֶץ ... וַעֲזָבַנִי וְהֵפֵר אֶת־בְּרִיתִי ("they will whore after foreign gods, forsake me and break my covenant")'})
V('Deut.31.19a',{'evaluator':'God','of':'Israel','ref':'Deut.31.20','note':'וְנִאֲצוּנִי וְהֵפֵר אֶת־בְּרִיתִי ... כִּי יָדַעְתִּי אֶת־יִצְרוֹ ("they will despise me and break my covenant ... for I know their inclination", 31:20-21)'})
V('Deut.32.19a',{'evaluator':'God','of':'Israel','ref':'Deut.32.20','note':'כִּי דוֹר תַּהְפֻּכֹת הֵמָּה בָּנִים לֹא־אֵמֻן בָּם ... קִנְאוּנִי בְלֹא־אֵל ("a perverse generation, children without faithfulness ... they provoked me with a no-god", 32:20-21)'})
V('Deut.32.48a',{'evaluator':'God','of':'Moses and Aaron','ref':'Deut.32.51','note':'עַל אֲשֶׁר מְעַלְתֶּם בִּי ... עַל אֲשֶׁר לֹא־קִדַּשְׁתֶּם אוֹתִי ("because you broke faith with me ... because you did not sanctify me")'})
V('Exod.16.27a',{'evaluator':'God','of':'the people','ref':'Exod.16.28','note':'עַד־אָנָה מֵאַנְתֶּם לִשְׁמֹר מִצְוֺתַי וְתוֹרֹתָי ("how long do you refuse to keep my commandments and my teachings?")'})
V('Exod.32.7a',{'evaluator':'God','of':'the people','ref':'Exod.32.7','note':'כִּי שִׁחֵת עַמְּךָ ... סָרוּ מַהֵר מִן־הַדֶּרֶךְ ("your people have acted corruptly ... they have turned aside quickly from the way", 32:7-8)'})
V('Exod.32.9a',{'evaluator':'God','of':'the people','ref':'Exod.32.9','note':'וְהִנֵּה עַם־קְשֵׁה־עֹרֶף הוּא ("behold, it is a stiff-necked people")'})
V('Exod.33.1a',{'evaluator':'God','of':'the people','ref':'Exod.33.3','note':'כִּי עַם־קְשֵׁה־עֹרֶף אַתָּה ("for you are a stiff-necked people"), given as the reason he will not go up among them'})
V('Exod.33.5a',{'evaluator':'God','of':'Israel','ref':'Exod.33.5','note':'אַתֶּם עַם־קְשֵׁה־עֹרֶף ("you are a stiff-necked people")'})
V('Exod.33.17a',{'evaluator':'God','of':'Moses','ref':'Exod.33.17','note':'כִּי־מָצָאתָ חֵן בְּעֵינַי וָאֵדָעֲךָ בְּשֵׁם ("for you have found favour in my eyes and I know you by name"), the stated ground of his action'})
V('Lev.10.1a',{'evaluator':'narrator','of':'Nadab and Abihu','ref':'Lev.10.1','note':'אֵשׁ זָרָה אֲשֶׁר לֹא צִוָּה אֹתָם ("strange fire, which he had not commanded them"), followed by fire from before YHWH consuming them (10:2)'})
V('Lev.18.24a',{'evaluator':'God','of':'the nations of the land','ref':'Lev.18.24','note':'כִּי בְכָל־אֵלֶּה נִטְמְאוּ הַגּוֹיִם ... וָאֶפְקֹד עֲוֺנָהּ עָלֶיהָ ("by all these the nations defiled themselves ... I visited its iniquity upon it", 18:24-25)'})
V('Num.12.4a',{'evaluator':'God','of':'Moses','ref':'Num.12.7','note':'עַבְדִּי מֹשֶׁה בְּכָל־בֵּיתִי נֶאֱמָן הוּא ("my servant Moses: in all my house he is trustworthy")'})
V('Exod.11.3a',{'evaluator':'narrator','of':'Moses','ref':'Exod.11.3','note':'הָאִישׁ מֹשֶׁה גָּדוֹל מְאֹד בְּאֶרֶץ מִצְרַיִם ("the man Moses was very great in the land of Egypt")'},'The narrator\'s evaluation of Moses was recorded only as a ranking, which the text does not make (see the removal of the priority statement).')
# ---- priority statements the text does not make (criterion 5)
RK='The text makes no comparison here: the wording is {w}, not a statement that one thing ranks above another. Under the rule adopted for this matrix only rankings the text itself states are recorded.'
for i,w in [('Exod.11.3a','an intensive ("very great")'),('Gen.4.26a','a temporal notice ("then it was begun")'),('Gen.1.31a','an intensive ("very good"); the note\'s "a grade above the preceding good formulae" was the analyst\'s comparison'),
            ('Gen.10.8a','"began to be" a mighty one and an epithet ("the great city")'),('Gen.25.5a','a report of two separate gifts'),('Gen.22.1a','a set of epithets for Isaac'),
            ('Gen.19.30a','the birth-order labels firstborn and younger'),('Gen.22.20a','a birth-order label in a genealogy'),('Gen.25.12a','a birth-order label in a genealogy'),
            ('Gen.41.28a','an intensive ("very heavy")'),('Gen.45.21a','a list of gifts'),('Num.12.4a','a contrast (לֹא־כֵן, "not so"), not a comparative'),('Num.15.30a','a contrast between unwitting and high-handed sin')]:
    rmprio(i,RK.format(w=w))
e=E['Gen.10.8a'];old=e['claim'];e['claim']=old.replace('who was the first to be a mighty man on earth','who began to be a mighty man on earth')
log('Gen.10.8a','Changed "was the first to be a mighty man" to "began to be a mighty man" in the claim.','הֵחֵל לִהְיוֹת means "began to be"; "the first" was the analyst\'s reading.')
e=E['Gen.45.21a'];old=e['claim'];e['claim']=old.replace('a change of clothes to each','changes of clothes to each')
log('Gen.45.21a','Changed "a change of clothes to each" to "changes of clothes to each".','45:22 has the plural חֲלִפוֹת שְׂמָלֹת for each brother.')
e=E['Gen.4.26a'];e['divergence']="LXX reads οὗτος ἤλπισεν ('this one hoped [to call]'), apparently reading זֶה for אָז and taking the verb from יחל 'to hope' rather than חלל 'to begin' (unverified)."
log('Gen.4.26a','Corrected the retroversion in the divergence field.','The earlier retroversion (זֶה הֵחֵל) is a form meaning "began" and cannot yield the LXX\'s "hoped"; that rendering presupposes the root יחל.')
e=E['Gen.22.1a'];e['purposes']=[p for p in e['purposes'] if p['heb']!='וְהָאֱלֹהִים נִסָּה אֶת־אַבְרָהָם']
log('Gen.22.1a','Removed "and God tested Abraham" from the purpose clauses.','The heading has no purpose syntax; it states what God did, not a clause of purpose.')
for i in ['Gen.21.25a','Gen.43.3a','Gen.47.18a']:
    e=E[i]
    for p in e['purposes']:
        if p['marker']=='lebilti': p['class']='exceptive'
    e['flag']=None if i!='Gen.43.3a' else e['flag']
    log(i,'Changed the class of the בִּלְתִּי clause from "negative purpose" to "exceptive" and removed the flag that said no class fitted.','בִּלְתִּי here means "except/unless"; the schema has an exceptive class, so the flag\'s statement that none fitted was wrong.')
e=E['Gen.43.3a'];e['flag']=None;e['subject']=[s for s in e['subject'] if s!='the_text']
log('Gen.43.3a','Removed "the text" from the subjects.','The man\'s solemn warning (הָעֵד הֵעִד) is not a statement about scripture.')
json.dump(G,open(f'{D}/graph.json','w'),ensure_ascii=False,separators=(',',':'))
for c in C: json.dump(DATA[c],open(f'{D}/{c}.json','w'),ensure_ascii=False,separators=(',',':'))
n=sum(1 for e in E.values() if e.get('corrections'))
print('entries corrected',n,'log lines',sum(len(e.get('corrections',[])) for e in E.values()))
