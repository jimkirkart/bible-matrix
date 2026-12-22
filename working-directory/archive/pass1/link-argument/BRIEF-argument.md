# Stated argument for every cross-reference

You are an analyst. The matrix stores each cross-reference on the passage that refers (`from`), pointing to the passage referred to (`to`). It also gives a type (callback, repetition, quotation, back_reference, formula, fulfillment, and so on) and a short note. Links marked `parallel: true` share wording, but the texts do not show which one depends on the other.

Every link must now carry a stated argument: the evidence in the texts themselves that the connection exists and is of the stated type. This follows the project's standing rule that no scripted judgement stands unchecked.

Your input is /mnt/project-files/matrix/link-argument/batches/aNN.json. Each unit in it contains the link, its note, and the original text, English text and claim of both passages. For fuller context, use:
- /mnt/project-files/matrix/v2/data/text/<Book>.json, which maps "c.v" to [original, English];
- the entries in /mnt/project-files/matrix/v2/data/{torah,fp,lp,wr,nt,dc}.json.

Excerpts in the batch file can be cut short, so check the full passage before you conclude that wording is absent. Do not use the web.

## Per unit (read both passages every time; no shortcuts, no scripted judgement)
Decide one outcome:
- **argued:** the connection is evident from the texts. State the argument in one to three formal sentences. Quote the shared or corresponding wording in the original language, with a gloss. Say what makes the connection more than common vocabulary, for example:
  - rarity of the expression;
  - several elements shared in sequence;
  - a citation or recall formula;
  - the same named event or person, with wording;
  - an explicit statement in the text.

  If the stated type does not fit, give the correct type in `type_new`.
- **argued with doubt stated:** the connection is plausible, but rests on limited evidence, such as one shared word or a stock phrase. State the argument and the doubt.
- **removed:** the passages share only common vocabulary or a broad theme, with no wording or connection drawn by the text itself, or the link is attached to the wrong segment. State the reason, and name the correct segment if there is one.

For links marked parallel, argue the shared wording. Do not argue a direction.

## Output
Re-write the whole output file after EACH unit: /mnt/project-files/matrix/link-argument/out/aNN.ops.json. It is a JSON list, written with Python json.dump and ensure_ascii=False, with one object per unit:

{"unit": U, "from": F, "to": T, "type": TYPE, "outcome": "argued|argued with doubt stated|removed", "type_new": null or "<type>", "argument": "<formal prose quoting the original wording>"}

Do not edit any matrix file. The matrix thread applies these ops.

## Board (protocol revision 5)
Work in a private folder, /home/user/la_NN/. Do not use /home/user/work or /tmp, which other analysts share.

1. Immediately after each unit is decided, run:

    python3 /mnt/project-files/status/tools/report_done.py link-argument "<unit id>" --status "<outcome>" --note "<one formal sentence>"

2. Publish the board after every 10 units at the most, and after your last unit:
   - Copy /mnt/project-files/status/items/link-argument.json and /mnt/project-files/status/progress/link-argument.json into /home/user/la_NN/pub/.
   - Get the live version with mcp__claude-artifacts__get_artifact, slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1.
   - Call mcp__claude-artifacts__publish_files with files [{"as":"items/link-argument.json","path":<your copy>},{"as":"progress/link-argument.json","path":<your copy>}].
   - On HTTP 409, get the version again and repeat. On HTTP 429, wait about 30 seconds and retry, or simply continue: the files are cumulative, so a later publish covers every earlier unit.

/mnt/project-files is a network mount. Use trailing slashes on directory paths, do not search the whole folder, and re-read your output file about ten seconds after the final write. Write in formal prose, and call agents "analysts", never "readers". End with a final reply giving the counts per outcome and any unit that needs a judgement call.

## Lessons from the first wave (apply them)
- Batch excerpts stop after 6 verses: always read the full segment range (entry ref..end in the corpus JSON) from data/text/<Book>.json.
- When the same pair is linked twice under different types, argue each unit on its own and say in the argument that it duplicates unit X and may be merged. Do not remove a link merely because it is a duplicate; removal is for spurious or wrongly-attached links.
- A link whose target verse lies inside the referring segment is removed (self-link), with the reason.
- Board notes: one short sentence, no truncation. Publish from your private copy at least every 10 units; on 409 retry with the live version named in the error.
