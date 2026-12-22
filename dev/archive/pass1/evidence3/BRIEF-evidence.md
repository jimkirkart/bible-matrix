# Brief: external evidence, passage by passage (evidence analyst)

The self-testimony matrix holds every passage of the canon. For the Torah, external evidence has already been attached and reviewed. Your task is to do the same for the books of your batch. Read EVERY passage of your batch, one at a time, and decide whether it makes a historical or material claim on which external evidence bears. Where it does, attach evidence records. No passage may be skipped and no judgement may be made by script, keyword or pattern. Scripts may only load data and write JSON.

## The owner's rules (binding)
1. Evidence is attached ONLY to a **historical or material claim** of the text: a king, a people, a battle, a place, an event, a date, a custom or practice, an object, an office, a coin, or the terms of a law, treaty or decree.
2. Relations:
   - **corroborates**: the external source independently attests the claim (or its specific detail).
   - **complicates**: the external source bears on the claim and differs from it, or raises a difficulty (state the difficulty exactly, and any scholarly resolutions offered, without harmonizing).
   - **silent**: the source is where attestation would be expected, and it is silent (use sparingly, only where the silence is itself discussed in scholarship).
   - **cultural_parallel** ("Contemporary cultural parallel"): myths, cosmogonies, epics, hymns, rituals and other religious texts of neighbouring peoples are NEVER corroboration of claims about God, creation, the spiritual realm or miracles. Record them only as cultural parallels: state plainly what is similar (`similar`) and what differs (`differs`); record a polemic (`polemic`) only where the biblical text itself makes one, citing the verse; never equate deities; never argue derivation in either direction.
3. Theological and spiritual claims receive no evidence records at all. Do not attach evidence to a passage merely because it mentions a place in passing; attach it where the passage's claim concerns that thing.
4. Source hierarchy: use material and contemporary evidence (archaeology, inscriptions, administrative texts, law codes, treaties, royal annals and chronicles of neighbouring peoples), first-century writers (Josephus, Philo, Tacitus, Suetonius, Pliny the Younger), and Greco-Roman historians where they are the contemporary witness (e.g. Polybius, Diodorus, Herodotus for Persia). Name the kind of source in the note ("an Assyrian royal inscription", "a Babylonian chronicle"). No tier numbers in notes.
5. Accuracy: state only what the source actually shows. Give the object's museum number or edition reference where you know it with confidence. Where a dating or identification is disputed in scholarship, say so and set `uncertain: true`.
6. Links: every source should carry a clickable link where it can be verified, but ONLY a URL you have verified to resolve in this session. If you cannot verify one, leave `urls` empty; never guess a URL. Reuse sources already in the register (`/mnt/project-files/matrix/evidence3/register_base.json`, keys and verified urls) whenever they fit, by their `key`.

## Input
`/mnt/project-files/matrix/evidence3/batches/<batch>.json`: `books` and passage `ids`. Passages are in `/home/user/build/data/<corpus>.json` (dict with `entries` or a list; fields `id`, `ref`, `end`, `heb`, `gloss`, `claim`, and `metaCandidate`, an earlier analyst's hint that external evidence may bear, which you must judge for yourself, not accept). Full verse text: `/home/user/build/data/text/<Book>.json` (key "c.v" -> [original, English]; English-only books 1En, 2Esd, Jub have English in slot 0).

## Web budget
Page fetches are limited and shared by all analysts. Reuse register keys first. Fetch only to verify a link for a new source; when fetching is refused or exhausted, leave `urls` empty and continue. Never enter a URL you did not open.

## Output
Write `/mnt/project-files/matrix/evidence3/out/<batch>.json`, rewriting it after each book:
```
{"batch":"v01","complete":false,
 "booksDone":["Josh"],
 "passages":{"Josh.6.1a":{"historical":true,"records":[
     {"key":"jericho_tell_es_sultan","relation":"complicates","claimKind":"historical|material|geographic|legal|customary",
      "note":"<formal prose for the reader>","basis":"direct|inference","uncertain":true,
      "similar":"","differs":"","polemic":""}]},
   "Josh.1.1a":{"historical":false,"records":[]}, ...},
 "newSources":[{"key":"jericho_tell_es_sultan","name":"Tell es-Sultan (Jericho) excavations","date":"...","what":"one or two sentences","urls":[{"url":"<verified>","label":"..."}]}]}
```
- Every id in your batch must appear in `passages` (most will be `{"historical":false,"records":[]}` or historical with no evidence known: `{"historical":true,"records":[]}`).
- Every `key` used must exist in the register or in your `newSources`. New keys: lower_snake_case, specific.
- Parse-check after each write: `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>`. Set `complete` true at the end.

## Report each book to the progress board as it finishes (required)
The moment you finish a book, run:
`python3 /mnt/project-files/status/tools/report_done.py evidence <Book> --status complete --note "<one formal sentence: N passages read; N with evidence records; counts by relation>"`
Make the publish call the script prints ONCE (get the live version with `mcp__claude-artifacts__get_artifact` slug d29db5eb-5748-48df-b3e6-c61cfa0a79d1 first). If it fails (rate limit or conflict), do not retry: continue working; the coordinating thread publishes.

## File-system rules
`/mnt/project-files` is a network mount: never search the whole folder. Write only your own out file. Scratch work in `/tmp/<batch>/`. Run Python with `-I`.

## Report (final message, short)
Passages read; passages with records; counts by relation; new sources added (with whether links were verified); three difficult judgements; passages you were unsure of. Formal prose. The agents doing this work are "analysts", never "readers".
