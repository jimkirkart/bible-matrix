# The Holy Bible matrix

The Holy Bible matrix is a research database of the statements the biblical text makes about itself, about God, about humanity, about history and about reality. It covers 86 books: the 66 books of the Protestant canon, the Apocrypha, 1 Enoch and Jubilees. Each passage is read from the Hebrew, Aramaic or Greek text and records its speaker, literary form, purpose and priority statements, the cross-references the text itself makes, background notes, and the full original and English text. Books that Pass 2 has completed show their revised passages, sections and synopses at every level; every other book keeps its first reading, marked "Pass 1 (not yet revised)".

The folder `site/` is the complete website. Every page, script, font and data file is in it: the website fetches no Bible, matrix or link data from anywhere, and the only outside addresses are ordinary links to other translations and reference sites, and the form to which a reader's own report is sent.

## Opening and hosting

- **From disk:** open `site/index.html` in a current browser (Chrome, Edge, Firefox or Safari). No server is needed.
- **On GitHub Pages:** choose Settings > Pages > Source > GitHub Actions once. Every merge into `main` then deploys the website (see "Deployment and releases").

The site opens on the reading view.

| Page | Contents |
|---|---|
| `read.html` | Reading: all of Scripture, testament, collection, book, chapter, section and passage. The Read button switches synopses on (cards with summaries) or off (compact book and chapter lists); the chapter text is the same in both. Swiping or hovering a linked verse shows its cross-references. |
| `index.html` | The matrix: the full record of each passage, with search and filters |
| `graph.html` | Network graph of the cross-references: the whole canon as a ring, and each book, chapter, section and passage with what it cites and what cites it |
| `formulas.html` | Quotations, formula citations and fulfilments recorded by the analysts |
| `words.html`, `words2.html` | Glossaries of original-language terms |
| `kinds.html` | Glossary of passage forms and contents |
| `idioms.html` | Appendix of idioms |

## Working rules

**Every action that any agent takes is permanent, important and impactful, and is taken with due gravity. A change is made on a branch, in the files where it belongs. No agent creates an extra directory or a copy of the website to try or preview a change.** This rule governs all the rules below.

Working in a clone of the repository, as the cloud analysts do, is the established workflow: the work is committed on its branch there and pushed to GitHub.

