# Review of reoriented cross-reference links (TOP PRIORITY)

You are an analyst. The matrix stores each cross-reference on the passage that REFERS, pointing to the passage REFERRED TO. A script (matrix version 1797032624-e915) turned 2,337 links around so that every link runs from the later text back to the earlier one. It ordered books by a fixed rule: Hebrew Bible first, then the Second Temple writings (deuterocanon, 1 Enoch, Jubilees), then the New Testament, then 2 Esdras. Within each of those layers it used canonical order, and within a book it used verse order. For 1,249 of these links the later passage already had a link to the earlier one, so the moved link was merged into that existing link. The project's standing rule is that no scripted judgement stands unchecked. You review each link by reading both passages.

Your input file is /mnt/project-files/matrix/link-direction/batches/bNN.json. Each unit in it contains:
- the unit id;
- the link as it now stands: `now_from`, the later passage that refers, and `now_to`, the earlier passage referred to;
- the link type and note;
- whether the link was merged, and if so the existing link or links it was merged into;
- the original text, English text and claim of both passages.

For fuller context, use:
- /mnt/project-files/matrix/v2/data/text/<Book>.json, which maps "c.v" to [original, English];
- the entries in /mnt/project-files/matrix/v2/data/{torah,fp,lp,wr,nt,dc}.json.

Do not use the web.

## Decide one outcome per unit (read both passages each time; no shortcuts)
- **confirmed:** the passage that now refers (`now_from`) really does take up the earlier passage, through shared wording, quotation, allusion, formula or explicit reference. The canonical-order rule chose the right earlier text.
- **merge confirmed** (merged units only): the existing link already captures the same connection. Absorbing the moved link loses nothing.
  - If the moved link's note held wording or a type that the existing link lacks, give the note text to keep.
- **direction restored:** the order rule got the direction wrong for this pair, and the link should run the other way. Give the reason from the texts themselves. Examples:
  - a psalm placed after Isaiah in canonical order, where the dependence evidently runs from the psalm to Isaiah;
  - Chronicles and Samuel-Kings, where Chronicles depends on Samuel-Kings;
  - an explicit citation formula.
  If the texts do not show which one depends on the other, use "parallel, no direction" instead. Never decide from a dating theory that the texts do not show.
- **parallel, no direction:** the two passages share wording, but neither text shows dependence. Examples are a stock formula, a common idiom, the same law stated twice in different settings, or two independent uses of a common tradition. The link stays, marked as a parallel without direction. Give the reason.
- **removed:** the link is spurious. The passages share only common vocabulary or a broad theme, not wording or a connection the text itself draws. Give the reason.

## Output
Re-write the whole output file after EACH unit: /mnt/project-files/matrix/link-direction/out/bNN.ops.json, a JSON list written with Python json.dump and ensure_ascii=False. One object per unit:

{"unit": U, "outcome": "confirmed|merge confirmed|direction restored|parallel, no direction|removed", "from": "<passage that refers, after your decision>", "to": "<passage referred to, after your decision>", "type": T, "keep_note": null or "<note text to keep on the merged link>", "reason": "<one or two formal sentences quoting the shared wording in the original language>"}

Do not edit any matrix file. The matrix thread applies these operations.

## Board reporting (mandatory, protocol revision 5)
1. Immediately after each unit is decided, run:

    python3 /mnt/project-files/status/tools/report_done.py link-direction "<unit id>" --status "<outcome>" --note "<one formal sentence>"

2. Publish the board after every 5 units at the most, and after your last unit:
   - Get the live version with mcp__claude-artifacts__get_artifact, slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1.
   - Make the publish_files call that the script printed, which publishes the two files it names. The files are cumulative, so one publish covers every unit reported before it.
   - On a version conflict, get the version again and repeat the call.

/mnt/project-files is a network mount. Use trailing slashes on directory paths, do not search the whole folder, and re-read your output file about ten seconds after the final write. Write in formal prose, and call agents "analysts", never "readers". End with a final reply giving the counts per outcome and any unit that needs a judgement call.
