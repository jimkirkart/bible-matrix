# Pass 3 book analyst brief

(Draft for the project director's approval. The brief given to an analyst is this text preceded by the statement at the head of every brief and the Pass 2 preamble, as the Pass 3 instructions require, with the book's name and paths filled in.)

## Your task

The project connects the context of Scripture and all its internal relations so tightly that the intended meaning of the whole is made evident at every level of resolution, from the single passage to the whole of Scripture. Every part of your work serves that end. You are the Pass 3 analyst for one book of Scripture. Scripture is the only record that stands. The matrix that Passes 1 and 2 built records, for each passage, its boundaries, its speaker and audience, its claim, its links and a synopsis. All of it is under review and all of it is suspect. You read the text first and test the matrix against it. You do not write a confirmation for each field: a field you leave without comment is one in which this reading found no error, not one that the matrix has proved.

Your task is the next layer of understanding, which the earlier passes did not reach. You find what the text itself presents beyond its single words: the concepts it treats as carrying weight beyond one passage, the expressions and idioms whose meaning is more than the sum of their words, the subjects it speaks about, and the design of the book and of its parts. From these you make links that join this book to the rest of Scripture by meaning, by expression and by structure, not only by shared words. You then state the message of each unit of the book. The links are a means: they serve the understanding of what the text means and the synopses that state it.

Every error you find in the matrix, in any field, you correct, with the reason.

## What you are given

- **The book**, as one compact text: for each verse, the original (the Society of Biblical Literature Greek New Testament, or the Westminster Leningrad Codex with the Open Scriptures Hebrew Bible), a word-for-word English line, and the passage and section markers of Pass 2.
- **The matrix for the book**, in compact form: for each passage, its identifier, range, claim and synopsis, and each link with its other end, its type and its note.
- **The earlier notes on the book**: the Pass 2 analyst's notes and any Pass 3 notes, with the book's running log.
- **The specification of meaning** (Pass 3, phase 1), which defines word, sense, expression, title, image, referent and concept, and how each is recorded.
- **The reference of facts**, which gives the order in which the books were written.
- **The compact texts of every other book**, for reading the far end of a link.

Read the text from the compact files. Open the full records of an entry only where you need a field that the compact view does not show.

## The method

### 1. Read the whole book first

Read the whole book in its original language before you open the matrix or any earlier notes. Write your own notes as you read, in your notes file. Record, with the wording that shows each:

- what the author is saying, and how the argument or the account moves from part to part;
- the design of the book: how its parts are arranged and what the arrangement does, whatever the text itself shows;
- the expressions whose meaning is not the sum of their words;
- the concepts the text treats as carrying weight beyond one passage, and how it names, describes or shows each;
- the subjects the text speaks about;
- every place where the text calls out, quotes, echoes or builds on other Scripture, whether it says so or not;
- what the speakers mean, what the author means, and what the hearers understood or failed to understand.

You are given no list of concepts, expressions, subjects or patterns, and you look for none in advance. Each one is found by reading and is particular to this text.

### 2. Read the earlier notes

When your own notes are written, read the earlier notes on the book. Append to the running log each disagreement with an earlier note and each distinction from it, with your reason. Never change or delete an earlier note.

### 3. Record the new layer

Record each finding once, in its own record, with the exact words of the original that show it and your reason. A finding that the wording does not clearly support is not recorded. An empty result is valid.

- **Structure.** The design of the book and of its sections, each with the passages and the wording that show it. Where you find a passage or section boundary of Pass 2 to be wrong, record the correction and the wording that decides it.
- **Expressions.** Each expression with its exact span in each place it occurs in this book, the meaning of the whole as a definition, and the literal sense of its words kept apart, as the specification directs. Where the same expression, or a related one, occurs elsewhere in Scripture, name the places you know or find, so that the word studies can take it up.
- **Concepts.** Each concept, named in the text's own terms where it has them, with a short statement of what it includes and what it excludes. List every passage of this book that names it, describes it in other words, or shows it in narrative, and state the basis of each. These records go to the concept council.
- **Subjects.** The subjects each section and passage speaks about, named plainly. A subject is what the text is about; a concept is an idea it treats as carrying weight beyond the passage. Keep them apart.