**A preview is only ever a link.** Every `site/<change>` branch that is pushed to GitHub is published at `https://jimkirkart.github.io/bible-matrix/preview/<change>/`, and the project director is given that link and nothing else. A preview is never a copy, an extra folder or a separate page, and it never requires a change to a folder on the laptop. See [Previews](#previews).

## Repository layout

The table lists every item that may exist at the top level. Anything else there is a mistake and is removed by whoever finds it. A new top-level item is added only together with its row in this table.

| Item | Purpose |
|---|---|
| `site/` | The published website, and nothing else |
| `working-directory/` | The log of all work: the analysts' notes for every book, sources, research, instructions and archive. It is visible in the repository but never appears in the website. Its [README](working-directory/README.md) states where each kind of note is written. |
| `tools/` | The scripts that rebuild `site/data/` |
| `integrations/` | Services outside the website that work with it. `report-relay/` holds the Google script that turns reader reports into GitHub issues, with its [setup instructions](integrations/report-relay/README.md). |
| `README.md` | This document |
| `.github/workflows/` | The workflows that publish the website, its previews and its releases |
| `.git` | Git's own records; never edited by hand |

Within `site/`:

| Item | Purpose |
|---|---|
| `site/*.html` | The pages, described under "Opening and hosting". A page holds its text and structure only. |
| `site/assets/css/` | The styles: `fonts.css` for every page, and one file named after each page. `words.css` serves both glossaries of terms. |
| `site/assets/js/` | The scripts, described under "How it is built" |
| `site/assets/fonts/` | The font files |
| `site/data/` | The Bible, matrix and link data |

All work in the repository is permanent work, committed on its branch. By-products such as test downloads and build output never enter either laptop folder; agents keep them in the operating system's temporary directory, outside the repository. An agent never asks the project director whether to delete something that an agent created.

## Branches

`main` holds the current published version. No work is done directly on it. There are three kinds of branch:

| Branch | Made from | Used for | Merged into |
|---|---|---|---|
| `pass3` (one per pass) | `main` | The whole pass. Material that concerns the pass as a whole (instructions, specification, facts) is committed here directly. | `main`, when the pass is complete |
| `pass3-john` (one per book in a pass) | `pass3` | The work on one book. The analyst writes only in that book's folder under `working-directory/source/`. | `pass3`, when the book is done |
| `site/<change>`, such as `site/graph-phone-size` | `main` | One requested change to the website, made in `holy-bible-matrix-site` | `main`, when the change is accepted |

GitHub holds only `main`, the content branches (the passes and their books) and the `site/` branches of current work:

- **A `site/` branch is deleted immediately after it is merged into `main`, and its preview is removed with it.** The publishing workflow deletes it on GitHub; the local copy is deleted with `git branch -d site/<change>`.
- **Content branches are never deleted.** Every pass branch and every book branch remains on GitHub after it is merged, as the history of the work.
- **No branch named `claude/…` may exist on GitHub.** Work that has been pushed under such a name is moved at once to a branch with its proper name, and the `claude/…` branch is deleted.

After a pass is merged, the next pass gets a new branch made from `main`. The names use a hyphen (`pass3-john`) because Git cannot hold both a branch `pass3` and a branch `pass3/john`.

### Two working folders

The laptop holds two working folders and no others. Both belong to this one repository.

| Folder | Used for | Branch checked out |
|---|---|---|
| `holy-bible-matrix-site` | Website features: changes to the pages and scripts | One `site/<change>` branch at a time |
| `holy-bible-matrix-content` | Text and content: the work of a pass and the notes in `working-directory/`; the analysts' finished work is pulled here | The pass branch, such as `pass3` |

Never create another folder, worktree or copy of the website, inside these folders or beside them, for a preview, a test or any other purpose. A new change is a new branch, not a new folder.

**Website features.** Each change starts in `holy-bible-matrix-site`, after the previous change has been committed:

```
git switch -c site/<change> main
```

Commit the change and run `git push -u origin site/<change>`; the push publishes its preview. Only one website change can be checked out at a time, so a second one waits until the first has been committed.

**Text and content.** `holy-bible-matrix-content` is a Git worktree: a second folder attached to the same repository, with its own branch checked out. It is created once, from `holy-bible-matrix-site`, while no pass branch is checked out there:

```
git worktree add ../holy-bible-matrix-content pass3
```

Commit after every completed work item. A commit is backed up only once it has been pushed to GitHub.

### Where the analysts work

Analysts work in the cloud, each on a separate machine with its own partial copy of the repository. The copy holds only the analyst's book folder and the pass-wide material the analyst needs. Each analyst pushes to the branch of its book, so the work reaches GitHub without passing through any other copy. For example, the analyst of John starts with:

```
git clone --filter=blob:none --no-checkout --branch pass3 https://github.com/jimkirkart/bible-matrix.git
cd bible-matrix
git sparse-checkout init --cone
git sparse-checkout set working-directory/source/bible/john working-directory/instructions working-directory/facts working-directory/research
git switch -c pass3-john pass3
```

If the book's branch already exists on GitHub, the last line is `git switch pass3-john`. `git sparse-checkout add <folder>` brings in any further folder that the work requires, such as another book. After every completed work item the analyst commits and runs `git push -u origin pass3-john`.

The laptop's `holy-bible-matrix-content` folder, which has the pass branch checked out, receives the merged work by `git pull`.

## Deployment and releases

Each merge into `main` runs `.github/workflows/pages.yml`, which does three things:

- It deploys the website to GitHub Pages, at https://jimkirkart.github.io/bible-matrix/.
- It publishes a new numbered release (`v1`, `v2` and so on) with `holy-bible-matrix-site.zip`, a complete copy of the website that opens from disk without a server. Earlier releases are kept, so every version can be recovered.
- It deletes from GitHub every `site/` branch that this merge brought into `main`. Content branches are never deleted.

Neither the deployed website nor that zip contains `working-directory/`. Both are made from `site/` alone, so everything placed in `site/` is published and nothing outside it is.

### Previews

Each push to a `site/<change>` branch runs `.github/workflows/deploy.yml`, which publishes `main` at the website's address and every unmerged `site/` branch at `preview/<change>/` beneath it. The branch `site/graph-phone-size`, for example, appears at `https://jimkirkart.github.io/bible-matrix/preview/graph-phone-size/` within a few minutes of the push. A preview is removed when its branch is merged into `main` or deleted on GitHub.

- The name after `site/` uses only letters, digits, dots and hyphens.
- GitHub Pages holds at most 1 GB and each preview takes about 130 MB, so about five changes can be previewed at once. A branch that does not fit is left out, with a warning in the workflow's run, and `main` is always published.

## How it is built

The scripts are in `site/assets/js/`.

- `site.js` holds the shared toolbar (Back, Read, Graph, Matrix and the menu), the one Back history and the one unit identity that every view keeps; `links.js` draws the cross-references beside the text; `graph_p2.js` and `p2ui.js` add the Pass 2 fields to the graph and the matrix.
- `read.js`, `graph.js`, `index.js`, `words.js` and `words2.js` are the main scripts of the pages of the same name. `index-start.js` opens the reading view when no passage is named, and `graph-embed.js` adapts the graph when it is opened inside the reading view.
- Each data file is stored once, as `site/data/X.js`, which places the JSON text in `window.__D`. `offline.js` answers each page's request for `data/X.json` from that file and refuses any request to another site, except a reader's report to the address in `report-config.js`.
- `report.js` adds the right-click menu for reader reports on computers.
- The fonts (Source Serif 4, Source Sans 3, Frank Ruhl Libre, GFS Didot, Noto Serif, Noto Serif Hebrew; SIL Open Font License) are in `site/assets/fonts/`.

The `tools/` folder holds the scripts that produce the data, not the pages. When more books finish Pass 2, the data is rebuilt into a working folder of JSON files and then packed into `site/data/`:

```
python3 tools/pass2.py PASS1_BUILD PASS2_WORK BUILD      # merge Pass 2 records into the Pass 1 data
python3 tools/reader_data.py BUILD WORDS_DIR PASS2_WORK   # word index for the reading view
python3 tools/gloss.py BUILD STRONGS_DIR                  # dictionary glosses for the reading view
python3 tools/spk.py BUILD                                # speaker ribbons
python3 tools/anchors.py BUILD                            # verse anchors of each cross-reference
python3 tools/formulas.py BUILD                           # writes BUILD/formulas.html; copy it into site/
python3 tools/versions.py SOURCES site/data BUILD         # other English versions; only when a version is added or corrected
python3 tools/build.py BUILD                              # pack BUILD/data/*.json into site/data/*.js
```

## Texts and their sources

| Text | Source | Status |
|---|---|---|
| Hebrew and Aramaic Old Testament | Westminster Leningrad Codex, via the [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb) | CC BY 4.0 |
| Greek New Testament | [SBL Greek New Testament](https://sblgnt.com/), via [MorphGNT](https://github.com/morphgnt/sblgnt) | CC BY 4.0 (SBLGNT text), CC BY-SA (MorphGNT analysis) |
| Word index (lemmas and morphology) | OSHB and MorphGNT as above; for the Apocrypha, Swete's text has no lemmas, so its words are matched by spelling | As above |
| Dictionary glosses in the reading view | James Strong's Hebrew and Greek dictionaries (1890), JSON edition by [Open Scriptures](https://github.com/openscriptures/strongs) | Public domain text; CC BY-SA (JSON edition) |
| Greek of the Apocrypha | H. B. Swete, *The Old Testament in Greek*, via [nathans/lxx-swete](https://github.com/nathans/lxx-swete) | CC BY-SA 4.0 (OCR-derived digital text) |
| English Old Testament | JPS Tanakh 1917, from the [eBible.org](https://ebible.org/) corpus | Public domain |
| English New Testament | American Standard Version 1901 | Public domain |
| Other English versions in the reading view | Berean Standard Bible ([engbsb](https://ebible.org/details.php?id=engbsb)), World English Bible ([eng-web](https://ebible.org/details.php?id=eng-web)), King James Version ([eng-kjv](https://ebible.org/details.php?id=eng-kjv)), American Standard Version Old Testament ([eng-asv](https://ebible.org/details.php?id=eng-asv)), Young's Literal Translation ([engylt](https://ebible.org/details.php?id=engylt)), Brenton's Septuagint in English ([eng-Brenton](https://ebible.org/details.php?id=eng-Brenton)), all from eBible.org | Public domain |
| Verse numbers of the Septuagint | [STEPBible](https://github.com/STEPBible/STEPBible-Data) table of versification traditions (TVTMS), corrected against the wording | CC BY 4.0 |
| English Apocrypha | King James Version 1611 Apocrypha; Updated Brenton ([eng-englxxup](https://ebible.org/study/content/texts/englxxup/about.html)) for Tobit, Greek Esther, 3 and 4 Maccabees and the Prayer of Manasseh | Public domain |
| 1 Enoch and Jubilees | R. H. Charles, English translations, via [scrollmapper/bible_databases_deuterocanonical](https://github.com/scrollmapper/bible_databases_deuterocanonical) | Public domain |

The passage records, notes and cross-references are the work of the project and are working readings, not conclusions; flagged passages await review. Because the Swete Greek text is licensed CC BY-SA, redistributions of this data should keep that licence and its attribution.
