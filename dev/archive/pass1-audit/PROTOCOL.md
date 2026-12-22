# Audit protocol: skeptical review of the self-testimony matrix (begun 2026-12-11)

Reviewer: thread "Audit the matrix as a skeptical teacher". Requested by jim. Read-only: nothing in matrix/ is altered.
Object audited: /mnt/project-files/matrix/v2/data (build of 2026-12-11 18:25), 12,856 entries, 6 corpora, 145 books incl. Deuterocanon, 1 Enoch, Jubilees.

## Stage A: mechanical checks over the whole matrix (scripts in audit/scripts, outputs in audit/*.json)
- mech1.py: every Hebrew verse collated with an independent clone of the Open Scriptures Hebrew Bible (WLC 4.20, github.com/openscriptures/morphhb); every OT English verse collated with the JPS 1917 digital edition (scrollmapper/bible_databases) after the matrix's own restoration rule; empty verses; chapter verse-count parity.
- mech2.py: every Greek NT verse collated with MorphGNT SBLGNT (github.com/morphgnt/sblgnt), critical signs removed; ASV verse parity per chapter; ASV verses not displayed.
- mech3.py: every entry: range validity, full verse coverage, verbatim excerpts (heb, purposes, priority), link targets exist, quoted original words in link notes present in the target (candidate list only), presence of derivation fields.
- packets.py: builds the audit packets (185 units of ~80 entries) with ORIG, ENG and independent morphology lines.

## Stage B: audit of every entry and verse
One audit agent per unit, brief audit/AUDIT-BRIEF.md, findings audit/findings/<unit>.json with a verdict for every entry. Corpora in order: Torah, Former Prophets, Latter Prophets, Writings, New Testament, Deuterocanon. Major and critical issues are spot-checked by the lead reviewer before being reported.

## Stage C: reports to jim, corpus by corpus (audit/REPORT.md)

## Terminology (jim, 2026-12-11)
"Analyst" = an agent that populated the matrix. "Auditor" = an agent of this review. jim is the reader of the findings; the word "reader" is not used for agents.

## Stage D: audit of the speaker colourisation (assigned by jim, 2026-12-11 20:59)
- Scope: every verse of every book. For each verse, auditors check the quotation boundaries, the speaker's identity, the speaker class and colour, missed speech and coloured narration. The brief is in speech/SPEECH-BRIEF.md.
- Timing: each corpus is audited only after the matrix thread publishes the reworked, context-read speaker assignment for that corpus. Packets are then built from that published build with scripts/spackets.py (about 250 verses per unit, whole chapters). Spans are shown inline as ⟦CLASS: words⟧ beside the original-language text.
- Output: speech/findings/<unit>.json. Every issue is listed, minor ones included, and every verse receives a verdict. Findings are reported to jim corpus by corpus.
