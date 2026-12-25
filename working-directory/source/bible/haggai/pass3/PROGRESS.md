# Haggai Pass 3: progress

Analyst: claude-opus-5.5. Date: 2026-12-25. Branch: `pass3-haggai`.

## State

All steps of the book-analyst brief are done for the whole book (Hag 1.1-2.23, nine passages, four sections). Nothing is sampled or left for later within this book.

| Step | State | File | Records |
|---|---|---|---|
| Prayer at the start | done | notes/2026-12-25-claude-opus-5.5.md | |
| 1. Reading the book | done | notes/2026-12-25-claude-opus-5.5.md | |
| 2. Structure | done | structure.jsonl | 14 |
| 3. Expressions | done | expressions.jsonl | 60 (49 expressions, 8 titles, 3 images) |
| 3. Concepts | done | concepts.jsonl | 18 |
| 3. Subjects | done | subjects.jsonl | 14 (book, 4 sections, 9 passages) |
| 4. Links | done | links.jsonl | 44 (1 holds record, 1 direction note, 11 completed, 3 corrected, 1 retyped, 2 downgraded, 4 removed and handed on, 21 added) |
| 5. Word senses | done | word-senses.jsonl | 34 |
| 6. Synopses | done | synopses.jsonl | 15 |
| 7. Corrections | done | corrections.jsonl | 10 |
| Running log | done | running-log.md | 20 entries |
| Prayer at the close | done | notes/2026-12-25-claude-opus-5.5.md | |

All 25 Pass 2 links are accounted for (held, completed, corrected, retyped, downgraded or removed). Every quoted span in every record was checked against the edition text by script after Unicode normalization; no failures remain.

## Handed to other analysts

- Links into Zechariah (Hag 2.1b>L4 Zech 8.9; Hag 2.15b>L2 Zech 4.8): contemporaneous book, removed here and handed to the Zechariah analyst.
- Links into Ezra (Hag 1.12b>L0 Ezra 1.5; Hag 2.1b>L1 Ezra 3.12): later book, removed here and handed to the Ezra analyst.

## Open questions

Listed in running-log.md and in the undecided word-senses records: the attachment of 1.15; the direction of וָמָעְלָה (2.15, 2.18); whether 2.18's day is the founding day; כָּבוֹד in 2.7 and 2.9; the syntax of אֶת־הַדָּבָר (2.5); מִהְיוֹתָם (2.16); the cause of uncleanness and the referent of שָׁם (2.14); the singular כִּסֵּא מַמְלָכוֹת (2.22); Zerubbabel's father (1 Chr 3.19); סָפוּן (1.4); direction of links into overlapping books.

## To resume

- Clone: `/home/user/analysts/haggai` (sparse, branch `pass3-haggai`).
- Helper scripts, outside the repository: `/home/user/analysts/haggai-tools/` (common.py for span checks; b_*.py write each jsonl file).
