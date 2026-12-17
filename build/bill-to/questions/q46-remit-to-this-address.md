# Question 46 for Chris — ADDED to the sheet 17 Dec 2026 (row 55, header row 54, Coral; QA lead: "Yes, add question 46 to Chris's sheet")

Sheet: "Bill To – questions for Chris Ward" — row 54 = dated header, row 55 = the question (columns # · Topic · Question for you · What we know today · Your answer · Where we found it).

**Row 54 (header):** New question added on 17 Dec 2026 (testing on Staging; the spec is now version 35)

**#:** 46

**Topic:** Bill To: Remit Payment To on a modern invoice when the location's Remit To is "To this address"

**Question for you:**
In Settings → Locations, a location's Remit To is always one of three things: another location, "To this address", or a custom address (there is no "none"). When it is "To this address", should a modern invoice or estimate print a Remit Payment To box with the location's own name, address and phone?
(a) No. "To this address" counts as no Remit To set, so the modern document prints no Remit Payment To box, as today. Nothing changes; we update our test to expect no box (our suggestion: this matches production and Staging today, and "as today" in S8-R5).
(b) Yes. "To this address" counts as a Remit To that is set, so the box prints with the location's own details. Today neither production nor Staging prints it, so this would need a developer change.
(c) Something else (please say).

**What we know today:**
Spec version 35, S8-R5: "Remit Payment To prints only when the location has a Remit To set, as today." The sentence can be read two ways for "To this address": the location does have a Remit To chosen (its own address), but today nothing prints for it. Checked on 16 Dec 2026 with new invoices made with the Create Invoice button: production (Truck Hill 1, "To this address") prints no Remit Payment To box; Staging (Staging Lethbridge, "To this address") prints none on five invoices, billed to a payer or to the customer itself; a Staging location that remits to another location (Staging Heavy Duty) prints the box. Our test was written expecting the box with the location's own details, so we want to confirm which one is intended before we change it. Legacy documents are not affected (S8-R6: Remit Payment To always prints there). As in question 43, we read "as today" as matching production. One test waits on your answer.

**Your answer:** (left empty, yellow)

**Where we found it:** Spec version 35: Story 8 (SV-12310) S8-R5; Settings → Locations → edit → Remit To.


**Corrected 17 Dec 2026 ~05:05 UTC (QA lead: "Are you sure that the behaior was different on the QA branch? I doubt it"):** the QA-site sentence was removed from the sheet (D55) before any answer. Its only modern evidence (INV-S12289-20235, 10 Dec) was an invoice made BEHIND the screen by seedE.mjs (`invoiceWO`), not with the Create Invoice button; the 10 Dec "side by side" check (p79) ran on the LEGACY design; South Dallas's Remit To was never read back that day (only a script comment says "To this address"). The QA site is destroyed, so it cannot be re-checked: the claim is unproven, not disproven.

## 17 Dec 2026 ~10:00 UTC — reworded simply (QA lead: "keep the question simple … production VS staging VS the PRD quotation")
Fresh checks the same morning (Rule 143/146):
- Production 09:54 UTC (v26.50.3-108db2b): Truck Hill 1, Remit To "To this address", new button-made invoice S1-1064 → no Remit Payment To box (prod/pr17/out.json).
- Staging 09:56 UTC (v26.50.2-a88001a): Staging Lethbridge "To this address" → S3-44448 (payer-billed) and S3-44449 (self-billed): no box. Control: Staging Heavy Duty (remits to Lethbridge) → S2-44450, S2-44451: box printed.
- PRD v35 S8-R5 (read 17 Dec): "Remit Payment To prints only when the location has a Remit To set, as today." Following "as today" → no box = what Staging does.
Sheet row 55 C/D rewritten to: the question + (a) no box as today (suggested) / (b) show the box with the location's own details (a change) / (c) other; D = today's production and Staging results + the quote + what following it means.
