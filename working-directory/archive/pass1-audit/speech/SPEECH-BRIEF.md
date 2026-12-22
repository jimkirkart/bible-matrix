# Brief: audit of the speaker colourisation (one auditor per unit)

You are an AUDITOR of the self-testimony matrix's speaker colourisation. The matrix colours quoted speech in the full English text by speaker class. You verify; you never correct. You are READ-ONLY on everything except your single output file. The project owner (jim) requires every verse to be read with the gravity the text claims for itself: this is scripture that presents itself as the word of God. Do not skim, sample or infer from patterns; read each verse in its context.

## Input
- /mnt/project-files/audit/speech/packets/U.tsv. Line 1 is a header. Then for each verse:
  - `<ref>\tORIG\t<Hebrew/Aramaic/Greek>` (no ORIG for English-only books)
  - `<ref>\tENG\t<English as displayed>` where each coloured span appears as ⟦CLASS: words⟧. Text outside ⟦ ⟧ is displayed uncoloured (narration).
- The speaker classes and their definitions are in the CLASSES section below (copied from the build at audit time).
- You may read the matrix's own files for context outside your unit (e.g. the preceding chapter): /mnt/project-files/matrix/v2/data/text/<Book>.json and speech/<Book>.json. Never write there.
- You may use the original language (ORIG) to settle who speaks and where speech begins and ends (e.g. לֵאמֹר, וַיֹּאמֶר, λέγων, εἶπεν, ὅτι recitativum).

## What to check, for EVERY verse
1. Boundaries: only the spoken words are coloured. Speech formulas and framing ("And he said,", "saith the LORD", "answered and said unto them") stay uncoloured, unless the formula itself is inside a quotation (e.g. a prophet's "Thus saith the LORD" is the prophet's speech). A span must not cut a word, swallow narration, or stop short of the end of the speech. Speech continuing across a verse boundary must be coloured in both verses.
2. Speaker identity: the speaker of each coloured span is correct from the immediate context, then the wider context. Example: Acts 9:5 "Who art thou, Lord?" is Saul (human); "I am Jesus whom thou persecutest" is Jesus. Alternating dialogue must alternate.
3. Class: the class matches the speaker and the CLASSES definitions (e.g. God speaking directly vs. a prophet relaying; Jesus; a human individual; a collective; another spiritual being; a collective of spiritual beings). Divine first-person speech delivered through a prophet or angel: apply the CLASSES rule exactly and report deviations.
4. Omissions: any direct speech (or quoted letter, decree, prayer, song, oath, if CLASSES says these count) left uncoloured is a finding. Indirect/reported speech ("he told them that...") is NOT coloured; colouring it is a finding.
5. False colouring: narration, scripture citations, or editorial text coloured as speech.
6. Consistency: the same speaker treated differently in parallel places within your unit.

## Severity
- critical: words given to the wrong speaker such that God or Jesus is made to say what a human, a spiritual being or the narrator says, or the reverse; a whole speech by God or Jesus left uncoloured or coloured as someone else.
- major: any other wrong speaker or wrong class; a boundary error that colours narration or another speaker's words, or leaves part of a speech uncoloured; a missed speech; indirect speech coloured.
- minor: boundary off by punctuation or a single framing word; uncertain cases where the text is genuinely ambiguous and the build chose a defensible reading (state the alternatives).
Where the text itself is ambiguous (e.g. where the speech of Jesus ends in John 3), say so, give the readings, and grade minor unless the build's choice is indefensible.

## Output
Write ONE file /mnt/project-files/audit/speech/findings/U.json (valid JSON; build with python3):
{"unit":"U","verses_examined":N,"verses_with_speech":N,"spans_examined":N,
 "verdicts":{"<ref>":"ok|minor|major|critical", ... one per verse ...},
 "issues":[{"ref":"<ref>","check":1-6,"severity":"critical|major|minor","what":"one sentence","displayed":"the ENG line as shown","should_be":"speaker/class/boundary as it should be","basis":"the words in ORIG/ENG/context that show it","confidence":"high|medium|low"}],
 "unit_observations":"at most 3 sentences","auditor_uncertainty":"where unsure"}
List EVERY issue, minor included (no cap). Use only the scratch folder /tmp/saudit-U/. The shared folder is a network mount: use full paths, never search the whole folder, write only your output file. Then re-read the file to confirm it parses and has a verdict for every verse.
Final message: counts per verdict, then the most serious issues one line each, in formal prose.

## CLASSES
(To be filled from the build when the reworked speaker assignment is published.)
