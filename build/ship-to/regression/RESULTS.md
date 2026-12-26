# Ship To: regression check before release, results (26 Dec 2026, 18:00-18:55 UTC)

Production v26.52.3-937bb3e (no Ship To) against Staging v26.52.3-6122ad8 (Ship To). Same steps, same minutes, new records with no Ship To; the words of 100+ screens and prints compared line by line (`regdiff.py`), pictures looked at. Specs: `e2e/tests/130..141-reg-*.spec.ts`. Two independent readings of the code change (backend, frontend) found no serious fault for records without a Ship To.

**Verdict: no regression found.** Differences that remain are the shop's own name, address, disclaimer, Production's automatic $50 fee, pricing tiers and the payment link switch, and the new Ship To field/column itself.

| # | Area | Result |
|---|---|---|
| A | Work order: totals, estimate and invoice, both designs, part payment | same |
| B | Reverse, invoice again; with a payment or deposit it is refused on both (Staging greys Reverse out because its organization uses AccountingHub; the refusal text is in Production's code too) | same |
| C | Tax by hand kept after a line is added and after Change Customer; tax-free; other customer's tax followed (work order and part sale) | same |
| C1 | Bill To picked, then Create Invoice at once (0, 0.15, 0.6 s) | same: while Bill To is still saving the press does nothing, on both |
| D | Part sale: page, list, invoice, credit, Counter Sale | same totals rule |
| E | Printed credit (both designs), several invoices in one PDF, Send Invoice window and send | same (payment link is a Staging setting) |
| F | Address suggestion picked: New Customer, Edit Customer, New Vendor, Edit Location (US address on Production, Canadian and US on Staging) | same: street, city, ZIP, state, country filled |
| G | New Asset, Edit Asset, VIN of another asset (same customer, other customer) | same; Production shows two extra red messages after the move, Staging none |
| H | New, Edit, Delete Customer; only the edited value changes | same; windows close without a question when nothing changed (wanted, tests 10005540, 10005542, 10005544) |
| J | Delete work order, part sale; tax in use not deletable, unused deletable; split work order, part sale | same |
| K | Phone width: work order, part sale, Finance, customer | same |
| M | Sales Tax Collected: numbers same; new Ship To column after Customer on screen and in the file, later columns move one place right | wanted |
| N | QuickBooks (Staging only) | run 70: 10007841-846 passed; new: invoice then reverse at Heavy Duty, no entry in the Unexported list, reversal 200. Las Goku refused the invoice itself (its default HST is not mapped in QuickBooks, a known set-up gap). Not opened inside QuickBooks: sign-in ended |

## Found on both sites (not caused by Ship To; 1 filed as Bug SV-15043)
1. Edit Customer: picking an address suggestion empties the Website field; Save then loses it. Production: website example.com -> empty (us location, W2h, W2i).
2. Edit Customer: Save pressed about half a second after the window opens does nothing (Production 551 ms; Staging up to ~1.2 s).

## Speed
Saving a customer: Production 1.0 s, sv15020 (same Ship To code) 0.3 s, Staging 5.5-7 s at every location, so it is Staging, not Ship To. Open work order 0.23 / 0.58 s; part sale list 0.19 / 0.28 s.

## Not possible to compare
Internal and No Charge work orders: the setting is off on both sites. Public API: published description identical on both sites (134 addresses), a customer has the same 25 fields on both (kept key), Ship To touches no /api/v1 file, 10005780, 10005781, 10007824 passed today. Jobs not read on Production: the kept key covers customers only, and a wider key was not made.
