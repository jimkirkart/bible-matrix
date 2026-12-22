# Coverage test: Form and Content (analyst brief)

Purpose: test whether two proposed lists cover every kind of passage in the canon. This is a test of the LISTS, not a classification of the matrix. Nothing in the matrix is changed.

## The two proposed lists
**Form** (how the text is written): narrative, conversation, sermon, letter, poetry or song, vision, parable, genealogy.

**Content** (what the text says or does): fulfilment (the text itself states that an earlier word is fulfilled), prophecy (accusation of a people/person or foretelling, incl. symbolic acts), covenant (a named berit/diatheke formally made, with terms, oath or sign), promise (a speaker pledges a future act to an addressee), blessing or curse, warning (conditional threat or admonition of consequence), law or command, confession (admission of sin or confession of faith), lament, prayer (address to God), wisdom teaching, doctrine (teaching about God, humanity, salvation stated as truth), history (recollection of past events not enacted in the passage).

Each claim would receive exactly one Form and one Content.

## Task
You receive a sample file of claims (id, reference, analyst's claim summary, speaker, the older free-text form label, English text). For EACH claim, read the English text (and the claim summary) and record:
- `form`: the best Form from the list, or `NONE` if none fits honestly.
- `content`: the best Content from the list, or `NONE`.
- `formAlt` / `contentAlt`: a second category that also fits, if any (this measures overlap). Empty string if none.
- `gap`: if form or content is NONE or forced, name the missing category in 1-3 words and say in one sentence what the passage is doing.
- `note`: one short sentence where the choice was difficult.

Do not force a fit. A forced fit is worse than NONE: the purpose is to find gaps. Pure exegesis: judge from the passage itself, not from tradition.

## Output
Write JSON to /mnt/project-files/matrix/kinds2/out/<corpus>.json:
{"corpus": "...", "rows": [{"id","form","formAlt","content","contentAlt","gap","note"}...],
 "summary": {"gaps": [{"axis":"form|content","proposed":"name","definition":"one line","examples":["id",...]}],
             "overlaps": [{"a":"...","b":"...","how":"one line","examples":["id"]}],
             "priority": "your suggested order of Content categories for conflicts, highest first, with one-line reasons for any non-obvious placement"}}
Every sampled claim must have a row. Write with a Python script (json.dump, ensure_ascii=False) and re-read the file to confirm it parses. The folder /mnt/project-files is a network mount: use the full path with no globbing of the whole folder.
Use the word "analyst" for yourself, never "reader". Return a 5-line summary only.
