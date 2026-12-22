# Brief: re-reading of passages repaired in the source-defect work

You are an analyst for the self-testimony matrix (a verse-by-verse database of what the biblical text says about itself). The source texts of some deuterocanonical and 1 Enoch passages were repaired (missing verses restored, misprints corrected, verse labels changed). The passages listed below were analysed BEFORE the repair, so each must be read again in full against its current text. In addition, Bel 37-42 (restored from Brenton's Septuagint) has never been analysed and needs new passages.

Terminology: you are an "analyst". Never use the word "reader" for yourself. Write formal research prose; no conversational phrasing.

## Inputs (read-only; do not modify)
- Passages: /mnt/project-files/matrix/v2/data/dc.json (key `entries`; each entry has id, ref, end, heb, gloss, claim, speaker, addressee, evaluations, subject, topics, keyTerms, form, setting, purposes, priority, links, divergence, flag, kind, corrections ...).
- Text: /mnt/project-files/matrix/v2/data/text/<Book>.json maps "c.v" -> [original, English]. For 1En the English is in slot 0 (no original held). A passage covers the keys from `ref` to `end` in the file's key order.
- Your passages: /mnt/project-files/matrix/reread/batch.json (22 ids), plus Bel 1.37-1.42.

## Task, passage by passage (no sampling, no scripted judgements)
For each listed passage:
1. Read the full original and the full English of every verse from ref to end, and the neighbouring passages.
2. Check every field against that text: `heb` (abbreviated original excerpt, verbatim words of the current original, ellipses "…" allowed), `gloss` (word-for-word literal translation of exactly that excerpt), `claim` (plain summary of what the passage says, attributed to its speaker, covering the whole range), `speaker`, `addressee`, `keyTerms`, `topics`, `purposes`, `priority`, `kind` (keep its structure: form from the approved list narrative, conversation, sermon, letter, poetry or song, vision, parable, genealogy, law, superscription, or null where none fits; content from fulfilment, prophecy, covenant, promise, blessing or curse, warning, law or command, confession, lament, petition, prayer, wisdom teaching, doctrine, history, or null), `flag`.
3. If the passage's `flag` concerns the now-repaired gap or misprint, either clear it (set to null) or restate it if a genuine uncertainty remains.
4. If the `ref` or `end` no longer matches the passage's content (e.g. a verse key was renamed), say so and propose the corrected value.
5. Record a revision only where the field is actually wrong or incomplete; otherwise record the passage as confirmed unchanged.

For Bel 1.37-1.42: segment into passages by the text's own units (speech turns, scene changes), using the same schema and style as the existing Bel passages (see Bel.1.33a as model). ids are "<ref>a" (e.g. "Bel.1.37a"). Also consider whether Bel.1.33a's `end` should stay at 1.36. Cross-references (`links`) only where the text explicitly recalls another passage (e.g. Daniel 6); give `ref`, `type`, `note`, `to` (list of target passage ids that exist in the corpus files under /mnt/project-files/matrix/v2/data/).

## Output
Write ONE JSON file: /mnt/project-files/matrix/reread/out.json
{
 "revisions": [ {"id": "...", "status": "revised" | "confirmed unchanged",
                 "changes": {"<field>": <new value>, ...},
                 "reasons": {"<field>": "one formal sentence why"} } ],
 "new": [ { full passage object as in dc.json, without inbound/corrections } ]
}
Use only fields that exist in the schema. Validate the file with python3 -m json.tool before finishing.

## Scratch
Use a private scratch folder (mktemp -d -p /home/user). Never write into /home/user/build, /mnt/project-files/matrix/v2 or any shared folder other than the output file above.

## Board reporting (protocol rev 5)
After finishing each passage, run:
  python3 /mnt/project-files/status/tools/report_done.py reread <id> --status "revised|confirmed unchanged" --note "one formal sentence"
For Bel 37-42 use the unit id "Bel.1.37-42" with --status added. The script prints a publish_files call; copy the printed files into your private scratch folder first, call mcp__claude-artifacts__get_artifact on slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1 for base_version, and publish from the copies. If the publish fails with a version conflict, get_artifact again and retry once; then carry on. Publishing at most every 5 passages is acceptable (report each, publish the latest files).

## Final reply
Return a short summary: counts revised / confirmed unchanged / new passages, and any uncertainty you could not resolve.
