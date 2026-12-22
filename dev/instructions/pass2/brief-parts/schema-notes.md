# Brief part: corrections to the Pass 1 schema for Pass 2

Status: approved by jim (2026-12-12, review https://claude.ai/artifact/8zrZdS7fo8EtBihAhe7eX4, findings C1-C11). Pass 2 analysts reconcile each passage against the Pass 1 schema in /mnt/project-files/matrix/BRIEF-pass1-v2.md. That file is kept unchanged as the record of what Pass 1 analysts received. Where it, NTNOTE.txt, DCNOTE.txt or TAGBRIEF.md differ from this part, this part governs in Pass 2. The fields themselves are unchanged; only examples and pre-set classifications are removed.

1. Later traditions (replaces Pass 1 rule 1, second sentence). Do not read any later tradition into the text, whether Jewish or Christian, confessional or critical, ancient or modern, including source-critical labels. A later text that itself quotes or interprets an earlier one is recorded as that later text's claim, with a link.

2. `topics` (replaces rule 11; no examples are given). One to five lowercase English nouns naming what the passage concerns, each the plainest rendering of a word or thing the passage itself names. Use no tag the passage does not name or depict. Reuse your own earlier tags rather than synonyms.

3. `keyTerms` (replaces rule 12; no examples are given). One to four significant original-language words of the passage, in dictionary form, each with its sense in this context: {"lemma":"<dictionary form>","gloss":"<sense in this context>"}. Choose the words that carry the claim.

4. `priority` gradation (replaces the examples in rule 3). "gradation": a formal grading of degree that states no importance, such as a noun joined to its own plural or a superlative of quality.

5. Speakers. The speaker type for Jesus is `jesus` (Pass 1 `christ`). `other_being` = a speaker that the text itself presents as neither human nor God. Classify every speaker by what the text says of that speaker; where the text leaves the speaker's nature open, record that in `ambiguity`. Render names and titles as the text has them. No speaker is classified in advance by the brief. These labels are metadata used for the speaker record and the colouring of quoted speech; they never alter the original text or any translation.

6. Examples in the schema. All sample ids, references and external-evidence examples are replaced by placeholders: id "<Book>.<c>.<v>a"; link {"ref":"<Book>.<c>.<v>", ...}; metaCandidate "<name of artefact or text> (<point on which it bears>)".

7. Deuterocanon, 1 Enoch, Jubilees and 2 Esdras (corrections to DCNOTE.txt). Record a link wherever the text quotes, retells or explicitly refers to another passage; no sample relations are given. 2 Esdras is read as it stands in the edition named; questions of its composition belong to the authorship record and are not part of the reading. Speakers, including angels and seers, are classified by what the text itself says of them, under the general definitions in item 5.

8. `subject` (addition). The categories are unchanged, with one added: `other`, used with a short note where none of the existing categories fits honestly.
