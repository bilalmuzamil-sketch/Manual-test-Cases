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
Spec version 35, S8-R5: "Remit Payment To prints only when the location has a Remit To set, as today." The sentence can be read two ways for "To this address": the location does have a Remit To chosen (its own address), but today nothing prints for it. Checked on 16 Dec 2026 with new invoices made with the Create Invoice button: production (Truck Hill 1, "To this address") prints no Remit Payment To box; Staging (Staging Lethbridge, "To this address") prints none on five invoices, billed to a payer or to the customer itself; a Staging location that remits to another location (Staging Heavy Duty) prints the box. On the QA site on 10 Dec 2026 (an earlier build), new invoices at a "To this address" location did print the box with the location's own details, so the two builds behaved differently, and we want our test to check the intended one. Legacy documents are not affected (S8-R6: Remit Payment To always prints there). As in question 43, we read "as today" as matching production. One test waits on your answer.

**Your answer:** (left empty, yellow)

**Where we found it:** Spec version 35: Story 8 (SV-12310) S8-R5; Settings → Locations → edit → Remit To.
