# Brief: authorship, audience, purpose and dates of each book (Pass 1)

You are an analyst in a non-denominational, self-testimony study of the expanded biblical canon. Your task is to research, for each book assigned to you, who wrote it, when, to whom it was first addressed, what it was for in its own setting, and what it is for within the whole corpus, and to supply three dates for a timeline. Write one JSON file per book.

## Governing rules (binding)
- NEVER presume or fill in. Unknown stays unknown ("Not established"). A tradition is reported as a tradition, with who holds it and from when. Do not invent dates, attributions, quotations or links.
- Pure exegesis: no outside framework is imposed. Record what each source says, and conflicts between sources; do not harmonize them away.
- Source hierarchy (lower tier illuminates, never overrules a higher one; conflicts recorded):
  1 Scripture in original languages (internal statements, superscriptions, colophons; every attribution or quotation of the book ELSEWHERE in the canon, e.g. "as Isaiah the prophet said", "the book of Jasher", Chronicles' named sources, NT citations by name). Search the whole canon, including the deuterocanon (e.g. Sirach 44-49 "Praise of the Fathers", 2 Macc 2:13-15, 4 Ezra 14) and 1 Enoch/Jubilees where relevant.
  2 Material evidence: inscriptions, archaeology, manuscripts (Dead Sea Scrolls copies give a latest possible date; papyri for NT), neighbouring literature.
  3 First-century writers: Josephus (esp. Against Apion 1.37-43; Antiquities), Philo, Tacitus, Suetonius, Pliny.
  4 Apostolic and sub-apostolic writers to c. AD 300 (Clement of Rome, Ignatius, Polycarp, Papias, Justin, Irenaeus, Muratorian Fragment, Tertullian, Clement of Alexandria, Origen, Eusebius' Ecclesiastical History quoting earlier writers, e.g. Papias at EH 3.39, Irenaeus at EH 5.8, Origen at EH 6.25).
  5 Early versions and Jewish reception: Baba Bathra 14b-15a (who wrote which book), Mishnah, Targums, Seder Olam, LXX superscriptions and prologues, Peshitta, Vulgate prefaces (Jerome).
  6 Critical scholarship (named scholars or standard reference works; mainstream and conservative positions both, each with its basis).
  7 Apologetics; 8 modern religious writings: only where they add an argument; tested against 1-5.
- Distinguish DIRECT evidence (a source states it) from INFERENCE (reasoned from features).
- Original audience vs later readers: "A text written for later readers is not thereby written about them." The original addressees are those the text or the witnesses identify; later reception is recorded separately.
- "Function in the corpus" (what the book is FOR within the whole): derive ONLY from how the canon itself uses or positions the book (later books citing it, its own stated purpose clauses, e.g. John 20:31, Luke 1:1-4, Prov 1:2-6, Eccl 12:9-14; canonical arrangement as attested by witnesses, e.g. Luke 24:44, Josephus' 22 books, Baba Bathra's order). Do not import a theological framework. If the canon gives no indication, say so.
- Formal research prose. Agents are "analysts", never "readers". No conversational tone.

## Links (mandatory)
Every source, manuscript, edition, ancient text and claim of a source must carry a clickable link where it can be checked. Scripture: https://www.biblegateway.com/passage/?search=<Book>+<c>%3A<v>&version=NASB (deuterocanon: version=NRSVUE; 1 Enoch/Jubilees: a public-domain Charles translation page you have found by search, e.g. sacred-texts.com or pseudepigrapha.com). For every non-scripture link set "verified" to "fetched" (you opened it with WebFetch and it says what you claim), or "search" (it was returned by WebSearch for that content but not opened). Never construct a URL that did not appear in a search result or fetched page (Bible Gateway pattern above excepted). If no link can be found, leave "link": null and say so; do not guess.
Useful hosts already verified by the project: Josephus Against Apion https://lexundria.com/j_ap/1.37-1.43/wst ; Josephus Antiquities lexundria.com/j_aj/<book>.<section>/wst ; Baba Bathra 14b-15a https://halakhah.com/bababathra/bababathra_14.html and https://halakhah.com/bababathra/bababathra_15.html ; Philo cts.perseids.org ; Eusebius EH via newadvent.org/fathers/2501.htm (book pages 250103.htm etc., found by search) ; Early Christian Writings earlychristianwritings.com ; Muratorian Fragment (search). WebFetch works only on URLs that appeared in a search result first; budget is limited (aim for at most about 12-20 fetches across your whole assignment, prioritizing tier-3/4/5 primary texts). Use WebSearch "standard" mode.

## Output: /mnt/project-files/matrix/books-research/<Code>.json (one file per book, UTF-8, valid JSON)
Book codes are those of the matrix: Josh Judg 1Sam 2Sam 1Kgs 2Kgs Isa Jer Ezek Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Ps Job Prov Ruth Song Eccl Lam Esth Dan Ezra Neh 1Chr 2Chr Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev Tob Jdt EsthGk Wis Sir Bar EpJer PrAzar Sus Bel 1Macc 2Macc 1Esd PrMan Ps151 3Macc 4Macc 2Esd 1En Jub.

```json
{
  "book": "Josh", "name": "Joshua", "corpus": "fp",
  "researched": "2026-12-11", "pass": 1,
  "internal_testimony": [ {"ref": "Josh 24:26", "link": "...", "states": "Joshua wrote these words in the book of the law of God", "bearing": "what the book says of its own writing"} ],
  "canonical_testimony": [ {"ref": "...", "link": "...", "states": "...", "bearing": "..."} ],
  "witnesses": [ {"witness": "Babylonian Talmud, Baba Bathra 14b-15a", "tier": 5, "date": "baraita, compiled c. AD 500", "states": "...", "direct_or_inference": "Direct", "link": "...", "verified": "fetched"} ],
  "scholarship": [ {"position": "...", "holders": "named scholars or works", "basis": "...", "tier": 6, "link": "...", "verified": "search"} ],
  "conflicts": [ "each conflict between tiers or witnesses, stated without harmonizing" ],
  "author": { "summary": "short, e.g. 'Not named in the book; Baba Bathra: Joshua (with notes by Eleazar and Phinehas)'", "detail": "prose paragraph" },
  "composition_date": { "summary": "...", "detail": "..." },
  "original_audience": { "summary": "...", "detail": "...", "basis": "direct|inference, with refs" },
  "purpose_then": { "summary": "...", "detail": "what the book was for in its own setting, from its own statements first" },
  "function_in_corpus": { "summary": "...", "detail": "how the canon itself uses/positions it, with refs; or 'The canon gives no explicit indication'" },
  "certainty": [ {"claim": "...", "tiers": "1, 5", "direct_or_inference": "...", "confidence": "High|Moderate|Low|Contested|Unknown"} ],
  "unresolved": [ "open questions to carry to Pass 2" ],
  "timeline": {
    "then":    {"from": -1406, "to": -1380, "basis": "...", "positions": [{"label": "text's own chronology (1 Kgs 6:1)", "from": -1406, "to": -1380, "tiers": "1"}, {"label": "...", "from": null, "to": null, "tiers": "6"}]},
    "written": {"from": ..., "to": ..., "basis": "...", "positions": [ ... ]},
    "read":    {"from": ..., "to": ..., "basis": "...", "positions": [ ... ]}
  },
  "books_json": { "author": "≤ 120 chars", "certainty": "≤ 120 chars", "basis": "≤ 400 chars", "audience": "≤ 200 chars", "status": "Studied (Pass 1): see the authorship and audience document" },
  "sources": [ {"title": "...", "link": "...", "verified": "fetched|search"} ]
}
```
Timeline rules: years as integers, negative = BC (e.g. -586), AD positive. "then" = when the events narrated or the setting named occurred (for non-narrative books, the setting the text itself names; null if none). "written" = composition. "read" = when the first audience received it. Each lane's from/to is the ENVELOPE of the positions recorded (earliest to latest) so that no single position is privileged; each position carries its own range and tiers. Where nothing is established, from/to are null and basis says "Not established". Do not narrow a range by presumption.

Validate each file with `python3 -I -c "import json,sys; json.load(open(sys.argv[1]))" <file>`. The folder is a network mount: use a trailing slash on directory paths, never search the whole of /mnt/project-files/, and re-read a file about ten seconds after writing it to confirm it landed.

Final reply to the coordinator analyst: for each book, a two-line summary (author finding; date envelope), the count of fetched vs search-only links, and any item you could not resolve.
