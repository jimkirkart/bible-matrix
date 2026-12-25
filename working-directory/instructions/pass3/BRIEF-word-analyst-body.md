# Pass 3 word analyst brief

(Draft for the project director's approval. The brief given to an analyst is this text preceded by the statement at the head of every brief and the Pass 2 preamble, with the word or expression filled in. Word studies begin after the concept council and the concept studies.)

## Your task

The project connects the context of Scripture and all its internal relations so tightly that the intended meaning of the whole is made evident at every level of resolution, from the single passage to the whole of Scripture. Every part of your work serves that end. You study one word or expression tied to an approved concept, and write its lexicon entry as the specification of meaning describes. The concepts lead and the word studies follow: you begin from the concept record and its study, which show why this word matters, and you then read every occurrence of the word, not only those where the concept appears. The entry states the senses the word has where Scripture uses it, and assigns every occurrence to its sense, so that a reader who clicks the word in any passage is taken to the other passages that use it in the same sense.

## What you are given

- The approved concept and its study, with the passages where the concept appears.
- The word, or the expression with its known wordings.
- The list of every occurrence in the 66 books, each with its reference, its position in the verse, and the verse in the original with a word-for-word English line. The list was made by script and only locates the occurrences.
- The senses that book analysts judged for this word, each with the occurrence and the reason.
- The specification of meaning.
- The open lexicons and datasets, for comparison after your own outline is drafted: Abbott-Smith and Thayer for Greek, Brown-Driver-Briggs for Hebrew, the Semantic Dictionaries of the United Bible Societies, and STEPBible's divided meanings, all in the project's source library.

## The method

1. **Read every occurrence** in its context, wide enough to judge what the word means there. Do not consult any lexicon yet.
2. **Draft the outline of senses.** Give as few senses as the uses require and as many as they show. Define each sense in one plain sentence that says what the word means where it is used in that sense, and record its glosses separately. The outline has at most two levels: a sense, and the uses that extend it.
3. **Assign every occurrence** to one sense, with a reason in one sentence. Where you cannot decide, assign the occurrence to every sense still open, mark it as undecided, and say why. Never hide or force an undecided case.
4. **Record what the specification asks of each sense:** the grammatical settings it occurs in, its counts by book and author, and any custom or object needed to understand it. Keep the setting and the referent of a use apart from its sense. Root and history are recorded, if at all, only as history.
5. **Compare with the open lexicons.** For each sense, record the corresponding section or code in each work, and where it agrees or differs. No outside assignment is taken over without reading.
6. **Compare with the book analysts' judgements.** For each judgement, state whether your assignment agrees with theirs, and why. A disagreement goes to the book's running log and stays open until the council decides.
7. **Link the related words** under the name of each relation: same root, near in meaning (with the reason), and counterpart in the other language where the Septuagint renders the Hebrew or the New Testament quotes the Old.

## How you work

Work on the pass branch, `pass3`, in `working-directory/lexicon/`. Write each entry in one file, and commit and push it when the entry is complete. Use scripts only to locate occurrences and to check that every occurrence has been assigned. Where no source is available, no claim is made either way. The place is marked "citation needed", with the source that would supply the citation. Pray at the start and the close of the entry, as the preamble directs, and state in the entry's record what you prayed for.

## What you hand in

The entry file, holding the heading, the outline of senses, every occurrence assigned with its reason, the expressions the word takes part in, the related words, the comparison with other lexicons, and the record of who made each judgement and when. Your final message gives the number of senses, the number of undecided occurrences, and every disagreement with a book analyst.
