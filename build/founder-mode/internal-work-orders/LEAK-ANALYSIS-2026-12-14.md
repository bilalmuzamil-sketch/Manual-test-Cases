# Internal Work Orders — why SV-14088, SV-14111 and SV-14094 leaked (14 Dec 2026)

Asked by the QA lead on 14 Dec 2026. Evidence: our 702 case bodies (`applied/C*-after.json`, scanned by script) and PRD v1.4
(`sources/CONFLUENCE-942243841-v1.4-read-2026-11-14.md`). All three tickets say "found in exploratory testing; no TMS case covers this."

| Ticket | What leaked | Nearest case of ours | Why it did not catch it | Kind of gap |
|---|---|---|---|---|
| SV-14088 | Change Customer to the SAME customer shows raw error toasts "Nothing To Update Error…" / "Error updating customer" | C1112458 checks only that Change Customer is disabled (deposit, invoiced); every other Change Customer case goes from customer A to customer B | We never tried the "nothing changed" input: confirming the dialog with the value that is already there. Also it happens with the setting off, so it was an old bug that our "behaves as before" case did not exercise | Missing edge case (no-op save) |
| SV-14111 | After the Internal flag is removed, an internal work order cannot be made billable again (the only workaround breaks the asset link and clears the Authorizer) | C1111857, C1111859, C1112071 check that the work orders "stay internal" (PRD S1-R12, S1-E1) — and they would PASS | The cases tested exactly what the PRD said. Nobody asked "how does a shop undo this?" The PRD made it a one-way door and we did not question it | Requirement gap we should have raised as a PO question |
| SV-14094 | Print Work Order prints "Invoiced" on a closed internal or no-charge work order | C1112309 prints an internal work order in status **Approved** | We printed only in the state that existed before the feature. The feature's new state (Closed) was never printed. The PRD's Key Decision says "every screen, list filter, report and the Open API show it as Closed" and rejects "showing the status as Invoiced", while S2-R4 says the shop-floor print is unchanged — that tension was not sent to the PO | Surface missed in a cross-surface label change + an unraised PRD contradiction |

## Lessons (proposed, not recorded — Rule 72)
1. **No-op input.** For every dialog that saves a value: confirm it with the value already saved, and with nothing changed. Expect no error and no change.
2. **Every one-way door gets a PO question.** For every state change the feature adds (flag on/off, internal/billable, convert, close), list the way back. If the source gives none, ask the PO before writing cases, and add a case for the "undo" path the PO names.
3. **A new status or label is traced to every surface in every new state.** When a source says "every screen shows X", build the surface list (screens, lists, filters, reports, print, PDF, email, portal, export, API) and test each one in the NEW state (here: Closed), not only in the states that existed before. Rule 40 already says this; this case shows it must cover print/PDF outputs and the new state explicitly.
4. **"Unchanged" statements are tested in the new states too.** "Print Work Order is unchanged" must be checked on a work order in each state the feature introduces.
5. **A Key Decision that conflicts with a requirement goes on the PO sheet** (same spirit as Rule 144), even when one side looks clear.
