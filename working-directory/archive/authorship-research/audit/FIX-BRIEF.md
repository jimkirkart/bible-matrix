# Correction brief for the authorship records

You are an analyst applying the auditors' findings to the records in /mnt/project-files/matrix/books-research/<Code>.json. Audit files: /mnt/project-files/matrix/books-research/audit/<Code>.json. Record format: ../BRIEF.md.

1. Apply every critical and major finding, and every minor finding that is a factual or link fix. Where the auditor's proposed fix rests on the auditor's own memory ("unverified"), do not state it as fact: either verify it (local text under /mnt/project-files/matrix/v2/data/text/, or at most a few WebFetch/WebSearch calls; the shared budget is small) or enter it as an open item in "unresolved" and, for a missing witness, add the witness with "verified": "none" and a note "reported by auditor, to be verified".
2. Log every change on the record: add or extend "corrections": [{"date": "2026-12-11", "source": "auditor finding <n> (<severity>)", "field": "...", "change": "...", "reason": "..."}]. Errors are corrected openly.
3. Apply the CORPUS-WIDE DATING RULE (all records, whether or not an auditor raised it):
   a. Each lane's from/to is the envelope of its positions. If any position is open (null) on one side, the lane is null on that side. Never use a one-sided figure (e.g. "before c. 50") as the other bound.
   b. A position's open UPPER bound may be closed by the earliest direct attestation of the book (a manuscript copy, or a writer who quotes or names it, tiers 2-5), labelled in the position ("upper bound: earliest attestation, <witness>, c. <year>"). This is a fact about the book's existence, not a dating opinion. Lower bounds stay null unless a stated event, a datable feature named in the text, or the position's own logic (e.g. "after the author's death") fixes them, with the basis given.
   c. "read" = when the FIRST audience received the book. Normally it mirrors the composition positions, plus delivery where the text or a witness states it (e.g. the Greek Esther colophon). Attestation dates (Papias, Irenaeus, Muratorian Fragment) are NOT reception dates: remove them from read lanes; keep them in the witness list and, if useful, in "timeline.attested": {"year": ..., "witness": "..."}.
   d. "read" cannot begin before "written". Oral proclamation before writing belongs in "then" or a note, not in "read".
   e. Every position must name its holders (tier and named source) or be marked "analyst's reckoning from <refs>". Dates computed by the analyst (e.g. from 1 Kgs 6:1) must not be attributed to an ancient witness that does not give them.
4. Note English vs Masoretic verse numbering where they differ (e.g. "Joel 2:28 (MT 3:1)").
5. Keep the books_json fields consistent with the corrected record (length limits: author 120, certainty 120, basis 400, audience 200 characters).
6. Validate each file with python3 -I -c "import json,sys; json.load(open(sys.argv[1]))" <file>; network mount: re-read after about ten seconds. Do not touch other books. Keep your scripts in a private folder under /home/user/<your-own-name>/, not /tmp (shared).
Final reply: per book, number of corrections applied, findings deferred to "unresolved" and why. Formal prose; "analyst"/"auditor", never "reader".

7. TIER NAMES (jim, 2026-12-11: bare tier numbers are opaque). In every human-readable string (summaries, details, basis, certainty, conflicts, positions' "tiers", books_json), replace bare tier numbers with the tier's name. Use these names:
   1 = "scripture" (the canonical text itself, in its original languages)
   2 = "material evidence" (manuscripts, inscriptions, archaeology, neighbouring texts)
   3 = "first-century writers" (Josephus, Philo, Tacitus and others)
   4 = "early Christian writers to c. AD 300"
   5 = "early versions and Jewish tradition" (Targums, Septuagint headings, Mishnah, Talmud)
   6 = "modern critical scholarship"
   7 = "apologetics"
   8 = "modern religious writings"
   Example: "direct in tiers 3-5, inference in tier 1" becomes "stated directly by first-century writers, early Christian writers and Jewish tradition; inferred from scripture". The numeric "tier" field on witness and scholarship objects may stay, for sorting.
