# SV-13949 — Accept delivery books the cost layer on the part it stocked (18 Dec 2026)

Mode: API mode (QA lead), no recording, no technical section. Fix PR #4892 (merge 4bbd9c4b35, 12 Dec) — on staging build
v26.50.3-4c1633a (contains the merge), NOT on production v26.50.3-108db2b (checked with `git merge-base --is-ancestor`).

## How a user reaches the bug (read from the fix's own code + the screen)
Purchase order → Add Order Item → pick inventory part A (the screen sends `part_id`) → later pencil **Edit Order Item** →
pick part B's number → Save. `change-item` sends no `part_id`, so the line stays linked to A while its number is B's.
Receive (purchase order page → **Receive** → `POST /api/inventory/orders/accept`): the stock goes to B (resolved by number);
before the fix the line kept A, so the delivery line, cost layer and cost update went to A (or nowhere if A was deleted).

**Own setup mistake, caught before any verdict:** the first seeds created the PO line with `items[].id` — the create
endpoint links a part only through `part_id`, so those lines were typed lines and stocked B correctly on BOTH builds
(runs E/F, F on prod). Re-seeded with `part_id` (what the screen sends when you pick a part). Only runs J–P count.

## Variant matrix (every cell observed; values read on the Inventory screen + `GET /api/inventory/parts`)
Parts created per run: A (cost $5, qty 0), B (cost $7, qty 0); line received 1 at $25.

| # | Case | Production (no fix) | Staging (fix) | Verdict |
|---|---|---|---|---|
| 1 | line picked as A, edited to B's number (runs J, M) | A: 0 @ **$25.00**; B: **1 @ $7.00** — stock and cost on different parts | A: 0 @ $5.00; B: **1 @ $25.00** | PASSED |
| 2 | as 1, and part A deleted on screen (Inventory → part → Delete Part) before receiving (run K) | B: 1 @ **$7.00** (cost booked nowhere); Sentry SHOPVIEW-API-2Y8 event 628ec7ae0b384519a186d4d1b7051ac7 at 11:16:28Z, production, release v26.50.3 | B: **1 @ $25.00** | PASSED |
| 3 | normal receive, line picked as A, not edited (run L) | A: 1 @ $25.00 | A: 1 @ $25.00 | PASSED (as before) |
| 4 | part with a core charge: C (cost $9, core $3) + its core line, received with an A line (run P, staging) | — | C: 1 @ $9.00, same core part 12ec233b, core: 1 @ $3.00; one C row (no duplicate) | PASSED |
| 5 | vendor invoice amount | — | $25.00 + $3.00 tax = $28.00 on the delivery page | PASSED |

Data: prod PO I1-39 (ZZ49M569-A/-B), I1-36 (ZZ13949J97445), I1-37 (K, A deleted), I1-38 (L); staging PO I4-9 (ZZ49M656),
I4-6 (J), I4-7 (K), I4-8 (L), I4-12 (P, ZZ49C895). Logs: ev/prod-*.log, ev/staging-*.log.

## Not buildable on screen (covered by the developer's automated tests)
- **A part line linked to a core part:** the purchase order part picker offers only the main part and its library entry,
  never the core (tried ZZ49C895 on staging: options "…ZZ49C895 Inventory…", "…ZZ49C895 Part Library…").
- **A core filed on a part's own entry / two lines on an entry holding only such a core:** the fix's own code calls this
  "legacy data, from before a core had an entry of its own (CorePartModifier moves one there when its part is saved)".

## Surfaces opened (Rule 119)
Inventory list (Total Qty, Avg Cost) for A and B before and after; purchase order page (line before/after edit); receive
screen; delivery / vendor invoice page; Sentry issue SHOPVIEW-API-2Y8. Sums: A+B stock = 1 received; invoice items + tax = total.

## Annotation check (Rule 131)
2 pictures (ev/SV-13949_before-after.png, ev/SV-13949_step-edit-line.png), 9 marks, 9 full-size review crops viewed
(ev2/review/*), all clean. **Checker gap found and fixed this pass:** a field filled with exactly RGB 242 was not counted
as a fill, so a box drawn INSIDE the grey Part Number field passed; `annotate_exact.py` now counts lum < 246 as a fill
(page backgrounds ~250 stay blank); the picture was redrawn with the box around the whole field.

Test data left in place (no cleanup per ruling): ZZ49*/ZZ13949* parts and POs on staging US Location and production Truck Hill 1.

## Posted (18 Dec 2026)
Comment **84013** (OVERALL QA STATUS: PASSED, 5 of 5). Pre-post gate 11:29:50Z: staging v26.50.3-4c1633a / production
v26.50.3-108db2b, both unchanged since the runs; ticket still TESTING STAGE with 1 comment; QA Assignee empty. Read back:
first line PASSED, 2 attachments 66329 (before-after, 416119 B) + 66330 (step, 72206 B) in that order, 5 table rows; no
technical section, no recording (QA lead's batch defaults). Then label QAcomplete, QA Assignee Bilal Muzamil,
transition 9 → Ready for Production (re-read: all three confirmed).
Learning check: playbook §BM (PO line edit keeps the old part link; create order needs `part_id`; receive button label;
inventory delete; core not in picker), lessons row (verify the seeded state before trusting a "no bug" result), and the
annotate_exact 242-grey fix.
