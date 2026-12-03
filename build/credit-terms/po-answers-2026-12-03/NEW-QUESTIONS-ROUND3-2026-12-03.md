# Credit Terms — round 3 questions after PRD v12 (3 Dec 2026)

**No new question.** Numbering would start at 23; nothing needs it.

Checked (Rule 144): PRD v12 (Confluence 963346440 version 12, Chris Ward, 3 Dec 2026 13:59Z) against the engineering plan (revised 1 Dec 2026)
and against all 22 answers.
- S3-R9 (v12): an accent-only match with any term gets "A term called {existing name} already exists." — now the same as the plan (D30, ADD-3).
- S3-R7 (v12): another user's open app lists a new term only after a page reload — now the same as the plan (`useCreditTermsQuery`
  cached for the session; the creating user's own change refreshes the list).
- S9-R1 (v12): "balance" is the amount owed SV-9493 uses — now the same as the plan (D6).
- Answers: v12 agrees with answers 20–22. Answer 18 ("After that user reloads or reopens the screen") is superseded by answer 21 and v12
  (reload only); the later answer wins (Rule 32), no question.

Design (canvas version 1796303444-b88a, read 3 Dec 2026): fixed for answers 1, 2 and 11. The New credit term board's caption still reads "No
sentence shows while a field is invalid." and "Errors show only after a field is touched or Create is pressed" (answers 3 and 4 chose the PRD;
those are settled by the PO's ruling, so no question: Rule 130 closes a difference by a ruling). Reported to the QA lead for the designer.