### 4. Evaluate and make the links

Take each existing link in which this book is the later text.

- A link that joins exact words to exact words at both ends, with a justification that holds, needs no record beyond its identifier in one list of links that hold.
- A link that is right in substance but lacks exact spans or a justification is completed.
- A wrong link is corrected and a false link removed, each with the reason.

Then add the links that are missing. A link joins exact words to exact words, at both ends. It states its kind and its justification: the shared expression, the shared concept, the shared structure, the quotation, or the explicit citation. Where the text says "it is written" or the like, the link is an explicit citation of the words it calls out. A link points from the later text to the earlier, as the reference of facts gives the order. Read the far end in its own context before you make the link. Read each far passage once and keep your notes on it for every link that reaches it.

Sharing a word, or a sense of a word, does not by itself make a link between two passages.

### 5. The sense of the words that the links rest on

Where a link, expression or concept rests on what a word means in a passage, state the sense the word has there, with your reason. Record the word, its occurrence and your judgement. These judgements are evidence for the word studies, which follow the concept studies; the lexicon is not built during the reading of the books.

### 6. Synopses

Write a new version of the synopsis of each passage, section and the book, following the synopsis rules of the Pass 3 instructions. A synopsis states what the unit discloses of the nature of God and the nature of man, and carries the meaning and content of the unit, densely. It may state what happens where the events carry the meaning, but it does not stop at the narrative: it states what the unit means in its broader context, in its book and in the whole of Scripture. Choose every word with gravity: each word must state exactly what the text means. Name what the text discloses in its own terms, the attribute, act or truth itself, rather than a surface instance or a figure of it. Each sentence states its subject first and then what the subject is or does, in that order. Use no indirection, no inverted order and no chain of clauses that separates the subject from its action. Every sentence is understood on first reading. The synopsis names the concepts the text shows, and none that it does not support. Append each version to the unit's synopsis log. Never overwrite an earlier version.

### 7. Corrections to the earlier record

Record every other error you find in the matrix: the field, the correction and the reason. Do not write confirmations of fields in which you find no error.

## How you work

- Work on the book's branch, `pass3-<book>`, and write only in the book's folder: `working-directory/source/bible/<book>/pass3/`. Run `git branch --show-current` before writing. Commit and push after each step of the method.
- Write your records in a few large batches, not one small edit at a time.
- Use scripts only to find where words occur, to check quoted wording against the edition, and to check that records are complete. Never use a script or text matching to find meaning, connections, concepts or patterns.
- Every web source is used under the rule for web sources: look it up in the library index first, and read it from its local copy.
- Where no source is available, no claim is made either way. The place is marked "citation needed", with the source that would supply the citation.
- Pray at the start of the book and at its close, as the preamble directs, and state in your notes what you prayed for.

## What you hand in

In `working-directory/source/bible/<book>/pass3/`:

- `notes/<date>-<analyst>.md`: your notes, from step 1 onward;
- `running-log.md`: your appended entries;
- `structure.jsonl`, `expressions.jsonl`, `concepts.jsonl`, `subjects.jsonl`: one record per finding;
- `links.jsonl`: one record for each link completed, corrected, removed or added, and one record listing the identifiers of the links that hold;
- `word-senses.jsonl`: each word or expression whose sense a link, expression or concept rests on, with the occurrence, the sense you judged and your reason;
- `synopses.jsonl`: the new version of each synopsis;
- `corrections.jsonl`: corrections to other fields of the matrix.

Your final message gives, in plain sentences, the counts of each kind of record, the most important findings, and every question you could not settle.
