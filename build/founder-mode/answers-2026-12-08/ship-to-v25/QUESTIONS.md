# Ship To: what PRD v25 leaves unclear (8 Dec 2026)

Sources: PRD Confluence 1044676610 v25 (8 Dec 2026 13:42 UTC, Chris Ward, "Bilal Q27: S3-N6 held vs one-off"); Chris Ward's answer 27 (a)
of 8 Dec. Diff v24 to v25: `ship-to/sources/PRD-DIFF-v24-to-v25-2026-12-08.txt` (S3-N6 gains one sentence, plus one change-log row).

## Does v25 match answer 27?
| Answer 27 (a) | In PRD v25 | Matches? |
|---|---|---|
| A held address (added, not saved until the window's Save) counts and is checked when it is added | S3-N6: "An address added but held until the window's Save (S1-R6, S7-R5) counts as one of the customer's addresses and is checked when it is added" | Yes |
| A one-off address may use any Name | S3-N6: "a one-off address (S5-R5) may use any Name" | Yes |

The customer page's "Ship To" window holds its address changes "as in Edit Customer (S1-R6 to S1-R8)" (S2-R6), so S3-N6's reference to
S1-R6 covers it too. Not a question.

## One question for Chris Ward (to the QA lead first, Rule 139). No case waits on it.

**Q1. Does a held Delete or a held rename free a saved address's Name before the window's Save?**
- What it is about: in Edit Customer, deleting a saved address or renaming it is also held until the window's Save (S1-R6). Example: the
  customer has a saved "Yard". The user deletes it (or renames it "Old Yard"), then, before saving Edit Customer, adds a new address named
  "Yard". v25 says a held new address counts, but it does not say whether a held Delete or rename stops the old Name counting.
- Why it needs a decision: one reading refuses the new "Yard" ("Name already used", because the saved "Yard" is still saved); the other
  allows it (the window's list no longer shows a "Yard").
- Options:
  - **(a) Recommended: the window's list as it stands counts.** A held Delete or rename frees the Name at once, so the new "Yard" is
    allowed. Why: it matches v25's rule that held changes count when they are made, and the user sees no "Yard" left in the list.
  - (b) Only what is saved counts for Delete and rename: the new "Yard" is refused until Edit Customer is saved.
  - (c) Something else.
- What follows: one new case per answer (delete, then rename), in the "Add Address and Edit Address window" folder.

## Tech plan note (Rule 144)
The tech plan copy we hold (`ship-to/sources/TECH-PLAN-Ship-To-2026-12-07.md`, read 7 Dec) predates S3-N6 (added in v24) and does not
mention Names at all. Held changes travel in the window's own save request (its D9), so a check "when it is added" also needs the
window to compare against the held addresses before that request. This is not a difference between the two documents, only something
the plan does not cover yet. Nothing goes on the sheet unless a newer tech plan says otherwise.
