# Brief: background notes on culture and language

Begin this work item with prayer, in the manner Scripture prescribes and with due reverence to the Lord, and end it the same way.

## Purpose
The purpose of the whole project is to understand what the text of Scripture means to say in its own terms. Outside sources (archaeology, inscriptions, the literature and law of neighbouring peoples, later writers) serve only to aid understanding of the culture, period, language and society of the people who spoke and first heard the text, so that it is clear what the text means to say. They never test, confirm, prove, disprove or correct the text, and they never lend it authority.

## Your task
Your batch file `batches/<BATCH>.json` holds about 155 background notes. Each item gives the passage (reference, summary and full English text) and one background note recorded on it: `source`, `note`, `similar`, `differs`, `the_text_itself`. Read each item in full, the passage first and then the note, and decide one action:

- `keep`: the note already gives only background that helps show what the text means to say, and contains no verdict on the text. Return its fields unchanged.
- `reword`: the note contains useful background but also a verdict, or presents the source as testing the text. Rewrite it so that it gives only the cultural, linguistic, literary or historical background that helps show what the passage means to say. Remove every verdict of confirmation, corroboration, contradiction, complication, silence, accuracy, plausibility, reliability or proof, and every phrase that weighs the text against the source (for example "is therefore silent on", "corroborates", "is not attested", "consistent with the text", "not corroboration of it"). State plainly what the source shows of the world of the text and, where it helps, how the passage's wording or custom is to be understood in that light.
- `withdraw`: the note offers nothing that aids understanding of what the text means to say (for example, it only reports whether an event is attested). Do not fill it for its own sake.

Rules:
- Add no fact that the existing note does not already state. Do not use the web. Do not change the source or its links (they are kept by the build).
- For comparisons with the literature or religion of neighbouring peoples, keep similarity and difference factual, keep any polemic that the text itself makes (field `the_text_itself`), and never identify one deity with another.
- Give no interpretive steer of your own: describe the background, do not argue a reading of the passage beyond what the background makes plain.
- Formal research prose, plain and direct. Capitalize "Scripture". Keep notes concise: usually one to three sentences.
- `similar`, `differs`, `the_text_itself` follow the same rules; return "" where a field is empty or should be removed.

## Output
Write `out/<BATCH>.json`: a JSON list with one object per input item, in the same order:
`{"pid": ..., "idx": ..., "action": "keep"|"reword"|"withdraw", "note": "...", "similar": "...", "differs": "...", "the_text_itself": "...", "reason": "one short sentence"}`
For `withdraw`, give the fields as "" and state the reason. Then run
`python3 -I /mnt/project-files/matrix/background/validate.py <BATCH>`
and fix every problem until it prints OK. Your final message: counts of keep, reword and withdraw, and at most three lines on anything notable.
