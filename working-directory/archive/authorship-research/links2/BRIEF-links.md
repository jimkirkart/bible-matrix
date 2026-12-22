# Link completion pass: authorship and audience records

You are an analyst. Your assignment is one batch file: /mnt/project-files/matrix/books-research/links2/batchNN.json. Each item in it is one entry from a book record (/mnt/project-files/matrix/books-research/<Book>.json), either an ancient witness ("witnesses") or a modern scholarly position ("scholarship"), that either has no link or has a link that has not been opened and checked.

## Task, per item
1. If the item has a link: open it with WebFetch and check that the page says what the entry claims (the witness's statement, the holder's position, the bibliographic details).
2. If it has no link: find one by WebSearch ("standard" mode), then open it with WebFetch and check it. Preference order: the primary text itself (critical edition, digital manuscript, a reliable translation of the ancient work at the cited passage); then an institutional catalogue or publisher page for the cited scholarly work; then a reference article. For scholarship, a publisher, library-catalogue or review page that confirms the work and the holder's position is acceptable; say which it is.
3. If the page contradicts or does not support the entry, report the exact correction needed, quoting the page briefly.
4. If nothing can be found or opened, say so. Never guess or construct a URL that did not appear in a search result or a fetched page. Unknown stays unknown.

One fetched page often serves several items (for example one Eusebius book page or one Baba Bathra page). Reuse it. Hosts already verified by the project: lexundria.com (Josephus j_ap, j_aj), halakhah.com/bababathra, newadvent.org/fathers, ccel.org (npnf), earlychristianwritings.com, cts.perseids.org (Philo), sefaria.org, archive.org.

## Budget
The web budget is shared with other analysts. Use WebFetch only on URLs that came from search results or fetched pages. If WebFetch or WebSearch starts refusing because of limits, stop and write what you have; mark the rest "pending".

## Output
Write ONE file: /mnt/project-files/matrix/books-research/links2/out/batchNN.json (same NN), a JSON list, one object per item, in this form:
{"id": "<item id from batch>", "outcome": "verified" | "corrected" | "not_found" | "pending",
 "link": "<url or null>", "verified": "fetched" | "fetched; <short qualifier, e.g. publisher's page confirming the work>" | "none: <reason>",
 "correction": null | {"field": "<states|position|holders|date|witness|basis>", "new": "<replacement text>", "reason": "<what the page says>"},
 "note": "<one sentence on what the page shows>"}
Write the file with Python (json.dump, ensure_ascii=False), then read it back about ten seconds later to confirm it is complete. /mnt/project-files is a network mount: use a trailing slash on directory paths and do not search the whole folder. Do NOT edit the book records themselves.

Write in formal prose. Refer to agents as "analysts", never "readers". Final reply: counts per outcome, and any item needing a judgement call.

## Board reporting (protocol revision 5; mandatory)
Round 2 and later: write your output file incrementally, re-writing it after EACH item is resolved (not only at the end), as /mnt/project-files/matrix/books-research/links2/out/r2_<yourbatch>.json (or r3_, as your prompt says) containing only the items you resolved or left pending in this round.
The moment an item is resolved (verified, corrected or not_found), run:

    python3 /mnt/project-files/status/tools/report_done.py authorship-links "<entry id>" --status "<verified|corrected|not found, stated openly>" --note "<one formal sentence on the result>"

then make the single publish_files call the script prints (get the live version first with mcp__claude-artifacts__get_artifact, slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1; on a version conflict, get it again and repeat the same call). Do not report pending items.

Working files: keep helper scripts in a private folder named for your batch (e.g. /home/user/lk_<batch>/); other analysts share /home/user and /tmp. Publish the board from a private snapshot: copy /mnt/project-files/status/items/authorship-links.json and progress/authorship-links.json to your folder just before each publish_files call (the shared ~/board-report copy is rewritten by others mid-upload). On HTTP 429, wait and retry; the files are cumulative.
