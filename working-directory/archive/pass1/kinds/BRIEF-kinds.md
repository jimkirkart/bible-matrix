# Brief: kind of claim, claim by claim (kind analyst)

The self-testimony matrix holds 12,856 claims. Each claim is one statement the text makes, with its passage, its original text (`heb`, which holds Hebrew, Aramaic or Greek), its literal gloss, and a summary (`claim`). The owner of the project wants every claim classed by the **kind of speech act** the text itself performs in the passage. Truth claims, promises, questions and commands are examples. Every claim is to be read by an analyst in its original language and in context, one by one. No kind may be assigned by script, keyword or pattern without reading. Scripts may only load data and write JSON.

## Kinds
Assign one **primary** kind, and up to two **secondary** kinds where the passage plainly performs more than one act (for example, a command with a promise attached).

| kind | what it is | typical formal markers |
|---|---|---|
| `assertion` | Truth claim: the text states that something is or was so (narrative statement, self-declaration, statement about God, the world or history) | indicative statement; nominal clause; "I am" |
| `promise` | Promise or oath: the speaker commits himself to a future act | first-person future/weqatal of commitment; oath formulas (חי אני, נשבעתי, "by myself have I sworn"; ὀμνύω) |
| `command` | Command or law: an instruction or positive requirement | imperative, jussive, infinitive absolute as command, casuistic law ("if a man…"), apodictic positive law, Greek imperative or ἵνα-clause of command |
| `prohibition` | Prohibition | לא + yiqtol, אל + jussive, μή + subjunctive or imperative |
| `question` | Question, including rhetorical questions | interrogative ה, מי, מה, למה; τίς, πῶς, μή/οὐ in questions |
| `blessing_curse` | Blessing or curse pronounced | ברוך, ארור, εὐλογητός, ἐπικατάρατος; "blessed be", "cursed be" |
| `prediction` | Prediction or prophecy: a statement about what will happen, not framed as the speaker's own commitment | future statements, "behold, days are coming", "it shall come to pass" |
| `prayer_praise` | Prayer, praise or thanksgiving addressed to God, or a call to praise him | vocative address to God; הללו, הודו; δόξα, εὐχαριστῶ |
| `lament` | Lament or complaint | איכה, "how long", "woe is me" (as the speaker's own grief) |
| `warning` | Warning or threat of consequence, including "woe" oracles against others | הוי, "beware", "lest", conditional threat, οὐαί |
| `verdict` | Verdict or evaluation: the text or a speaker pronounces judgement on a person or act ("he did evil in the sight of the LORD", "righteous", "it was good") | evaluative predicate; judicial sentence |

Further rules:
- If a passage performs an act that none of these kinds fits, you may add a new kind. Give it a short snake_case name, and record it with its definition and markers in the output's `new_kinds`. Use it only when the text requires it.
- Classify the act the text **performs in the passage**, not its theological subject. "God said, Let there be light" is a `command` by God, even though the claim summary is about creation.
- A narrative report of an act is an `assertion`. Where the report quotes words that perform another act (a quoted command, blessing or question), the claim's kind follows the quoted act only if the claim summary is about those words. When the claim summary is about the narrated event, the kind is `assertion`, and the quoted act may be listed as secondary.
- Read the original first. The English gloss and summary are aids; where they disagree with the original, the original decides.

## Input
`/mnt/project-files/matrix/kinds/batches/<batch>.json` lists the claim ids (`ids`) and books of your batch. The claims are in `/home/user/build/data/<corpus>.json` (corpora: torah, fp, lp, wr, nt, dc; fields `id`, `ref`, `end`, `heb`, `gloss`, `claim`, `speaker`, `addressee`, `form`). The full verse text is in `/home/user/build/data/text/<Book>.json` (key "c.v" → [original, English]); read the passage and its context there where the claim needs it.

## Output
Write `/mnt/project-files/matrix/kinds/out/<batch>.json`, rewriting it after every book (or every ~100 claims in a long book):
```
{"batch":"k01","complete":false,"new_kinds":[{"kind":"...","definition":"...","markers":"..."}],
 "claims":{"Gen.1.3a":{"kind":"command","also":["assertion"],"marker":"יְהִי jussive","basis":"God's jussive 'let there be'"}, ...}}
```
- Every id in your batch must appear.
- `marker` names the formal marker in the original that settles the kind, or "none (by sense)" where no marker exists.
- `basis` gives a few words of explanation.
- Set `complete` to true at the end.
- Parse-check the file with `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>`, and check by script that every id of the batch is present.

## File-system rules
- `/mnt/project-files` is a network mount: use trailing slashes on directories, and never search the whole folder.
- Write only your own out file. Keep scratch work in `/tmp/<batch>/`. Run Python with `-I`.

## Report
Finish with:
- counts by primary kind;
- any new kinds, with their definitions;
- three examples of difficult decisions;
- claims you were unsure of.

Write in formal prose. The agents doing this work are "analysts", never "readers".
