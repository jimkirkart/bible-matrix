# Brief: re-review of external-evidence pairs, entry by entry (evidence analyst)

The self-testimony matrix attaches external evidence to its entries. Each attachment is a "pair": an entry (a claim of the text) and one external source, with a relation and a note. The owner of the project has corrected how these pairs are classified. Every pair in your batch must be re-read against the entry's own text and reclassified under the rule below. No pair is accepted unchecked, and none is skipped.

## The owner's rule (binding)
1. The relations **corroborates**, **complicates** and **silent** apply ONLY where the external evidence bears on a **historical or material claim** of the text. Such claims concern a king, a people, a battle, a place, an event, a date, a custom or practice, an object, or the terms of a law or treaty.
   - Law codes (Hammurabi, the Hittite and Middle Assyrian laws), treaties, inscriptions, administrative texts and archaeological sites can bear on such claims. Where they do, judge the relation strictly on what the source actually shows about the text's claim.
2. Ancient Near Eastern **myths, cosmogonies, epics, hymns, rituals and other religious texts** are NEVER "corroboration" of a claim about God, creation, the flood or the spiritual realm. Classify them as **cultural_parallel** (displayed as "Contemporary cultural parallel"). Then:
   - state plainly what is similar and what differs;
   - record any polemic that the biblical text itself makes against such views, but only where the text makes one, citing the verse (e.g. the text's own statements about other gods). Do not supply a polemic the text does not make;
   - never equate or conflate deities (YHWH is not Marduk, El, Baal, etc.), and never weave the external text into the scripture's meaning;
   - do not argue derivation or dependence in either direction. A parallel is recorded as a contemporary view of the period.
3. A religious source may also contain incidental historical or material data (e.g. a ritual text attesting a sacrificial practice). Where the entry's claim is about that practice, the strict relation may be used, but the note must make clear that only the material or customary point is in view.
4. If a pair has no real bearing on the entry's claim at all, set relation **remove** and give the reason.

## Notes
- Write the `note` in formal prose, for a reader. It contains no tier numbers. Name the kind of source instead, for example "an Old Babylonian law code" or "an Assyrian royal inscription".
- Keep any verification links that are already present. Add no link that you have not verified to resolve. Unverified links are better left out.
- Read the entry in full: its claim, its original text, and its English in `/home/user/build/data/text/<Book>.json`. Also read the surrounding verses where the claim depends on context. The entry data are in `/home/user/build/data/torah.json` (fields `id`, `claim`, `heb`, `meta`).

## Input
`/mnt/project-files/matrix/evidence2/batches/<batch>.json` holds `{"batch", "pairs":[{"id","idx","claim","meta":{key,relation,note,basis,uncertain,name,tier,...}}]}`. Here `idx` is the position of the pair in the entry's `meta` list.

## Output
Write `/mnt/project-files/matrix/evidence2/out/<batch>.json`, rewriting it after every 20 pairs or so, so that work survives an interruption:
```
{"batch":"e01","complete":false,
 "pairs":[{"id":"Gen.1.1a","idx":0,"key":"enuma_elish",
           "old_relation":"corroborates","relation":"cultural_parallel",
           "claim_kind":"theological|historical|material|legal|customary|geographic",
           "note":"<revised reader note>",
           "similar":"<for cultural_parallel: what is similar>",
           "differs":"<for cultural_parallel: what differs>",
           "polemic":"<only if the text itself makes one: verse + what it says; else empty>",
           "basis":"direct|inference","uncertain":false,
           "changed":true,"reason":"<one sentence: why the classification or note changed, or why it stands>"}]}
```
- Every pair in your batch must appear, including those that are unchanged (`changed: false`, with a reason).
- `relation` is one of `corroborates`, `complicates`, `silent`, `cultural_parallel` or `remove`.
- Set `complete` to true at the end. Parse-check the file with `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>`.

## File-system rules
- `/mnt/project-files` is a network mount: use trailing slashes on directories, and never search the whole folder.
- Write only your own out file. Keep scratch work in `/tmp/<batch>/`. Run Python with `-I`.
- Scripts may load data and write JSON. Every classification and every note is your own judgement, made by reading.

## Report
Finish with counts of old and new relations, the number of pairs changed, three examples of changes, and any pairs you were unsure of. Write in formal prose. The agents doing this work are "analysts", never "readers".
