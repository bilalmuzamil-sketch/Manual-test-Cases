# Setup notes — W1 (Stories 1 and 2), PO and Receiving, 21 Dec 2026

How to set up the data the W1 drafts need. This is for a Claude session or the QA team; manual testers read only the case. There are no secrets here. Recipes come from `build/APP-ACTIONS-PLAYBOOK.md` (lines 418–470, 536–548, 2186–2200, 3109–3135) and the PRD. They have **not** been run against a PO and Receiving build, because no QA build exists yet.

## 1. Naming

- Every record a draft uses starts with the draft's own prefix: the key without the zero padding (key PR-S1-03 → "PR-S1-3 Vendor", "PR-S1-3-HOSE"). This keeps the records unique and easy to search. Typing the prefix in Tasks Search lists only that draft's records.
- Part numbers are typed as free text in the form `<prefix>-<WORD>`. Descriptions use `<prefix> <Word>`.
- Throwaway data also carries `ZZAUTOTEST` where a free note field exists (playbook rule).

## 2. Shared settings (written as "Make sure …" in the drafts)

| Setting | Where | Drafts |
|---|---|---|
| Require Ordering Parts on / off | Settings → Work Orders | on: most drafts; off: PR-S1-06, PR-S1-07, PR-S1-37 |
| Require Receiving Parts Before Completion off | Settings → Work Orders | PR-S1-14, PR-S1-15, PR-S2-23, PR-S2-24 (so an invoice can be made while a part is still on order) |
| Pricing matrix row: $120.00 cost → 50% markup | Settings → PARTS → Pricing | PR-S1-70, PR-S1-71 |

Turn each setting back afterwards.

## 3. Record recipes

- **Vendor:** Parts → Vendors → New Vendor → Name → Save & Close (playbook line 1781).
- **Work order with a part:** New → customer → asset → Save → New Line; leave "Line Approved" unchecked for a line awaiting approval → add the vendor part (part number, description, quantity, vendor, cost, sell price as the draft states) → Save & Close. Approve a line with the line's Approve button.
- **Requested vs Quoted:** a part on an unapproved line is Requested while it lacks a description, quantity or sell price, and Quoted once it has all three ($0.00 sell price counts) (S1-R17).
- **Estimate:** a work order in Estimate status (playbook line 1465).
- **Part sale:** Part Sales → New → customer → add the vendor part → authorize.
- **Ordered part:** on the work order, the part row's blue Order button (S4-R15), or Order on the Tasks Auth To Order row.
- **Receive Later:** the caret on the work order part's Receive button → Receive Later (needs Work orders → Receive later).
- **Partly received:** Tasks Receive tab → Receive on the row → vendor invoice number → receive fewer than ordered → save.
- **Inventory part:** Parts → Inventory → New Inventory Part; set Min, Max, vendor, cost and default bin in Edit Inventory Part. Inactive: the part's active switch off. Untracked at this location: tracking off for the location (Part Lifecycle keeps Min/Max/bin).
- **Negative Total Qty (PR-S2-26):** put the inventory part on an approved work order line and pick it while its bin quantity is 0.
- **On order:** a placed inventory PO (New PO → vendor → Add Part, Destination Inventory → Save & Close) that is not received.
- **On draft PO:** New PO → vendor → part → Save as Draft. A Draft line on a placed PO: PO detail → Add Part (S2-R4).
- **Parts Missing PO:** New PO → vendor → Save as Draft → PO detail → Order with no lines (S4-R13).
- **Reserved empty PO:** New PO → Save as Draft with no vendor and no parts (S3-R15).
- **Invoice a work order:** Create Invoice on the work order. To reverse it afterwards: Finance tab → invoice ⋮ → Reverse.
- **Package size (PR-S2-56):** inventory part with Items Per Package 12.
- **New location (PR-S2-44, PR-S1-141):** a location with no records. The playbook has no recipe for adding a location; confirm the path before use.
- **Second user (PR-S1-125, PR-S1-126, PR-S2-07, PR-S2-08, PR-S2-12):** a role with the same permissions, signed in in a second browser profile.

## 4. Drafts that need time or advance data

- **Overdue (PR-S1-34 … PR-S1-41):** order the parts 10, 11 or 21 calendar days before the test day, counted in the location's time zone. PR-S1-36 also needs the line approved 12 days ahead and ordered 3 days ahead. These cannot be back-dated from the screens, so the data is made in advance.
- **Staging folder ("To be Run On Staging", Rules 149 and 151):** the four drafts below need records made **on staging before the PO and Receiving feature is deployed there**. A Claude session makes them, records the record numbers, takes "before" screenshots and attaches both to the case:
  - PR-S1-42 — a work order part ordered at least 11 days before the deployment and still waiting (release-day Overdue clock, S15-R10).
  - PR-S1-53 — two parts put on Auth To Order before the deployment, updated at known different times (release-time sort, S1-R24).
  - PR-S1-133 — a part ordered by user "PR-S1-133 Orderer" before the deployment, plus a part never quoted, ordered or received (assignee back-fill, S1-R22).
  - PR-S1-139 — note the deployment date (New pill, S1-R41; held on a PO question).

## 5. Large data sets

- PR-S1-43, PR-S1-44, PR-S1-46: 51 work orders (or 50 vendors and 51 work orders). Make them in bulk with the seeding kit (`build/skills/20-FEATURE-DATA-SEEDING.md`, scaffold `scaffold_seeding.py po-receiving "PO and Receiving"`).
- PR-S1-45, PR-S2-60: one work order with 60 part lines. PR-S1-68, PR-S2-46: one work order with 30 lines.

## 6. Open points that block setup

None for the runnable drafts. Held drafts wait on the PO questions in `PO-QUESTIONS-W1.md`.
