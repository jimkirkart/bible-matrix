# Final corrections after the third review

Pass 3 concept council, last corrections to the entries of the list of concepts and to the register after the third review (`/home/user/scratch/review-list/third.md`). Assignment: `/home/user/tools/council/correct3.md`, with the brief (`instructions/pass3/BRIEF-concept-council.md`), `correct-w03.md` and `correct2-w03.md`, read in full. Clone `/home/user/analysts/council-g03`, branch pass3, pulled with rebase before the work (fast-forward to 4de1022).

At the start I prayed, in the name of Jesus and with thanksgiving, for wisdom and for the guidance of the Holy Spirit, that these corrections be made without error and with reverence for His word.

## The reading applied

Where a first-stage entry only reports a book analyst's placement, the member does not adopt it, and no member judged any pair of entries of the two units in the joint stage, the placement is not a relation of the unit. It is removed from Belongs to and Contains at both ends and stated under Open disagreements at both ends, naming the entry that reports it and saying that the member does not adopt it. Where a member did judge the pair, the relation is kept and tagged by the rule.

The joint-stage judgements were checked in `joint/gNN-relations.jsonl` for every pair of entries of the two units in each case (units' entries from `council-joint/entry-to-unit.json`). The cases:

1. U0161 / U0283 (finding M1): g03-gentiles' Contains reports the Jonah record's placement of Nineveh's turning; g03-turning (in U0161) names g03-gentiles as related only and has Belongs to "None"; no member judged any pair of the two units. Removed at the U0161 end; already absent at the U0283 end; stated at both ends.
2. U0078 / U0283 (treated by w02 under the second review): the same sentence of g03-gentiles for the sailors' fear; g03-fear records only an overlap; no judgement. Already removed at both ends; the U0078 end stated it; now also stated at the U0283 end.
3. U0067 / U0125 (treated by w02): g11.031's Contains reports the Mark analyst's placement of the oneness of God; g11 keeps it open (g11.031, Open disagreements (2)); no judgement. Already absent at both ends; the U0125 end's statement is rewritten to name g11.031 as the entry that reports it and to say that the member does not adopt it.
4. U0077 / U0347 (treated by w02; finding m2): g04.29.3's and g04.30.1's fields report the Habakkuk record's placement; g04 records an overlap only; no judgement. Removed at the U0347 end; stated at both ends.
5. U0742 / U0869 (finding m3): g11.088's Contains reports the Acts analyst's "only loosely"; g11.058 does not adopt it; no judgement (g11.088 has no judgement of g09 42, and g09 none of g11.088). Removed at both ends; stated at both ends.

The case of U0254 / U0407 (m1) is not of this kind: G05-084's Contains is the member's own placement, which G05-018 contradicts; it is kept and tagged disputed.

## Findings

| Finding | Held | Change | File |
|---|---|---|---|
| M1, U0161 Belongs to U0283 `[recorded: g03-gentiles]` | Held (verified in `members/g03-entries.md`: g03-gentiles Contains; g03-turning Belongs to "None", Contains names g03-gentiles as related) | Option 1: U0283 removed from U0161's Belongs to; the sentence "U0283 stands under Belongs to only because …" removed; a new Open-disagreements item "Relation to U0283" added. At the other end, a new Open-disagreements item in U0283 states the relations to U0161 and U0078 as reported by g03-gentiles and not adopted. | `list/w03-entries.md` (U0161); `list/w05-entries.md` (U0283) |
| m1, U0254/U0407 tagged differently | Held (G05-084 Contains names G05-018; G05-018 Belongs to "G05-013. Related to G05-084") | U0254 Contains: "U0407 … [disputed: G05-084; G05-018]"; its Open-disagreements item 9 now says the relation is tagged disputed and is not decided, and that no member judged the pair. | `list/w04-entries.md` (U0254) |
| m2, U0347 Contains U0077 | Held (no joint-stage judgement between any entry of U0347 and of U0077) | U0347 Contains "None."; the writer's note rewritten as Open-disagreements item 1, "Relation to U0077", stating the report and that g04 does not adopt it. | `list/w06-entries.md` (U0347) |
| m3, U0869/U0742 kept against U0067/U0125 | Held | U0742 removed from U0869's Contains and U0869 from U0742's Belongs to ("None."); item (c) in U0869 and the g11.058 item in U0742 now say it is named there only and not decided. U0125's statement of the U0067 case made explicit (case 3 above). | `list/w12-entries.md` (U0869); `list/w11-entries.md` (U0742); `list/w03-entries.md` (U0125) |
| m4, former ESV name of U0168 in 3 places | Held (U0168's heading is "Put the evil away from among you") | "U0168 Put the evil away from among you" in U0012 Contains and U0065 Contains; "(g02.E057, now in U0168 Put the evil away from among you)" in U0065 Open disagreements. | `list/w01-entries.md` (U0012); `list/w02-entries.md` (U0065) |
| m5, U0281 quotation of Zeph 1:6 | Held (zephaniah `text.md` 1.6 reads «וְאֶת־הַנְּסוֹגִים מֵאַחֲרֵי יְהוָה») | The member's words kept; "(the text reads «וְאֶת־הַנְּסוֹגִים»)" added after the quotation. | `list/w05-entries.md` (U0281) |
| m6, U0040 ESV rendering of 1 Kgs 3:2 | Held (the same words were replaced in U0402 by w06) | "'because there was no house built unto the name' (KJV)". | `list/w01-entries.md` (U0040) |
| m7, opening of the list | Left, as the assignment directs (corrected in the opening of the assembled list) | None | — |
| m8, opening of the list | Left, as the assignment directs | None | — |
| m9, register J-29 | Held (the quoted words are from 1Cor.P3.H15 itself) | "(from the record itself; R03-036 restates it as below)" added after the quotation in "What would settle it". | `register.md` (J-29) |

Nothing was changed in the members' files, the relations files or the three parts of the register (`register/r01-register.md`, `r02-register.md`, `r03-register.md`). No disagreement was decided and no unit divided.

## What remains

- The assembled list (`concept-list.md`, `concept-list-outline.md`) is not re-set here. Once the build scripts are run on these entries, U0161's full entry leaves 114.1 (beneath U0283); by the review's test it stands beneath U0077. The edges U0869 > U0742, U0347 > U0077 and U0254 > U0407's "named" tag change in the list accordingly.
- m7 and m8 are corrected in the opening of the list.

At the close I gave thanks to the Lord and asked, in the name of Jesus, that what is true in these corrections serve the faithful keeping of His word and that any error in them be found and corrected.
