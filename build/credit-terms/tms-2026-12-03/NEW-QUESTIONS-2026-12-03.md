# Credit Terms — new questions for Chris Ward (draft, 3 Dec 2026)

For the same sheet (15S4Giqs10rQZ69CSK4RgqoYalryaSqxHM0iWBv7fdVw), new rows at the bottom, numbered on from 18, in a colour not yet used, with
the colour guide line "… = new questions added 3 Dec 2026" (Rule 131). Each was checked against PRD v10, the plan revised 1 Dec 2026 and the
design (L-20: is it needed, is it answered anywhere, is it Chris's to answer). Numbers 19–22 are provisional until the coordinator adds the rows.

Header line for the new block: "Chris, new questions added 3 Dec 2026. Thank you for version 10: it settles questions 4, 6 and 7 and the note part
of question 5. We read the engineers' plan revised 1 Dec 2026. Please write your answer in the yellow column (a letter such as (a) is enough)."

---

**19 · Credit terms: does a term change reach the customer in QuickBooks?**

Question: Version 10 (S8-R6) says Edit Customer and the Public API update the QuickBooks customer's term at once, and Move Customers and imports
reach it at the customer's next invoice sync. Three other places still say the QuickBooks customer is never updated. Which is right?
(a) Our suggestion — S8-R6 as written on 1 Dec: Edit Customer and the Public API update QuickBooks at once; Move Customers and imports at the next
invoice sync (please also update the feature overview and Out of Scope, and the design caption)
(b) The QuickBooks customer keeps the term it was created with, whatever changes in ShopView (as the overview, Out of Scope and the design say)
(c) Something else (please say)

What we know today: S8-R6 (changed 30 Nov and 1 Dec 2026): "Changing a customer's term in Edit Customer or through the Public API updates the
QuickBooks customer's term at once, as today. Move Customers … and imports send nothing to QuickBooks by themselves; the next invoice sync for that
customer updates the QuickBooks customer's term." The same page, §2 QuickBooks Integration: "Changing a customer's term in ShopView (by Edit
Customer or Move Customers) does not update the customer record in QuickBooks, exactly as an Edit Customer save does not today." Out of Scope:
"Updating the customer's term inside QuickBooks after it was created there. No such sync exists today." The design's "Moved" picture (page 2):
"ShopView only: QuickBooks customer records are not changed, as after any customer edit today." The engineers' plan: "the QuickBooks customer gets
its term only at creation". Our tests follow S8-R6 meanwhile; one test of the design's version is held until you answer.

Where we found it: Spec v10 S8-R6, §2 "QuickBooks Integration", Out of Scope; Jira SV-11677 (Story 8); design canvas "Default Credit Terms"
(https://claude.ai/artifact/2erYxWz2ffDNcoXzEfu6wf), page 2 "Move customers to another term", picture "Moved"; engineers' plan (revised 1 Dec
2026), Phase 7.

---

**20 · Credit terms: which calendar the Vendor Bill Export uses for due dates**

Question: The engineers' plan prints the vendor invoice's stored due date in the Vendor Bill Export "on the session calendar" — the calendar of the
location the person running the export is working in. The spec says due dates are counted on the vendor invoice's own location and every user sees
the same date. Can the export show a different day to a user working in a location in another time zone?
(a) Our suggestion — no: the export shows each vendor invoice's due date as its own location's calendar has it, the same for every user (S7-R6, S7-R6a)
(b) Yes: the export uses the calendar of the location the user is working in, like its date-range filter
(c) Something else (please say)

What we know today: S7-R11: "The Vendor Bill Export shows each vendor invoice's stored due date (S7-R9) …". S7-R6: "Due dates are counted on the
calendar of the location the invoice or vendor invoice belongs to, never the location of the user, API connection or import that creates or views
it". S7-R6a: "The same invoice shows the same due date to every user, whichever location they are working in." The plan: "Vendor Bill Export prints
both the bill date and the stored due date on the session calendar, which is the one its date-range filter uses (S7-R11)."

Where we found it: Spec v10 S7-R6, S7-R6a, S7-R11; Jira SV-11676 (Story 7); engineers' plan (revised 1 Dec 2026), §0 "Auto-decisions".

---

**21 · Credit terms: old terms longer than 999 days going to QuickBooks**

Question: Some customers hold old text such as "Net 1200" from imports. QuickBooks refuses terms over 999 days today, so those invoices fail to
export. The engineers' plan now sends such a term to QuickBooks as 999 days so the invoice exports (each invoice still carries its own due date).
Is that change wanted?
(a) Our suggestion — yes, as the plan: the term is created in QuickBooks with 999 days and the invoice exports
(b) No: keep today's behaviour (the invoice lands on the QB Unexported report with QuickBooks' reason)
(c) Something else (please say)

What we know today: The spec is silent (S8 covers the shop's own terms; S7-N1 keeps old unknown text "dated exactly as today"). The plan (ADD-2,
signed off by engineering on 27 Nov 2026): "QuickBooks legacy `DueDays` is clamped to 999 … QuickBooks rejects anything above that today, so legacy
terms over 999 days start exporting." The plan's own rule: "A user-visible item also needs Product's OK", which it does not record.

Where we found it: Spec v10 Story 8, S7-N1; Jira SV-11677; engineers' plan (revised 1 Dec 2026), "Additions (not in the PRD)" ADD-2 and D33.

---

**22 · Credit terms: how the Credit Terms Log names a deactivated term customers were moved off**

Question: Version 10 settles the customer's note: a deactivated term is named plainly ("from Net 60"). When customers are moved off a deactivated
term, how does the Credit Terms Log row name it?
(a) Our suggestion — plainly, like the note: "3 customers from Net 60 to Net 30"
(b) With "(Inactive)": "3 customers from Net 60 (Inactive) to Net 30"
(c) Something else (please say)

What we know today: S4-R11 (v10): "{old term} is the term's plain name in the shop's spelling, never with "(Inactive)"". S12-R3: "{n} customers from
{from} to {to}" — {from} is not described. This is the part of question 5 that version 10 does not answer.

Where we found it: Spec v10 S4-R11, S12-R3, S4-N3; Jira SV-11673 (Story 4), SV-11681 (Story 12).

---

Not asked (reported to the QA lead instead, L-20): the A/R dashboard wording in S11-R14 (the screen was deleted by SV-11315; no test depends on
it); "balance" vs SV-9493's "amount owed" in S9-R1 (no test depends on it); another user's open app seeing a new term only after a reload (no test
depends on it); the plan's missing Delete refusal after a rename (the spec is clear, our test follows it).

---

## Added by the coordinator, 3 Dec 2026 (QA lead: "If there is any TechPlan VS PRD contradiction that shopuld be the part of the question sheet too.")

Every plan-vs-PRD contradiction in TECH-PLAN-FINDINGS (rows marked FYI as well as DIVERGE) is now on the sheet. Added as rows 24-28, light purple,
numbered 23-27, text as written to the sheet: 23 Phase 3 invoice-date preview (row 3), 24 Delete after a rename (row 18), 25 inactive-term edit
message in the Phase 1 code example (row 19), 26 a new term in already open screens (row 25), 27 the A/R dashboard in S11-R14 (row 17).
Question 19's "What we know today" now also quotes the plan (one version behind S8-R6). Rows 1, 16 and 23 of the findings were already questions 19-21.
