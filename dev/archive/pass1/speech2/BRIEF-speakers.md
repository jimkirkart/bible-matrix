# Brief: assigning speakers to quoted speech, verse by verse (speaker analyst)

The self-testimony matrix colours quoted speech in each verse's English text by its speaker, in the manner of a red-letter Bible. The earlier colouring was produced by script from two speech datasets, and it failed wherever the script could not tell who spoke (for example Acts 9:5–6, plainly Saul and then Jesus). The owner of the project has ruled that this work must be done by reading: **every verse of every book is read in context by an analyst, and no scripted judgement is accepted unchecked.** The scripted spans are shown to you as a draft only. Confirm or correct each one, and find any quotation the draft missed.

Treat this work with the gravity the subject requires. The text presents itself as the speech of God and of those who speak for and to him. Read each passage in its context: the chapter, the preceding speech verbs, the dialogue turns, and the book's own conventions.

## What is coloured
- **Coloured:** quoted direct speech only. These are words the text presents as spoken, cried, sung, prayed, written in a quoted letter or decree, or proclaimed by someone. They are marked by a verb of speaking ("said", "saith", "answered", "cried", "Thus saith the LORD"), by quotation marks, or evidently by the dialogue context.
- **Not coloured (stays black):**
  - The narration and framing, including "And he said unto him:".
  - The book's own authorial voice: the narrator; the psalmist's or sage's own words in Psalms, Proverbs, Ecclesiastes, Lamentations, Wisdom and Sirach; an epistle's author writing in his own voice.
  - Anything that is not explicitly or evidently a quotation.
- **Prophetic books.** The prophet's narration is the book's voice and stays black. The words he introduces as the LORD's ("Thus saith the LORD", "the word of the LORD came unto me, saying") are God's speech. Where an oracle continues over many verses with no new marker, it remains God's speech for as long as the context shows God is the speaker. This includes first-person divine speech ("I the LORD"). Where the prophet then speaks in his own person (a lament, a prayer, "Woe is me"), that is the prophet's own speech only if the text presents it as spoken to someone or quoted. Otherwise it is the book's voice and stays black.
- **Scripture quoted in the New Testament:**
  - If the text names who says it ("God said", "the Holy Spirit saith", "David saith", "Isaiah crieth"), colour it as that speaker's speech.
  - If it is introduced only as "it is written", with no speaker named, leave it black and record it under `uncertain` with the reason "quoted scripture with no named speaker".
- **Song and prayer within narrative** (the Song of Moses, Hannah's prayer, Jonah's prayer) is the speech of the one who sings or prays.

## Classes
Assign each quotation exactly one class:
- `god`: God, the LORD, the Spirit of God, the angel of the LORD when the text identifies him as speaking as God in the first person. Also God's words relayed verbatim by a prophet or messenger.
- `christ`: Jesus, including the risen and glorified Jesus (Acts, Revelation).
- `prophet`: a prophet speaking in his own person, not relaying God's words.
- `apostle`: an apostle speaking in his own person.
- `human`: an individual human speaker who is neither prophet nor apostle.
- `collective`: a group of humans speaking together (the people, the multitudes, the elders, the crowd).
- `other_being`: an individual spiritual being other than God: an angel, Satan, a demon, an unclean spirit, the serpent.
- `collective_spirit`: a group of spiritual beings speaking together (angels, the heavenly host, demons answering as one, the living creatures).

Give `speaker` as the name the text uses ("Saul", "the LORD", "the multitudes", "Legion").

## Method, per chapter
1. Read the whole chapter in English (`/mnt/project-files/matrix/v2/data/text/<Book>.json`, verse key "c.v" → [original, English]). Use the original language to settle who speaks where the English is unclear.
2. For every verse, list each quotation as the **exact substring of the English text**, copied verbatim with its punctuation, together with its class and speaker. Exclude the speech verb and the framing. A quotation that spans several verses is listed in each verse as that verse's part of it.
3. Compare your result with the draft spans in `/mnt/project-files/matrix/v2/data/speech/<Book>.json`, where they exist.
   - The draft gives character offsets [start, end, class] into the English string.
   - The deuterocanon has no draft.
   - The draft is not evidence. Where you differ, your reading of the text decides.
4. Where the text itself genuinely leaves the speaker unclear, do not guess. Leave the quotation out of `quotes`, and record it under `uncertain` with the exact substring and a reason that states what in the text leaves it open. A speaker that is unnamed but evident from the dialogue turn is NOT unclear. Acts 9:5 is evident: Saul asks, Jesus answers.

## Output
Write `/mnt/project-files/matrix/speech2/out/<Book>.json`. Rewrite the file after every chapter, so that work survives an interruption. The shape is:
```
{"book":"Acts","complete":false,"chapters_done":[1,2,3],
 "verses":{"9.5":{"quotes":[{"text":"Who art thou, Lord?","class":"human","speaker":"Saul","basis":"dialogue turn: Saul is addressed in 9.4 and answers"},
                            {"text":"I am Jesus whom thou persecutest:","class":"christ","speaker":"Jesus","basis":"named in the reply"}],
                 "uncertain":[]},
           "9.1":{"quotes":[],"uncertain":[]}, ...}}
```
- **Every verse of every chapter must appear,** even with empty lists. That is the record that the verse was read.
- `basis` states in a few words how the speaker was identified:
  - "named before the speech verb";
  - "dialogue turn";
  - "oracle continues from 12.1";
  - "quotation marks in the printed text".
- After the last chapter, set `complete` to true.
- Check each substring before writing. Parse-check every file with `python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" <file>`. Also check that every `text` occurs in that verse's English string, using a small script over your own output.

## File-system rules
- `/mnt/project-files` is a network mount. Use trailing slashes on directories and never search the whole folder.
- Write only your own `out/<Book>.json` files.
- Keep scratch work in `/tmp/<your batch>/`.
- Run Python with `-I`.

## Report
Finish with:
- the books done;
- counts of quotations by class;
- the count of uncertain quotations, with three examples;
- the main places where you corrected the draft.

Write in formal prose.
