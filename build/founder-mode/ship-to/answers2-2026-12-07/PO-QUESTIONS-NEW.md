# Ship To: new question after PRD version 23 (7 Dec 2026), worker D draft

Draft only: nothing added to the question page. Numbered on from 25 (Rule 131). Checked against PRD v23 (read in full), Chris's answers 1-25 and
the tech plan; no source we hold settles it (Skill 07 §6.0). Rule 144: it is also a tech-plan-vs-PRD wording difference (plan §5 "tax_change is
`null` when the document's tax didn't move").

Everything else in version 23 matches answers 16-25 word for word in meaning (16 → S6-N1, 17 → S9-R4/S9-R5/S9-N3, 18 → S11-R2, 19 → S9-R3 and
Key Decisions, 20 → S1-N1, 21 → S3-R11, 23 → S4-N1, 25 → S7-R10; 22 keeps S3-R8 unchanged, as answered; 24 is a tech-plan update). No other
question.

## 26 · Story 9 (the document's tax): a toast when the pick leaves the tax as it was

**Question:** When picking "This customer" or a Ship To leaves the document's tax exactly as it was, does a tax toast show?

- **(a) No toast when the tax stays the same** (suggested): the toast shows only when the pick moves the tax, as §8 says ("Ship To change moved
  the tax") and as the tech plan builds. Why: a toast that says the tax changed when it did not would mislead the user.
- (b) Yes: "Tax changed back to your usual tax." on every pick of "This customer" or a Ship To with no tax (S9-R5 "Whenever ..."), and
  "Tax changed to [tax] ([rate]%)." on every pick of a Ship To with a tax (S9-R4), even when the tax stays the same.
- (c) Something else (please say).

**What we know today:** Version 23 S9-R5: "Whenever the tax falls back (picking "This customer" or a Ship To with no tax of its own), the toast
reads "Tax changed back to your usual tax."" S9-R4: "When a Ship To change applies that Ship To's own tax, a success toast reads "Tax changed
to [tax name] ([rate]%)."" §8 User Feedback, Toast row: trigger "Ship To change moved the tax". Tech plan §5: "`tax_change` is `null` when
the document's tax didn't move". Example: customer "Rivet Haulage" has Taxes "PST (7%)", the location's tax is GST 5%, a work order with $100.00
of parts is on "This customer" ($7.00 tax). Picking the saved address "Plain Yard" (Taxes "Default Tax Settings") leaves the tax at PST $7.00:
with (a) no toast shows, with (b) "Tax changed back to your usual tax." shows. Second example: the work order is on "Yard A" (HST 12%) and
"Yard B" (also HST 12%) is picked: with (a) no toast, with (b) "Tax changed to HST (12%).".

**Where:** PRD v23 S9-R4, S9-R5, S9-N3, §8 Toast row; tech plan §5 (change endpoint).

**Held case:** new ST-S9-16 (the toast part split from 10005706, which keeps its tax check and is not held).

```json
{"n": 26, "story": "Story 9 (the document's tax)", "title": "A toast when the pick leaves the tax as it was",
 "stem": "When picking \"This customer\" or a Ship To leaves the document's tax exactly as it was, does a tax toast show?",
 "options": [{"k": "a", "t": "No toast when the tax stays the same: the toast shows only when the pick moves the tax, as §8 (\"Ship To change moved the tax\") and the tech plan say.", "rec": true, "why": "a toast saying the tax changed when it did not would mislead the user"},
             {"k": "b", "t": "Yes: \"Tax changed back to your usual tax.\" on every pick of \"This customer\" or a Ship To with no tax (S9-R5), and \"Tax changed to [tax] ([rate]%).\" on every pick of a Ship To with a tax (S9-R4), even when the tax stays the same.", "rec": false, "why": ""},
             {"k": "c", "t": "Something else (please say).", "rec": false, "why": ""}],
 "context": "Version 23 S9-R5: \"Whenever the tax falls back (picking \"This customer\" or a Ship To with no tax of its own), the toast reads \"Tax changed back to your usual tax.\"\" §8 Toast row: trigger \"Ship To change moved the tax\". Tech plan §5: tax_change is null when the document's tax didn't move. Example: customer on PST (7%), work order on \"This customer\" ($7.00 tax on $100.00); picking \"Plain Yard\" (Default Tax Settings) leaves PST $7.00: (a) no toast, (b) the usual-tax toast.",
 "where": "PRD v23 S9-R4, S9-R5, S9-N3, §8; tech plan §5", "held_cases": ["ST-S9-16 (new)"], "waiting": 1, "area": "Ship To", "pictures": []}
```
