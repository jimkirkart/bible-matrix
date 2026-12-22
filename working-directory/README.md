# Working directory

This folder is the log of all work on the project. Analysts, auditors and every other contributor take their notes here and append to them here.

Everything in this folder is visible to anyone who can read the repository. None of it is built into the website, deployed, included in the released zip, or shown to users of the website.

## The first rule

**Every action that any agent takes is permanent, important and impactful, and is taken with due gravity. A change is made on a branch, in the files where it belongs. No agent creates an extra directory or a copy of the website to try or preview a change.** This rule governs all the rules below.

Working in a clone of the repository, as the cloud analysts do, is the established workflow: the work is committed on its branch there and pushed to GitHub.

**A preview is only ever a link.** Every `site/<change>` branch that is pushed to GitHub is published at `https://jimkirkart.github.io/bible-matrix/preview/<change>/`, and the project director is given that link and nothing else. A preview is never a copy, an extra folder or a separate page, and it never requires a change to a folder on the laptop. See [Previews](../README.md#previews).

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

GitHub holds only `main`, the content branches (the passes and their books) and the `site/` branches of current work:

- **A `site/` branch is deleted immediately after it is merged into `main`, and its preview is removed with it.** The publishing workflow deletes it on GitHub; the local copy is deleted with `git branch -d site/<change>`.
- **Content branches are never deleted.** Every pass branch and every book branch remains on GitHub after it is merged, as the history of the work.
- **No branch named `claude/…` may exist on GitHub.** Work that has been pushed under such a name is moved at once to a branch with its proper name, and the `claude/…` branch is deleted.

The laptop holds two working folders and no others: `holy-bible-matrix-content` for text and content, which includes everything in this folder, and `holy-bible-matrix-site` for website features. Never create another folder, worktree or copy of the repository or the website there, for any purpose. See [Two working folders](../README.md#two-working-folders).

All work in the repository is permanent work, committed on its branch. By-products such as test downloads and build output never enter either laptop folder; agents keep them in the operating system's temporary directory. The [repository layout](../README.md#repository-layout) lists every item that may exist at the top level; nothing else may be added there.

Before writing, run `git branch --show-current` and confirm that the branch is the right one. The full scheme is in the [repository README](../README.md#branches).

## Where analysts work

Each analyst works in the cloud, in its own partial copy of the repository, which holds only its book's folder and the pass-wide material it needs. The analyst commits and pushes to its book's branch after every completed work item, because work that has not been pushed is lost when the cloud machine is discarded. The commands are in the [repository README](../README.md#where-the-analysts-work). The laptop's `holy-bible-matrix-content` folder receives the merged work by `git pull`.

## Origin of the files

[MANIFEST.md](MANIFEST.md) gives the original location and checksum of every file that was moved here on 22 December 2026.
