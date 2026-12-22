# Self-testimony matrix, Pass 1: brief for one chunk

You are building part of a research database: a "self-testimony matrix" of scripture. Each entry records one claim the text makes about itself, God, humanity, history or reality, taken at its word as testimony. Your chunk is one contiguous range of the Hebrew text (Westminster Leningrad Codex via Open Scriptures Hebrew Bible; cantillation removed; {P} = petucha, {S} = setuma paragraph breaks of the Masoretic tradition).

## Governing rules (binding)
1. Pure exegesis. Bring no framework, theology, tradition or outside interpreter's pattern to the text. Do not look for anything in particular. Record what the text says, in its own terms. Do not interpret Christologically, rabbinically, critically or otherwise. Do not use source-critical labels (J, E, P, D) or traditional labels as categories.
2. Read the Hebrew. Your gloss is your own literal rendering of the Hebrew. English translations are not to be consulted in Pass 1; where you know that a well-known textual divergence exists (Samaritan Pentateuch, LXX, Dead Sea Scrolls), record it in `divergence` and set a flag, because it is unverified at this stage.
3. No weighting by the analyst. Historical, legal, physical and spiritual claims are recorded with equal care. Record a ranking ONLY where the text itself ranks something (e.g. "more than", "first", "above all", a superlative, a statement that one thing outweighs another) and put it in `priority` quoting the Hebrew.
4. Completeness, not selection. Every verse of your chunk must lie inside at least one entry's range. Do not skip genealogies, lists, census figures, itineraries, ritual details or laws: they are testimony too. Granularity: one entry per distinct claim. Narrative: an entry per claim-bearing statement or episode step (typically 2-6 verses). Law: an entry per distinct statute or prescription unit (group only formally identical items, e.g. a list of forbidden animals, into one entry). Long lists, genealogies, census tables may be one entry per list, with the claim stating what the list asserts. Expect roughly one entry per 3-5 verses on average.
5. Mandatory entries (each must exist as its own entry or be explicitly covered in one):
   a. every verse in your `markers.json` purpose_markers list (lema'an H4616, ba'avur H5668, l^ebilti H1115). For each, fill `purpose` and classify the clause from its syntax as purpose, result, causal ("because of / for the sake of"), or negative purpose. Some ba'avur instances are causal, not purpose: say so.
   b. every verse in `ani_yhwh` (the self-identification "I am YHWH"/"I YHWH") and any other first-person divine self-description.
   c. every statement in which God states why He acts or will act (with or without a lexical purpose marker, e.g. "so that you will know", "for my name's sake", "because").
   d. every statement about the text itself: writing, a book, a song to be written, words to be kept, "this torah", testimony/witness.
   e. every evaluation of a speaker by the text or by God (e.g. "you have not spoken rightly", "a prophet like Moses", "he lied").
   f. every priority statement (rule 3).
6. Claims are stated neutrally: "The narrator states that...", "YHWH declares that...", "Moses tells Israel that...". Do not upgrade a character's claim into a narrator's claim. A character's speech is recorded as that character's claim, with `speakerEval` filled only if the text itself evaluates that speaker (cite the verse).
7. Links: add links only where the text makes the connection visible: verbatim or near-verbatim repetition of a phrase or formula, explicit back-reference ("as YHWH said to..."), named fulfillment ("and it was so as he had said"), reuse of a rare word or name in an explicit callback. Link to a verse reference (OSIS form, e.g. "Gen.17.7"); the reference may be outside your chunk and outside the Torah. Give the link type and a short note with the shared Hebrew words. Do not link by theme alone.
8. Literary form is decided from internal formal criteria in the passage (wayyiqtol narrative chain; direct speech; poetic parallelism; genealogy/toledot formula; list/census; casuistic "if/ki...then" law; apodictic command/prohibition; ritual prescription; blessing/curse/oracle; covenant formula; song; itinerary; etc.). State the criterion briefly.
9. `metaCandidate`: if the entry makes a historical, geographical, legal-comparative or material claim on which external evidence (archaeology, inscriptions, ancient Near Eastern texts and law codes, Egyptian/Mesopotamian records) plausibly bears, name the evidence briefly (e.g. "Laws of Hammurabi 196-201 (talion)"). Do NOT research it; a separate step does. Otherwise null.
10. `flag`: set when you are uncertain of your reading, the syntax, a rare word, the speaker, the text, or the classification; state the reason precisely. Do not flag for theological difficulty alone.

## Output
Write ONE file with the Write tool: `/tmp/work/out/<CHUNK>.json`, a JSON array of entry objects in canonical order. Use exactly this schema (all keys present; null where empty):

{
 "id": "Gen.1.1a",            // start ref + letter a,b,c... unique
 "ref": "Gen.1.1",            // start verse, OSIS
 "end": "Gen.1.1",            // end verse, OSIS (same as ref if single)
 "heb": "בְּרֵאשִׁית בָּרָא אֱלֹהִים ...",  // the key original wording (copy from the text, up to ~20 words; use … for omissions)
 "gloss": "In beginning God created the heavens and the earth",  // your literal rendering of heb
 "claim": "The narrator states that God (Elohim) created the heavens and the earth at the beginning.", // one or two sentences
 "speaker": {"type": "narrator", "name": null},  // type: narrator | god | prophet | human | other_being ; name e.g. "YHWH", "Elohim", "Moses", "Pharaoh", "the serpent", "messenger of YHWH". Use "prophet" only for a figure the text itself calls a prophet (navi) or whom the text presents as transmitting YHWH's words ("YHWH spoke to Moses saying"); put the God-speech itself under type "god".
 "addressee": "unspecified readers", // who is addressed within the text
 "speakerEval": null,          // or {"ref": "Job.42.7", "note": "..."} only where the text evaluates this speaker
 "subject": ["god_nature"],     // one or more of: god_nature, god_purposes, humanity, the_text, history_geography, law, reality  (for locating only)
 "form": {"label": "narrative", "criterion": "wayyiqtol chain opens after a verbless/qatal heading"},
 "setting": "primeval; no location named",  // setting within the text
 "purpose": null,              // or {"marker":"lemaan|baavur|lebilti|other", "heb":"...", "gloss":"...", "class":"purpose|result|causal|negative_purpose", "who":"whose purpose (God, Moses, Israel...)"}
 "priority": null,             // or {"heb":"...", "note":"what the text ranks over what"}
 "links": [],                  // [{"ref":"Exod.20.11","type":"repetition|back_reference|fulfillment|quotation|formula|callback","note":"shares ... "}]
 "divergence": null,           // or "SP/LXX/DSS reading ... (unverified)"
 "metaCandidate": null,
 "flag": null                  // or {"reason": "..."}
}

Valid JSON only: no comments, escape internal double quotes. Write the file in one go if you can; if it is large you may build it in parts with Bash (e.g. write part files then combine with python3) but the final file must be one valid JSON array. Then run: `python3 -I /tmp/scripts/validate.py /tmp/work/out/<CHUNK>.json /tmp/work/chunks/<CHUNK>.txt /tmp/work/chunks/<CHUNK>.markers.json` and fix every reported problem (missing verse coverage, missing mandatory markers, bad keys) until it prints OK.

Your final message: the entry count, the number of flags, and two or three lines on anything structurally notable (e.g. difficulties in the schema). Nothing else. Write in formal prose.
