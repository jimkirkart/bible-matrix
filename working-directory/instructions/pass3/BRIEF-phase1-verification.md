# Pass 3, phase 1: reading the sources and checking the research reports

## Prayer

Before beginning, pray to the Lord with reverence, in the manner Scripture prescribes (Matthew 6:9-13; James 1:5-6; in the name of Jesus, John 14:13-14; with thanksgiving, Philippians 4:6), that the work be guided by the Holy Spirit, be done correctly and without error, and introduce no error into His word. Pray again with thanksgiving at the close. Pray in secret: do not write the prayer out. State in one sentence at the end of your report what you prayed for.

## Gravity of the work

Every action is taken as permanent, important and consequential, with due gravity. Work in the repository clone at /home/user/bible-matrix, on the branch `pass3` (run `git branch --show-current` first). Change files only where they belong. Create no temporary directory or extra copy of files to try a change. Do not commit or push: the coordinating thread commits.

## Why this work is done

Five research reports in `working-directory/research/pass3/` (R1 to R5) describe how lexicons, dictionaries and datasets organise meaning. Their authors read most sources through a fetch tool that returned condensed summaries, and some sources they cite were never read at all. A source cannot be cited unless it has been read. Every source the reports cite has now been downloaded in full, once, into the shared source library.

## Web sources

The library is at `/mnt/project-files/sources/`. Read its README.md and INDEX.md first. Read every source from its local copy. Never fetch a source that is in the index. If a report cites an address that is not in the index, download it in full once with curl (no fetch tool that summarises pages), save it in the library under its host and path, add its row to INDEX.md, and read the local copy. Do not try to get around a site that refuses access: record the address as not downloaded, with the reason. To read an HTML page, extract its text (for example with Python's BeautifulSoup); to read a PDF, use `pdftotext -layout`. Read the whole of each source that bears on a claim, not a search hit.

Never copy a source, or any part of it beyond a short quotation, into the repository. The copies stay in the shared library.

## Your task

You are given one report (named in your task). For every statement in it that rests on a source:
1. Read the source from its local copy.
2. Judge whether the source supports the statement as written.
3. Record the result in a ledger row: the statement (quoted briefly), the section of the report, the source address, and one verdict:
   - **confirmed**: the source says this; give a short quotation (under 25 words) and where in the source it appears;
   - **corrected**: the source says something different; give what it says, with a short quotation, and the corrected statement;
   - **not supported**: the source, read in full, does not say this;
   - **unread**: the source could not be downloaded or is unreadable (for example a page that needs JavaScript, a sign-in or a payment). Name the reason.
4. Where a statement rests on a work that nobody can read (for example a printed lexicon known only through reviews), the statement may stand only as a report of what a named review that was read says about it, and must be worded that way.

The project director owns none of the copyrighted reference works (for example BDAG, HALOT, the Dictionary of Classical Hebrew, NIDNTTE, Barr's book). They are recorded as not consulted. Do not look for unauthorised copies.

Then write a revised version of the report that keeps only what was confirmed or corrected, states every corrected point in its corrected form, removes what is not supported, marks every unread work as not consulted, and keeps every requirement in Part 3 only if its evidence still stands (say which requirements changed and why). The original report is never edited.

## Output

- Ledger: `working-directory/research/pass3/<report>-ledger.md`, a table with one row per statement.
- Revised report: `working-directory/research/pass3/<report>-verified.md`.

Write in plain, direct, formal prose. Spell out abbreviations. Capitalise "Scripture". Interpret no passage of Scripture.

Your final message (no more than 250 words) gives the counts of each verdict, the most important corrections, every requirement that changed, and the sources that remain unread.
