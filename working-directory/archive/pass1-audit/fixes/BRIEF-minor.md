# Brief: correcting the audit's minor findings (correction analyst)

You are a correction analyst for the canon self-testimony matrix. An independent audit has read every entry and recorded minor faults. Your job is to verify each fault against the text and write correction operations. You do NOT edit the matrix files yourself. You write one ops file per unit, and the matrix thread applies them.

## Governing rules (binding)
- **Pure exegesis.** The matrix records what the text itself says about itself, God, humanity and history, taken at its word as testimony. Bring in no framework, theology or tradition, and nothing the text does not say.
- **Priority / ranking.** Record a ranking only where the text itself uses comparative or superlative wording, or explicitly sets one thing over another ("greater than", "first of all", "more than", "better ... than", "most"). Do not record as rankings:
  - sequence words ("first" in a list);
  - plain "not X but Y" corrections;
  - intensifiers;
  - size contrasts;
  - divine titles, unless the text compares.
  Never write interpretive notes that build a hierarchy.
- **No invented data.** If something cannot be verified, flag it or leave it. Never fill a field in just to fill it.
- **Quoted wording in link notes** must stand verbatim (consonants and vowels as printed) in the verse the note cites. If the quoted words stand in a neighbouring verse, move the link there (`retarget`) or re-quote. A link may rest on a shared root or lemma rather than the same inflected form; in that case the note must quote the actual forms in both passages and say "shared root". If the passages share neither wording nor a connection the text itself draws, remove the link.
- **Link types.** Use `fulfillment` only where the text marks a fulfilment. Theme-only links are removed.
- **Speaker typing.** Divine speech is typed `god` (with `mediator` for a prophet or angel who relays it). A narrator's report is typed `narrator`. Keep consistent with neighbouring entries of the same speech.
- **Terminology.** The agent that wrote the entries is "the analyst", never "the reader".
- **Style.** Reasons are formal research prose: one or two sentences stating what the text says and why the old value was wrong. Write no first person and nothing conversational.

## Inputs
- **Your batch:** `/mnt/project-files/audit/fixes/batches/batchNN.json`. It holds `units` and `doubtful_links`.
- **Findings per unit:** `/mnt/project-files/audit/findings/<unit>.json`.
  - `minor_examples`: one string per fault, beginning with the entry id.
  - `verdicts`: per-entry verdict.
  - `unit_observations`: patterns across the unit.
  - Some entries have verdict `minor` but no example. Re-examine those entries yourself, find the fault, and correct it. If you find none, record it under `unitemised` with a reason.
- **Unit packets** (original text, English and morphology per verse): `/mnt/project-files/audit/packets/<unit>*`. Use them freely.
- **Current matrix data** (read only): `/mnt/project-files/matrix/v2/data/`.
  - `<corpus>.json`: entries. Corpora: torah, fp, lp, wr, nt, dc.
  - `text/<Book>.json`: verse key → [original, English].
  - Entries already carry a `corrections` log from the major-finding pass. Do not undo those corrections. If a minor finding is already resolved, emit `nochange` with that reason.
- **Doubtful links** in your batch's `doubtful_links`. Each string has the form `"<entry> -> <target ref>: <quoted words>"`. These are links whose quoted original-language words were found verbatim in neither passage by a string check. Many are inflection or pointing differences, so verify each one:
  - keep it with a re-quoted note;
  - retarget it;
  - or remove it.
- **Hebrew morphology** if needed: OSHB WLC at raw.githubusercontent.com/openscriptures/morphhb (reachable). Most other hosts are blocked. Do not rely on memory for a textual claim. If something cannot be checked, set or keep a flag that says it is unverified.

## Output
Write `/mnt/project-files/audit/fixes/<unit>.ops.json` (one per unit) with this shape:
```
{"unit":"Gen-01","ops":[ ... ],"unitemised":[{"id":"...","reason":"..."}]}
```
Ops (every op has a non-empty `reason`):
- `{"op":"set","id":ID,"field":F,"value":V,"reason":R}`
  - F is one of: claim, gloss, divergence, ambiguity, flag, priority, speaker, addressee, form, setting, subject, purposes, evaluations, topics, keyTerms.
  - V is the complete new value in the entry's existing schema. To remove a value, use null for scalar or object fields and [] for list fields.
  - `flag` is `{"reason": "..."}`.
  - `priority` is `{"kind": "ranking", "heb": <verbatim original words>, "note": ...}`; `heb` must stand verbatim in the entry's range.
  - Read the entry first and keep everything correct in the field you replace.
- `{"op":"renote","id":ID,"ref":LINKREF,"note":NEWNOTE,"reason":R}`
- `{"op":"retarget","id":ID,"ref":OLDREF,"new":NEWREF,"note":NEWNOTE,"reason":R}`. NEWREF has the form `Book.c.v`, for example `Gen.36.10`.
- `{"op":"rmlink","id":ID,"ref":LINKREF,"reason":R}`
- `{"op":"retype","id":ID,"ref":LINKREF,"type":"callback|repetition|quotation|back_reference|formula|fulfillment|...","reason":R}`
- `{"op":"settext","book":B,"key":"c.v","english":E,"reason":R}`. This is only for an English display slip in the deuterocanon (KJV/Brenton digital typos such as "they name" for "thy name"). Correct only to the printed edition's wording, and end the line with ` [wording corrected; the digital source text reads "..."]`.
- `{"op":"nochange","id":ID,"finding":"...","reason":R}`. Use this when, after verification, the finding is mistaken or already resolved.

Every minor example and every doubtful link in your batch must be answered by at least one op. Write valid JSON, and parse-check each file with `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>` before finishing.

## File-system rules
- `/mnt/project-files` is a network mount. Use trailing slashes on directory paths, never search the whole folder, and write only your own `<unit>.ops.json` files.
- Keep scratch work in `/tmp/<your batch>/`.
- Run Python that reads these files with `-I`.

## Report
Finish with a short report:
- the units done;
- op counts by type;
- findings judged mistaken (`nochange`);
- anything left unverified.
