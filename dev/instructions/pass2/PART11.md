# Part 11. Records and tools

## Tools

A helper script locates text and data for you. It makes no judgement. Run it as `python3 {P}/prep/tools/p2.py <command>`:

- `entries {BOOK}`: the Pass 1 passage ids of your book, with their verse ranges.
- `entry <PassageId>`: the full Pass 1 entry of any passage. The field `meta` holds the notes shown as "Background: culture and language". The field `inbound` holds the links other passages make to this one.
- `text <Book> <c.v>-<c.v>` and `passage <PassageId>`: the frozen original text of any book. Use these to read the far end of every relation.
- `english <Book> <c.v>-<c.v>`: the English shown in the matrix.
- `words <Book> <c.v>`: the word index for a verse (form, lemma identifier, grammar).
- `lemma <LemmaId> [Book]`: every verse containing a dictionary form, across all books or in one. Hebrew lemma identifiers are the Open Scriptures numbers (for example `1254`, `1254a`); Greek identifiers are dictionary forms.
- `quote <Book> <c.v> "<words>"`: checks that words stand in that verse of the frozen edition. Run it for every quotation you record.
- `candidates {BOOK}`: the script-generated candidate links (shared rare words, parallel accounts), the verses with citation formulas, and the runs of words shared with Swete's Greek Old Testament. Each candidate only points to a place worth reading.
- `judgements <PassageId>`: the relation judgements other analysts have recorded about a passage. Run it only after you have written your own judgement of that relation.
- `inbox {BOOK}`: open notes that other analysts have addressed to passages of your book. Check it when you begin step 5 and again before you finish.

Swete's Greek Old Testament, the comparison witness, is in `{P}/prep/swete/` (one word per line, Swete numbering; source github.com/nathans/lxx-swete@26bad3eb42bba98471d154c954e36a6f30a0279d).

The authorship and audience record of your book is `/mnt/project-files/matrix/books-research/{BOOK}.json`. Read it only after step 1. For the working set of English translations, fetch the passage from Bible Gateway (for example `https://www.biblegateway.com/passage/?search=<reference>&version=NASB`), once for each unit, and only where the reading is uncertain or the witnesses differ.

Never change anything under `{P}/base/`, `{P}/prep/` or another book's folder.

## Records

Write every record in your folder, `{P}/work/{BOOK}/`, as you go, so that nothing is lost if your session is interrupted. JSON Lines files hold one JSON object per line. Quote original wording in the original script. Every date is the current date in ISO form.

1. `notes.md`. Begins with the sentence or two stating what you prayed for at the start of the book, and ends with the same for the close. Holds your step 1 reading notes, under the headings of step 1; your list of the book's relations to other texts, written before you open the matrix; and what the authorship record changed in your understanding.
2. `units.json`. Written at the end of step 1 and revised only with a reason. Holds `passages`: the passage boundaries you decided, in order, each `{"range":"c.v-c.v","point":"<one sentence>","boundaryWording":"<quoted words where the author moves on>","pass1":["<Pass 1 ids it covers>"],"change":"unchanged|split|join|split+join","reason":""}`; `sections`: each `{"id":"{BOOK}.S<n>","range":"c.v-c.v","parent":"<section id or null>","boundaryWording":"","speakers":"","intent":{...},"relations":[...]}`; and `structures`: each `{"kind":"refrain|inclusio|chiasm|parallel panels|other","passages":[...],"points":[{"ref":"","wording":""}],"status":"finding|observation"}`.
3. `review.jsonl`. One line per Pass 1 passage, written during steps 2 to 4: `{"id":"","reading":"<your independent reading>","differences":[{"field":"","note":""}],"relations":[{"other":"<PassageId>","direction":"cites|cited by|parallel","read":"<what you read at the far end>","judgement":"<relation visible in the wording, and its kind, or none>","quotes":{"here":"","there":""},"matrix":"agrees|disagrees|missed|asserted wrongly","note":""}],"openNotes":[{"n":1,"note":"","status":"open"}]}`. Change no entry during the review.
4. `entries.jsonl`. One line per final passage, written in step 5 in order, each entry complete before the next. Record only what changes and what is new, never a copy of unchanged fields:
   - `id` (a Pass 1 id; for a new passage from a split or join, `{BOOK}.c.v` of its first verse plus a new letter), `range`, `from` (the Pass 1 ids it replaces);
   - `reconciliation`: for every Pass 1 field, `{"<field>":{"outcome":"confirmed|corrected|supplemented|withdrawn","reason":""}}`;
   - `changes`: `[{"field":"<Pass 1 field name>","value":<the new value, in the Pass 1 format of that field>,"reason":""}]`;
   - `openNotesResolved`: `[{"n":1,"outcome":"","reason":""}]`;
   - `verification`: `[{"item":"link <to id> | term <lemma>","date":"","method":"","result":"pass|corrected|withdrawn","note":""}]`;
   - `newLinks`: `[{"to":"<PassageId>","type":"quotation|allusion|repetition|callback|back-reference|parallel account|structural","foundBy":"shared words|citation formula|Septuagint run|parallel account|recursion|reading","quotes":{"here":"","there":""},"argument":"","status":"finding|observation"}]` and `withdrawnLinks`: `[{"to":"","reason":""}]`;
   - `termLog`: `[{"form":"","lemma":"<lemma id>","root":"","grammar":"","gloss":"","why":"","sense":"","basis":"","certainty":"high|medium|low","phrase":false}]`;
   - `intent`: `{"withinPassage":{"statement":"","basis":"stated|witnessed|inferred","evidence":""},"towardFirstAudience":{...},"withinWhole":{...}}`;
   - `background`: the reworded `meta` notes, `[{"key":"<meta key>","note":"<new wording>","reason":""}]`, or `[]` if none needed rewording;
   - `uncertainty`: `[{"doubt":"","investigated":"","outcome":"resolved|open"}]`, including each Pass 1 flag;
   - `ruleSetAside`: `[{"rule":"","why":"","instead":""}]`, normally empty;
   - `observations`: observations awaiting a second analyst;
   - `synopsis`: written in step 6 (add it to the line then, or in `synopses.json`).
5. `rejected.jsonl`: each rejected candidate, `{"from":"","to":"","source":"","reason":""}`.
6. `outbound-notes.jsonl`: each note your book cannot settle, addressed to the passage that can, `{"to":"<PassageId>","from":"<PassageId>","note":"","date":""}`.
7. `synopses.json`: `{"passages":{"<id>":""},"sections":{"<id>":""},"chapters":{"<c>":""},"book":"<one sentence>","bookInWhole":"<one sentence: the book as a part of the whole of Scripture>"}`.
8. `sources.jsonl`: every edition or outside source consulted beyond those named in this brief, `{"source":"","link":"","tier":"<tier name>","where":"","why":""}`.
9. `PROGRESS.json`: keep it current, `{"step":"1|2|3|4|5|6|done","lastPassage":"","date":""}`. If your folder already holds records when you begin, a previous session of this book was interrupted: read `PROGRESS.json`, your predecessor's `notes.md`, `units.json` and the records written so far, then continue from where they stop. You still read the whole book yourself before continuing.

When everything is written, set `PROGRESS.json` to `"done"` and reply with one short paragraph: the number of passages after splits and joins, links confirmed, corrected, withdrawn and added, observations awaiting a second analyst, open notes sent to other books, and anything the project director must decide.
