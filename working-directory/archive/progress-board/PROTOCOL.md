# DISCONTINUED (jim, 2026-12-15)

The progress board is discontinued because per-unit updates consumed too much usage. Do not call report_done.py or publish any board file. The artifact remains in place, unmaintained, unless jim asks for its deletion.

# Project progress board: update protocol (revision 5, 2026-12-11 23:40 UTC)

## Revision 5 (jim, 23:37): analysts report their own work; no polling
Every analyst or auditor, the moment it finishes a unit (a batch, a book, an item), runs:

    python3 /mnt/project-files/status/tools/report_done.py <row> <unit> [--status S] [--note "one formal sentence"] [--total N]

and then makes the one publish_files call that the script prints (get the live version first with get_artifact; on a version conflict, get it again and repeat the same call). The script records the unit in items/<row>.json and progress/<row>.json under a lock, recomputes done and total, and marks the row complete when every unit is done. Unit ids are those listed in the row's item file (form-content: batch ids c01a … c14b; authorship-links: entry ids such as 1Chr|witnesses|3). Nobody polls the disk; no loop runs.
A thread that assigns new work first creates its row (status.json) and an item file listing every unit as pending.

## Revision 4 (jim, 23:25): the board shows only live work
- The board has two sections: "In progress" (rows with `"section": "running"`) and "To be done" (`"section": "todo"`). Finished work is not shown: a row whose status is `complete`, or whose done equals its total, disappears automatically. Never leave a row "in progress" at 100%; mark it `complete`.
- When you start a queued row, write its progress file with `"section": "running"`, `"status": "in progress"` and a real count; when it finishes, write `"status": "complete"`.
- A running row whose `updated` time is more than 10 minutes old is flagged on the page as "not updated for N min". Update the progress file at every analyst or auditor return and at least every 5 minutes while the work runs.
- Work that is cancelled is removed from status.json, together with its item and progress files; it is never left in "To be done".
- Rows of finished work and their files were removed at 23:26; earlier copies are in `/mnt/project-files/status/archive/`.

The board is the private artifact "Project progress board": https://claude.ai/artifact/T1T8kkk1jW2sSbkBXi2Sfz (slug `d29db5eb-5748-48df-b3e6-c61cfa0a79d1`). jim uses it to inspect the work while it runs, item by item. A board that changes only at milestones is of no use to him: it must be kept current continuously.

## Files
- `index.html`: the page. Do not change it.
- `status.json`: the list of rows, their labels, groups (pass principles p1–p6) and `detail` (scope, method, completed and remaining steps, findings, links). Shared by all threads; change it rarely (new rows, new detail text).
- `progress/<row id>.json`: a small file per workstream, written ONLY by the thread that owns the row, and read by the page in preference to status.json:
  `{"done": 412, "total": 2318, "status": "in progress", "updated": "2026-12-11T21:40:00Z", "next": "...", "in_progress": "Batch 4 of 10 (Latter Prophets) running; batches 1–3 published."}`
- `items/<row id>.json`: the item-level record of the workstream, written ONLY by the owning thread, loaded when jim opens the row:
  `{"workstream": id, "updated": ISO time, "unit": "...", "statuses": [allowed statuses in order], "note": "...", "items": [ {"id", "book", "ref", "target", "text", "status", "resolution", "link"} ]}`
  - `ref`: the entry id (e.g. `Gen.1.26a`), book id, unit or word; `link`: `https://claude.ai/artifact/5sGz7d3ECLxMHxnxtHDL5d#e-Gen-1-26a` for a matrix entry; `target`: a link target or second reference where relevant; `text`: the item itself (the finding, the quoted wording and current note, the variant, the word); `resolution`: what was done and why (the correction-log text, the argument, the sources).
  - Statuses used so far: doubtful links `pending | corrected | moved | removed | kept with argument`; findings `pending | corrected | no change needed`; variants `pending | verified with sources | unresolved, stated openly`; links `pending | argued | argued with doubt stated | removed`; speaker quotations, glossary, defects `pending | in progress | resolved | left uncertain, reason stated`; authorship `pending | in progress | drafted, awaiting skeptical check | checked | complete`.
  - Every item must be present from the start, with status `pending`, so that what remains is visible. Where a list does not yet exist (speaker quotations, glossary words, source defects), the owning thread writes it first.

## When to update
Continuously while work runs: each time an analyst or auditor unit returns or a small batch of items is completed, and in any case never more than about five minutes apart while the workstream is active. Also on every change of status (started, waiting, blocked, complete).

## How to update (light, conflict-free)
1. Change the item statuses and resolutions in your copy of `items/<id>.json`, recompute `done` (items in a completed status) and `total`, and write `progress/<id>.json` with the current `in_progress` sentence and UTC time.
2. Publish only those two files: `mcp__claude-artifacts__publish_files` with `slug` above, `base_version` from `get_artifact` (or your last publish result), default patch mode (never `replace`), `files: [{"as": "items/<id>.json", "path": ...}, {"as": "progress/<id>.json", "path": ...}]`, from a copy under `/home/user` (not `/tmp`). Because each thread writes only its own files, a version conflict means only that someone else published: fetch the new version with `get_artifact` and publish the same files again; nothing of theirs is overwritten.
   For a one-field change, `mcp__claude-artifacts__edit_version` with `path: "progress/<id>.json"` is also acceptable.
3. Copy the published files to `/mnt/project-files/status/items/` and `/mnt/project-files/status/progress/`.
4. Edit `status.json` only to add a row or revise its `detail`; read the live file first and change only your own rows.

## Starting data
The current item files were generated from the published matrix build and the audit files by `/mnt/project-files/status/tools/build_items.py`; a thread may reuse or adapt it. Generated statuses are inferred from the correction logs and the presence of links in the published build; the owning thread is responsible for correcting them.

## Conventions
Formal research prose; agents populating entries are "analysts", review agents are "auditors". Do not change another thread's files.
