# Ship To: what PRD v24 leaves unclear (8 Dec 2026)

Sources: PRD Confluence 1044676610 v24 (8 Dec 2026 13:07 UTC, Chris Ward, "Dipesh tech plan questions: credit rows, toasts, same name"),
Chris Ward's answers of 8 Dec (26 (a); 4 changed to (b)). Diff v23 to v24: `sources/PRD-DIFF-v23-to-v24-2026-12-08.txt`.

## Does v24 match the 8 Dec answers?
| Answer | In PRD v24? | Matches? |
|---|---|---|
| 26 (a): no toast when the tax stays the same | S9-R4, S9-R5 ("and the document's tax changes"), new S9-N4 | Yes |
| 26 note: Change Customer shows no tax toast, even when the tax changes | New S9-N5 | Yes |
| 4 (b): invoice rows plus the earlier invoice's credit row, blank Ship To | S12-R4 | Yes, word for word |

Also new in v24 and not in any answer: S3-N6 "Name already used" (two saved addresses of one customer cannot share a Name), with a
section 8 row and the server's message list. It is clear for addresses that save at once; one point below is not.

## One question for Chris Ward (to the QA lead first, Rule 139)

**Q1. "Name already used": does it also apply to an address that is not saved yet, or to a one-off address?**
- What it is about: S3-N6 says "A Name that another saved address of this customer already has shows "Name already used" under Name and
  is not saved." In New Customer, Edit Customer and the asset window an added address is held until the window's Save (S1-R6, S7-R5), and
  on a work order an unticked address is a one-off for that document only (S5-R5). S3-N6 names only saved addresses.
- Why it needs a decision: a tester who adds two held addresses with the same Name in Edit Customer, or types a one-off whose Name matches
  a saved address, cannot tell whether a refusal is a pass or a fail. The tech plan already checks the duplicate-address rule (S3-N3)
  against held addresses too (our case 10005883 follows it), but says nothing about Names.
- Options:
  (a) **Held addresses count, one-offs do not (our suggestion):** a second held address with a Name already used (saved or held) shows
      "Name already used" when it is added; a one-off address may use any Name, since it never joins the customer's saved addresses.
  (b) Only addresses already saved count: two held addresses may share a Name until the window's Save, which then refuses; one-offs are
      free.
  (c) Something else (please say).
- Recommendation: (a), because it matches how the duplicate-address check already treats held addresses, so the user sees the problem
  while the Add Address window is still open, and a one-off is not part of the customer's list.
- Cases: no case is held on it. The three new "Name already used" cases (ST-S3-38, ST-S3-39, ST-S6-30) use the work order Customer card,
  where the address saves at once, so they do not depend on the answer. Cases for held and one-off addresses are written after it.
