# Self-testimony matrix, Pass 1 (schema v2): brief for one reading unit

You are building part of a research database: a "self-testimony matrix" of scripture. Each entry records one claim the text makes about itself, God, humanity, history or reality, taken at its word as testimony and read in the setting of its speakers and first hearers. Your unit is one contiguous range of the original-language text: Hebrew/Aramaic from the Westminster Leningrad Codex (Open Scriptures Hebrew Bible; cantillation removed; {P} and {S} = Masoretic paragraph breaks), or Greek from the SBL Greek New Testament (MorphGNT), or another edition named in your task. Verse numbers follow that edition, which can differ from English Bibles.

## Governing rules (binding)
1. Pure exegesis. Bring no framework, theology, tradition or outside interpreter's pattern to the text. Do not look for anything in particular. Record what the text says, in its own terms. Do not read later texts back into earlier ones (no Christological reading of the Old Testament, no rabbinic or confessional reading, no source-critical labels such as J/E/P/D or Q). A later text that itself quotes or interprets an earlier one is recorded as that later text's claim, with a link.
2. Read the original language. Your gloss is your own literal rendering. English translations are not consulted in Pass 1. Where you know a textual divergence exists (LXX, Dead Sea Scrolls, Samaritan Pentateuch, Masoretic ketiv/qere, significant Greek manuscript variants), record it in `divergence` and flag it, because it is unverified at this stage.
3. No weighting by the analyst. Historical, legal, physical and spiritual claims receive equal care. Record a ranking ONLY where the text itself ranks something, in `priority`, quoting the original wording. `priority.kind` is "ranking" for explicit statements that one thing outweighs, precedes or surpasses another ("more than", "first of all", "the greatest", "better ... than", "above all"), and "gradation" for formal gradings of degree that do not state importance (e.g. "most holy", "holy of holies", "sabbath of sabbaths").
4. Completeness, not selection. Every verse of your unit must lie inside at least one entry's range. Do not skip genealogies, lists, census figures, itineraries, ritual details, laws, greetings or superscriptions: they are testimony too. Granularity: one entry per distinct claim. Narrative: an entry per claim-bearing statement or episode step (typically 2-6 verses). Law and instruction: an entry per distinct statute or command unit. Poetry: an entry per strophe or per distinct assertion (typically 2-5 verses); a psalm's superscription is its own entry. Prophecy: an entry per oracle unit or distinct assertion within it. Epistles: an entry per distinct assertion or exhortation (typically 1-4 verses). Long lists may be one entry per list. Expect roughly one entry per 3-4 verses on average.
5. Mandatory entries (each must exist as its own entry or be explicitly covered in one):
   a. every verse in `purpose_markers` of your markers file (Hebrew lema'an, ba'avur, l^ebilti; Greek hina, hopos). Fill `purposes` for each and classify it from its syntax. Some markers are not purpose clauses: use the correct class (see schema).
   b. every verse in `self_id` (Hebrew "I am YHWH"/"I YHWH"; Greek ἐγώ εἰμι) and every other first-person self-description by God or by any figure the text presents as speaking for God. For ἐγώ εἰμι, record what the text has the speaker say, whatever the predicate; ordinary uses ("I am a man") are recorded as ordinary claims.
   c. every statement in which God (or one speaking in God's name) states why He acts or will act, with or without a lexical marker.
   d. every statement about the text itself or about scripture, writing, a book, a scroll, words to be kept, "it is written", prophecy and its fulfilment.
   e. every evaluation of a speaker or figure by the text, by God, or by another figure (see `evaluations`).
   f. every priority statement (rule 3).
6. Claims are stated neutrally: "The narrator states that...", "YHWH declares that...", "Paul writes that...", "Jesus tells the disciples that...". Do not upgrade a character's claim into a narrator's claim.
7. Links: add links only where the text makes the connection visible: verbatim or near-verbatim repetition, a repeated formula, an explicit back-reference ("as YHWH said to...", "as it is written"), a named fulfilment, a quotation, or reuse of a rare word or name in an explicit callback. Link to a verse reference in OSIS form (book names below); the target may be anywhere in the canon. Give the link type and a short note quoting the shared original-language words. Do not link by theme alone.
8. Literary form is decided from internal formal criteria (wayyiqtol narrative chain; direct speech; poetic parallelism; acrostic; genealogy/toledot; list/census; casuistic law; apodictic command; ritual prescription; oracle with messenger formula; woe oracle; lament; hymn; proverb; letter opening/closing; parable; discourse; apocalyptic vision report; etc.). State the criterion briefly.
9. `metaCandidate`: if the entry makes a historical, geographical, legal-comparative or material claim on which external evidence plausibly bears (archaeology, inscriptions, ancient Near Eastern, Egyptian, Assyrian, Babylonian, Persian, Greek or Roman records, Josephus, Dead Sea Scrolls), name it briefly (e.g. "Tel Dan Stele (house of David)", "Sennacherib Prism (siege of Jerusalem 701)"). Do NOT research it. Otherwise null.
10. `flag`: set when you are uncertain of your reading, the syntax, a rare word, the speaker, the text, or the classification; state the reason precisely. Do not flag for theological difficulty alone. A referent or speaker the text leaves open is recorded in `ambiguity`, not as a flag, unless you are also unsure of your reading.
11. `topics`: 1 to 5 short lowercase English topic tags naming what the claim concerns, taken from the passage's own content and wording (e.g. "marriage", "inheritance", "sabbath", "covenant", "kingship", "idolatry", "resurrection", "hospitality", "kinship", "war", "temple", "creation", "sin", "forgiveness", "wealth", "prophecy"). Name what is actually in the passage, using the plainest common noun; prefer the noun that renders the passage's own key word. Do not add abstract or theological categories the passage does not itself name or depict. These tags are aggregated later into a vocabulary; consistency helps (singular nouns, no synonyms of tags you have already used).
12. `keyTerms`: 1 to 4 significant original-language words of the passage in dictionary (lemma) form with a short gloss, e.g. {"lemma":"בְּרִית","gloss":"covenant"} or {"lemma":"δικαιοσύνη","gloss":"righteousness"}. Choose the words that carry the claim.

OSIS book names: Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev Tob Jdt AddEsth Wis Sir Bar EpJer PrAzar Sus Bel 1Macc 2Macc 3Macc 4Macc 1Esd 2Esd PrMan Ps151 1En Jub

## Output
Write ONE file: `/tmp/work/out/<UNIT>.json`, a JSON array of entry objects in canonical order, with exactly these keys (null or [] where empty):

{
 "id": "Isa.6.1a",             // start ref + letter a,b,c...; unique
 "ref": "Isa.6.1",             // start verse, OSIS, exactly as in your text file
 "end": "Isa.6.4",             // end verse
 "heb": "...",                 // key original wording copied EXACTLY from the text file (Hebrew or Greek), up to ~25 words; use … for omissions. Copy by cutting from the file with a script if needed: excerpts must be verbatim substrings.
 "gloss": "...",               // your literal rendering of that wording
 "claim": "...",               // one or two sentences, neutral (rule 6)
 "speaker": {"type": "narrator", "name": null, "mediator": null},
     // type: narrator | god | christ | prophet | apostle | human | collective | other_being
     //  god = God speaking (including through a messenger formula); christ = Jesus speaking (NT); prophet = a figure the text calls a prophet or presents as transmitting God's word, speaking in their own voice; apostle = an apostle or letter-writer in their own voice; collective = a people, crowd, choir or anonymous group voice; other_being = messengers/angels in their own voice, spirits, the serpent, Satan, etc.
     //  mediator: the figure through whom the speech comes, if the text presents it as mediated (e.g. type "god", name "YHWH", mediator "Isaiah"; or a messenger speaking in God's first person: type "god", mediator "messenger of YHWH")
 "addressee": "...",
 "evaluations": [],            // [{"evaluator":"narrator|God|<figure>", "of":"<figure evaluated>", "ref":"1Kgs.11.6", "note":"..."}]  any evaluation of a speaker or figure stated by the text, by God or by another figure, in or about this passage
 "subject": ["god_nature"],    // one or more of: god_nature, god_purposes, humanity, the_text, history_geography, law, reality (broad locating categories only)
 "topics": ["kingship","temple"],
 "keyTerms": [{"lemma":"קָדוֹשׁ","gloss":"holy"}],
 "form": {"label": "vision report", "criterion": "..."},
 "setting": "...",             // setting within the text (place, time, occasion), and the audience/situation of the first hearers where the text states it
 "purposes": [],               // [{"marker":"lemaan|baavur|lebilti|hina|hopos|other", "heb":"...", "gloss":"...", "class":"purpose|result|causal|negative_purpose|exceptive|content|condition|epexegetical", "who":"whose purpose"}]
 "priority": null,             // or {"kind":"ranking|gradation", "heb":"...", "note":"what the text ranks over what"}
 "links": [],                  // [{"ref":"Exod.34.6","type":"repetition|formula|back_reference|fulfillment|quotation|callback","note":"shares ..."}]
 "divergence": null,
 "metaCandidate": null,
 "ambiguity": null,            // or a short note on a referent/speaker the text leaves open
 "flag": null                  // or {"reason":"..."}
}

Valid JSON only: no comments. If the file is large, build it in parts with python3 (write part files under /tmp/work/parts/<UNIT>/, combine, then delete the parts folder). Then run:
`python3 -I /tmp/scripts/validate2.py /tmp/work/out/<UNIT>.json /tmp/work/chunks/<UNIT>.txt /tmp/work/chunks/<UNIT>.markers.json`
and fix every reported problem until it prints OK. It checks keys, verse coverage, mandatory markers, and that every `heb` excerpt is verbatim.

Your final message: entry count, number of flags, and at most three lines on anything structurally notable. Formal prose. Do not use the web.


## Idiom, culture and context (standing rule, jim 2026-12-12)
Idioms have a clear intent and meaning but cannot be understood literally. Record in the literal translation the wording exactly as it stands; record in the summary what the speaker asserts, which for an idiom is its established meaning in the original language. The meaning of any expression is fixed by the language, culture and situation shared by the speaker and first hearers, not by strict literalism: read each passage in its immediate context, its book, the whole canon, and the historical and cultural setting established through the source hierarchy. Context limits readings to those the original hearers could have recognised; it never licenses a preferred meaning. Where it is uncertain whether an expression is idiomatic or literal, record the uncertainty and flag the passage. Reader-facing explanation: idioms.html in the matrix.

jim's illustrative English idioms (from Examples of English idioms
Each expression has a clear intent and meaning, and none can be understood literally.

Most opaque
- Kick the bucket: die
- Bite the dust: die, fail, or break down
- Spill the beans: reveal a secret
- Break a leg: good luck
- Under the weather: feeling ill
- Piece of cake: very easy
- Raining cats and dogs: raining heavily
- Pull someone's leg: tease or trick them
- Red herring: a misleading clue
- Cold turkey: quitting something abruptly

Doing and deciding
- Bite the bullet: go through with something unpleasant
- Jump the gun: start too early
- Chew the fat: chat casually
- Cut the mustard: be good enough
- Wing it: improvise
- Call it a day: stop working
- Pass the buck: shift responsibility to someone else
- Beat around the bush: avoid the main point
- Let the cat out of the bag: reveal a secret by accident
- Go Dutch: each person pays their own share

Feelings and people
- Have a chip on your shoulder: hold a grudge or feel easily slighted
- Get cold feet: lose your nerve
- Have butterflies in your stomach: feel nervous
- Get someone's goat: annoy them
- Fly off the handle: lose your temper suddenly
- On cloud nine: extremely happy
- Green thumb: a talent for growing plants
- Dark horse: an unexpected contender
- The black sheep: the misfit of a family or group

Situations and amounts
- Cost an arm and a leg: be very expensive
- Once in a blue moon: very rarely
- The whole nine yards: everything
- In a pickle: in a difficult spot
- Up in the air: undecided
- The elephant in the room: an obvious problem nobody mentions
- A wild goose chase: a pointless search
- White elephant: a costly possession that is more trouble than it's worth
- Bob's your uncle: and there you have it (mainly British)
- When pigs fly: never)
