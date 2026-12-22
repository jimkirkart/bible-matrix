# Brief: Form and Content, passage by passage (analyst)

The self-testimony matrix holds 12,856 passages. Each passage has its reference range, its original text (`heb`: Hebrew, Aramaic or Greek), a literal gloss, and a summary (`claim`). The owner of the project has approved two fields, defined below exactly as approved. Every passage in your batch is to be read by you, one at a time, in its original language and context, and given one Form and, where one applies, one Content. No category may be assigned by script, keyword or pattern without reading. Scripts may only load data and write JSON.

## FORM: how the text is written (exactly one per passage)
1. **narrative**: Action told as it unfolds (Gen 12:4–9). Not conversation: it tells what is done, not what is said.
2. **conversation**: Speech exchanged between characters (Gen 3:9–13). Not sermon: there is an exchange.
3. **sermon**: One speaker addressing an assembly (Deut 1–4; Matt 5–7). Not letter: it is spoken, not written and sent.
4. **letter**: Written correspondence to named recipients (Romans).
5. **poetry**: Poetry or song. Verse, sung or recited (Exod 15; Psalms; Song of Songs). Not narrative: it is written in verse.
6. **vision**: What a seer reports seeing (Dan 7; Rev 4). Not narrative: the events are seen, not enacted.
7. **parable**: A figurative story about a real situation (2 Sam 12; Luke 15). Not narrative: its events are figurative.
8. **genealogy**: A record of descent (Gen 5).
9. **law**: Binding command with consequences (Exod 21; Lev 1–7). Not wisdom teaching: it is enforced, not counselled.
10. **superscription**: A title introducing a book or unit (Ps 3:1; Hab 1:1).

## CONTENT: what the text says or does (blank where none applies; in a conflict the higher category prevails)
1. **fulfillment**: An earlier word is declared to have come to pass (Matt 1:22). Not prophecy: it looks back, not forward.
2. **prophecy**: A spokesman of God accuses or foretells, including symbolic acts (Isa 1:2–4; Isa 7:14). Not warning: it is unconditional.
3. **covenant**: A bond named as a covenant and formally made, with terms, an oath and a sign (Gen 15; Exod 24). Not promise: it is formally ratified between parties.
4. **promise**: A speaker binds himself to a future act (Gen 12:2).
5. **blessing_curse**: Blessing or curse. The words themselves confer good or ill (Num 6:24). Not promise: the pronouncement itself takes effect.
6. **warning**: A consequence follows unless there is a change (Jer 18:7–10).
7. **command**: Law or command. Something is required or forbidden with authority (Exod 20:13).
8. **confession**: An admission of guilt (Ps 51; Dan 9). Not lament: it admits guilt rather than voicing grief.
9. **lament**: Grief or complaint over loss or suffering (2 Sam 1:19–27; Lamentations).
10. **petition**: A plea to God or to a human (Esth 8:5–6). Not prayer: it asks for something specific.
11. **prayer**: Address to God (1 Kgs 8:22–53). Not petition: the address need not ask for anything.
12. **wisdom**: Wisdom teaching. Counsel on how to live (Prov 10–22). Not law: it persuades, not enforces.
13. **doctrine**: Reasoned exposition of what is true of God, humanity and salvation (Rom 3:21–26). Not wisdom teaching: it expounds truth rather than counselling conduct.
14. **history**: Recollection of past events that do not take place within the passage (Deut 1–3; Ps 78).

## Rules
- Use ONLY these 10 forms and 14 contents. Never add, rename or invent a category.
- Content is `""` (blank) where the passage only tells or describes what happens, or where none of the 14 applies. Blank is a correct answer, not a failure.
- Where two contents apply, the one higher in the list prevails; record the other in `alsoContent` if it plainly applies.
- If NO form fits honestly, set `form` to `""` and explain in `nofit`. Do not force a fit and do not invent a form. (A blank form is a finding the owner must see.)
- Judge what the passage itself is and does, by its own text, not by tradition or the summary's wording. Read the original first; the gloss and summary are aids.
- For **fulfillment**, give the earlier text the passage itself cites or names in `fulfils` (e.g. "Isa.7.14") where it does so; otherwise `""`.
- Classify the passage as bounded by `ref`–`end`. A quoted command inside a narrative passage whose summary concerns the narrated event is narrative (form) with content per what the passage does as a whole.

## Input
`/mnt/project-files/matrix/kinds2/batches/<batch>.json` lists the passage ids (`ids`). The passages are in `/home/user/build/data/<corpus>.json` (corpora: torah, fp, lp, wr, nt, dc; the file is a dict with key `entries` or a list; fields `id`, `ref`, `end`, `heb`, `gloss`, `claim`, `speaker`, `addressee`). The full verse text is in `/home/user/build/data/text/<Book>.json` (key "c.v" -> [original, English]; English-only books 1En, 2Esd, Jub have English in slot 0). Read the passage and its surrounding context there.

## Output
Write `/mnt/project-files/matrix/kinds2/out/<batch>.json`, rewriting it after every book or every ~100 passages:
```
{"batch":"c01a","complete":false,
 "passages":{"Gen.1.3a":{"form":"narrative","content":"command","alsoContent":"","fulfils":"","basis":"God's jussive 'let there be' is a command within the narrated creation","nofit":""}, ...}}
```
- Every id in your batch must appear. `basis`: a few words saying why.
- Set `complete` to true at the end. Parse-check with `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>` and check by script that every id is present and that every form/content value is in the lists above (or "").

## File-system rules
`/mnt/project-files` is a network mount: never search the whole folder. Write only your own out file. Keep scratch work in `/tmp/<batch>/`. Run Python with `-I`.

## Report (final message, short)
Counts by form and content; every passage with blank form (id + reason); three difficult decisions; passages you were unsure of. Formal prose. The agents doing this work are "analysts", never "readers".
