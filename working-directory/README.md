# Working directory

This folder is the log of all work on the project. Analysts, auditors and every other contributor take their notes here and append to them here.

Everything in this folder is visible to anyone who can read the repository. None of it is built into the website, deployed, included in the released zip, or shown to users of the website.

## Where to write

| Kind of work | Location |
|---|---|
| Notes on a book of the Bible | `source/bible/<book>/`, for example `source/bible/genesis/` or `source/bible/1-samuel/` |
| Notes on a book of the Apocrypha or Pseudepigrapha | `source/apocrypha/<book>/` or `source/pseudepigrapha/<book>/` |
| Saved web sources | `sources/`, with a row for each address in `sources/INDEX.md` |
| Research that covers more than one book | `research/` |
| Settled facts, such as the order of writing | `facts/` |
| Instructions and briefs | `instructions/` |
| Retired material and backups of everything deleted elsewhere | `archive/`, indexed in [archive/README.md](archive/README.md). No work is contributed to it |

Within a book's folder:

- `pass3/notes/<date>-<analyst>.md` holds the notes of one analyst run. Each run writes its own new file.
- `running-log.md` is the book's single running log. After writing their own notes, the analyst reads all earlier notes on the book and appends each disagreement with them and each distinction from them, with the date and the analyst's identifier.
- `pass1/`, `pass2/` and `authorship/` hold the completed records of earlier work. The Pass 2 analyst's notes are in `pass2/work/notes.md`.

## Rules for notes and logs

1. Never overwrite or delete a note or a log entry, including one's own. A correction is a new entry that names the entry it corrects.
2. Add to a log only at its end.
3. Write notes that a reader who was not present can follow.

## Branches

- **Work on one book** is done on that book's branch, such as `pass3-john`, made from the pass branch. The analyst writes only in that book's folder. The branch is merged into the pass branch when the book is done.
- **Material that concerns the whole pass** (instructions, specification, facts) is committed on the pass branch itself, such as `pass3`.
- **`main`** receives the pass branch when the pass is complete. Nothing is written on `main` directly.

Before writing, run `git branch --show-current` and confirm that the branch is the right one. The full scheme is in the [repository README](../README.md#branches).

## Where analysts work

Each analyst works in the cloud, in its own partial copy of the repository, which holds only its book's folder and the pass-wide material it needs. The analyst commits and pushes to its book's branch after every completed work item, because work that has not been pushed is lost when the cloud machine is discarded. The commands are in the [repository README](../README.md#where-the-analysts-work). The project director's laptop folder is updated only when the director pulls.

## Origin of the files

[MANIFEST.md](MANIFEST.md) gives the original location and checksum of every file that was moved here on 22 December 2026.
