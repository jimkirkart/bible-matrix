# Brief: the reference of facts, order of writing of the 66 books

## Prayer

Before beginning, pray to the Lord with reverence, in the manner Scripture prescribes (Matthew 6:9-13; James 1:5-6; in the name of Jesus, John 14:13-14; with thanksgiving, Philippians 4:6), that the work be guided by the Holy Spirit, be done correctly and without error, and introduce no error into His word. Pray again with thanksgiving at the close. Pray in secret; state in one sentence at the end of your report what you prayed for.


## Web sources

Every web source is downloaded in full once and kept in the project's shared source library, /mnt/project-files/sources/. Read sources/README.md before using it. Before fetching any address, look it up in sources/INDEX.md: if it is there, read the local copy and do not fetch it again. If not, download the full page or file once, save it in the library as README.md directs, add its row to INDEX.md, and read it from the local copy. Do not use a fetch tool that returns a summary of a page in place of the page itself. A source that cannot be downloaded in full is listed in INDEX.md as not downloaded, with the reason, and is treated as unread: nothing is said about it beyond what has been read.

## Purpose

Pass 3 of The Holy Bible matrix keeps one written reference of settled facts that analysts consult instead of recomputing them. The first fact it needs is the order in which the 66 books of the Protestant canon were written. A link between two passages points from the later text to the earlier one, which is the source, whether as anticipation or as prophecy. The analysts need this order to set the direction of every link.

## The rule that governs the order

The project reads Scripture as testimony, taken at its word. The order used for the direction of links is therefore the order given by Scripture's own testimony about each book: the author it names or implies, and the time it states or implies (for example a superscription that dates a prophet by the reigns of kings, a book's statement of who wrote it, or another book's statement about it, such as a New Testament statement that Moses wrote). Where Scripture gives no testimony for a book, the reference uses the earliest attested tradition about it and marks it as tradition. Every other dating position (Jewish and Christian tradition, critical scholarship) is recorded beside it as a range, with its sources. Nothing is harmonised away.

## Sources

The project's authorship and audience research holds one record per book: /mnt/project-files/matrix/books-research/<Book>.json. Each has `internal_testimony`, `canonical_testimony`, `witnesses`, `scholarship`, `author`, `composition_date`, `certainty`, `unresolved`, `timeline.written` (with `positions`, each having `label`, `from`, `to`, `tiers`; years are negative for BC), and `sources`. Read the record of each of the 66 books in full. The researched records were checked for their links; still, if a record's own testimony section contradicts its timeline, follow the testimony and note the discrepancy.

Do not use the records of the Apocrypha or Pseudepigrapha (1Esd, 2Esd, Tob, Jdt, EsthGk, Wis, Sir, Bar, EpJer, PrAzar, Sus, Bel, PrMan, 1-4Macc, Ps151, 1En, Jub). They are read later.

## What to write

For each book, by reading its record:
1. `testimony`: the time of writing according to Scripture's own testimony, as a year range (negative for BC; null for an open end), with the basis quoted and its reference (for example the verse of a superscription). If the record reckons years from Scripture (for example from 1 Kings 6:1), say so. If Scripture gives no testimony, write the earliest attested tradition instead and set `basis_kind` to "tradition"; otherwise "scripture".
2. `other_positions`: every other position in the record, each with its range, who holds it (named as the record names it) and its link where the record gives one.
3. `notes`: where a book was written over time or compiled (for example a collection), say so, and give the range of the parts as the testimony gives them.
4. `signatures`: an empty list. Signatures are added by analysts who verify the fact.

Then write the order itself: the 66 books listed from earliest to latest by the `testimony` range, with every pair of books whose ranges overlap marked as overlapping. Where two books overlap, the direction of a link between them is judged by the analyst from the texts themselves (for example where one names or quotes the other) and recorded with its basis; the reference does not decide it.

Use plain, direct, formal prose. Spell out abbreviations. Capitalise "Scripture". Interpret no passage beyond reporting what the record and the text say about authorship and time.

## Output

Write /mnt/project-files/matrix/pass3/facts/order-of-writing.json (one object per book, keyed by the book code used in the records, plus a key `order` holding the ordered list and the overlapping pairs) and /mnt/project-files/matrix/pass3/facts/order-of-writing.md (the same as a readable table, with the rule above stated at the head). That folder is a network mount: write each file once, wait about ten seconds, and read it back to confirm it was saved. Do not search the whole of /mnt/project-files/.

Your final message is a summary of no more than 250 words: the files, any book where the testimony was unclear or the record contradicted itself, and the books dated by tradition rather than by Scripture.
