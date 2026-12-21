# Path map — W8 "What must not change" (PO and Receiving, 21 Dec 2026)

Rule 147 (18 Dec 2026 amendment): every existing dialog, confirmation, message and tooltip on each flow this folder touches, and which W8 draft
opens, confirms or cancels it. Dialog words are quoted from the PRD (section 8 or the requirement named). "—" = covered by another worker's story folder, not W8.

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Delete a part on a placed vendor order | "This part is on PO [number], ordered from [vendor]. Deleting it removes its PO line, and the PO too if nothing else is left on it. Are you sure you want to delete this part?" | S5-R20, §8 | PR-INV-019 | PR-INV-019, PR-INV-019-2 | PR-INV-019-3 |
| Delete a line with parts on a placed order | "This line has parts on a placed vendor order. Deleting it removes their PO lines, and any PO left with nothing on it. Are you sure you want to delete this line? This cannot be undone." | S5-R20, §8 | PR-INV-019-4 | PR-INV-019-4 | — |
| Delete a work order | Plain delete confirmation | S5-R7 | PR-INV-017, PR-INV-017-2, PR-INV-018 (held) | PR-INV-017, PR-INV-018 (held) | — |
| Delete a work order with received parts | Refusal message (wording from the "before" screenshot) | INV-17 (silence) | PR-INV-017-2 | — | — |
| Short receipt (old Delivery status prompt) | Removed; replaced by Cancel | S5-R5, S5-R6 | PR-INV-091 (held, W8-Q5) | — | PR-INV-020, PR-INV-020-2 (Cancel offered instead of Remove Item) |
| Receive more than ordered | Confirmation before saving | S6-R9 | PR-INV-087 | PR-INV-087 | — |
| Receive Later (arrow beside Receive) | "Receive Later" menu | S16-R14, S8-R4 | PR-INV-040, PR-INV-041-2 | PR-INV-041-2 | PR-INV-040-2 (not offered), PR-INV-040-3 (setting off) |
| Complete work order with an unreceived part | Completion blocked / completion window | S8-R4 | PR-INV-041, PR-INV-041-3 | PR-INV-041-2 | — |
| Receive cost change | Notice "Updating the cost also updates the sell price to keep the margin." | S9-R1, §8 | PR-INV-043 (held, W8-Q1) | PR-INV-043 | — |
| Create Return with a restocking fee | Create Return page totals | S7-R8, review OQ-42 | PR-INV-096 | — | — |
| Receive on an invoiced work order (two tabs) | "The cost of part [part number] can't be changed because its work order is invoiced or paid. Reload the page and try again." | S9-R30, §8 | PR-INV-045 | — (nothing saves) | PR-INV-045 |
| New inventory part with a number already used | "[number] already exists at this location." | S14-N3, §8 | PR-INV-067 | — | PR-INV-067 |
| New inventory part matching an inactive part | Inactive-part message (wording from the "before" screenshot) | S14-N3 | PR-INV-067-2 | — | — |
| Edit Vendor Invoice save | "Vendor Invoice [invoice number] saved." | S13-R16, §8 | PR-INV-029-2, PR-INV-029-3, PR-INV-048, PR-INV-048-2, PR-INV-049-2 | same | — |
| Edit Vendor Invoice on a paid invoice | Tooltip "A delivery has already been paid. Delete payment before editing." | S13-R16 | PR-INV-061, PR-INV-061-3 | — | — |
| Edit Vendor Invoice in a closed period | Tooltip "This transaction is in a closed accounting period." | S13-R16 | PR-INV-061-2 | — | — |
| Locked part number on Receive Parts | Read-only text with a tooltip giving the first reason | S14-R1 | PR-INV-065, PR-INV-065-2 | — | — |
| PO list Vendor cell | Tooltip listing every vendor ("Napa +1") | S15-R20 | PR-INV-069 | — | — |
| Remove Item / Delete PO | Confirmations | S16-R2, S5-R13 | PR-INV-077 (not offered without Vendor and order management › Delete) | — | — |
| Cancel the rest of a line | Cancel offered instead of Remove Item (its confirmation is in the Story 5 folder) | S5-R5 | PR-INV-020, PR-INV-020-2 | — | — |
| Vendor payment applying a credit | Payment window | S13-R16 | PR-INV-060, PR-INV-064-2 | PR-INV-060, PR-INV-064-2 | — |
| QuickBooks / Accounting Hub posting | No dialog; automatic post | S18-R1 | PR-INV-078, PR-INV-078-2 | — | PR-INV-081 (bookkeeping off) |
| Accounting Hub send failure | Unknown (no source) | — | PR-INV-080 (held, W8-Q2) | — | — |
| New PO "Save as Draft" confirmation / duplicate vendor invoice number | Covered by the Story 3 and 13 folders | S3-R14, S13-R4 | — | — | — |
| Inventory PO with no vendor | Tooltip "Choose a vendor for this PO first." | S6-R15 | PR-INV-083 | — | — |
| Complete the last line with a part still waiting (Require Receiving on) | Completion-blocked message, as before | S8-R4, change log v0.82 | PR-INV-041, PR-INV-093 | — | — |

## Timing (check 6) and silent failure (check 7)
- Act before a save finishes / two tabs: PR-INV-045 (receipt saved after the work order is invoiced in another tab → refused, nothing saved).
- Silent failure: PR-INV-080 (held, W8-Q2, Accounting Hub), PR-INV-081 (nothing sent with bookkeeping off, control: other bills still listed). QuickBooks failure itself is Story 17 (INV-79, INV-82, COVERED-BY-NEW).
