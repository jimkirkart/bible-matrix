# English display slips referred by the audit

You are an analyst. Your input is /mnt/project-files/audit/fixes/slips/batchN.json. Each unit is a finding that auditors referred onward because it concerns the English display text of the matrix, which correction operations at the time did not cover. Typical cases: "an cry" for "and cry" (Ps 77:2), a missing space, "l" for "I", a dropped "of", a merged or misplaced verse, a capitalised pronoun.

## Materials (local only; do NOT use WebFetch or WebSearch)
- Matrix text per book: /mnt/project-files/matrix/v2/data/text/<Book>.json, mapping "c.v" to [original, English]. OT references in the matrix are in Masoretic numbering.
- Source files: /mnt/project-files/matrix/src/jps.tsv (eBible JPS 1917, "GEN 1:1<TAB>text", English numbering), eng-engwebu.txt, brenton_eng-eng_Brenton.txt, lxxup.tsv, grc-grcbrent.txt. NT English is the ASV; KJV Apocrypha and Updated Brenton serve the deuterocanon (see /mnt/project-files/matrix/tooling/textfix/README* if present).
- The entry and its finding: the matrix data files /mnt/project-files/matrix/v2/data/<corpus>.json (torah, fp, lp, wr, nt, dc).

## Task, per unit (every unit is read; no scripted judgement)
1. Read the English line, the original-language line and the finding. Decide which of these applies:
   - corrected: an evident typographic or digitisation slip (the printed edition cannot have read so: broken words, missing spaces, "l" for "I", a dropped function word the Hebrew/Greek and grammar require, words misplaced across verse lines). Give the corrected English. Correct only to what the printed edition evidently reads; change nothing else. End the line with ` [wording corrected; the digital source text reads "..."]`.
   - kept: printed edition's wording: the reading is plausibly the edition's own rendering or convention (for example JPS 1917 capitalisation of divine pronouns, "LORD" practice, archaic forms). State why.
   - left uncertain, reason stated: the printed page would be needed to decide. State what would settle it.
   - outside scope, reason stated: the unit is not an English display slip (for example a source-file numbering defect, or a defect of the original-language text); say where it belongs.
2. Write one operation per unit into your output file /mnt/project-files/audit/fixes/slips/out/batchN.ops.json (a JSON list; re-write the whole file after EACH unit with Python json.dump, ensure_ascii=False):
   - corrected: {"unit": U, "op": "settext", "book": B, "key": "c.v", "english": E, "reason": R}
   - others: {"unit": U, "op": "nochange", "id": ENTRY, "finding": F, "status": "<kept: printed edition's wording|left uncertain, reason stated|outside scope, reason stated>", "reason": R}
   The key is the matrix text key ("c.v" as in data/text/<Book>.json). Do NOT edit any matrix file.
3. Immediately after each unit, report it on the board:
       python3 /mnt/project-files/status/tools/report_done.py english-slips <U> --status "<corrected|kept: printed edition's wording|left uncertain, reason stated|outside scope, reason stated>" --note "<one formal sentence>"
   then make the single publish_files call the script prints (live version first via mcp__claude-artifacts__get_artifact, slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1; on a version conflict, get it again and repeat).

/mnt/project-files is a network mount: use trailing slashes on directories, do not search the whole folder, and re-read your output file about ten seconds after the final write. Write in formal prose; agents are "analysts", never "readers". Final reply: counts per status and any unit needing a judgement call.

Working files: keep scripts in a private folder /home/user/sl_<batch>/ (others share /home/user and /tmp). Publish the board from a private snapshot: copy /mnt/project-files/status/items/english-slips.json and progress/english-slips.json into your folder just before each publish_files call (as "items/english-slips.json" and "progress/english-slips.json"). Publish after every 5 units at most; on HTTP 429 wait and retry; the files are cumulative.
