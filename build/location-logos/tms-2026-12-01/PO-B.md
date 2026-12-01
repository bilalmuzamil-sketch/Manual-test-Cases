# Location Logos — new questions for Chris Ward (batch B: Stories 3, 4, 6, 7, 8)

Drafted 1 Dec 2026 against PRD v17 (Confluence 1020198918, 25 Nov 2026), the tech plan of 21 Nov 2026 (PRD v15), the design
(pages 2 and 3) and Jira SV-12801 with its tickets. Checked against SV-13307 (Mudassir's six questions and Chris's answers of
25 Nov 2026): none of these repeats them. Format chosen by the QA lead: Google Sheet (the coordinator moves these rows there).

---

## 1. Part sale credits: how should a tester check them?

**Question.** The PRD's Story 3 table has a row "Part sale credit | The location of the invoice it credits | Yes, from the moment
it is issued", and Stories 4 and 6 name part sale credits as final documents. But no new part sale credit can be made in ShopView
today. How should testers check this row?

- **(a) Only existing ones (our suggestion).** Testers use part sale credits made before they were retired: on release day they
  keep the logo they show that day (S6-R3), and afterwards they never change when their location's logo or the organization logo
  changes (S4-R2, S4-R3). The "location of the invoice it credits" part is then a developer check only.
- **(b) There is still a way to issue one.** Please tell us where a user issues a part sale credit today, and we test the row
  as written, with a new credit on a location that has its own logo.
- **(c) The row is no longer needed** and comes out of the PRD.

**What we know.** The Invoice Design Selection spec (Sasha Grosman, answer Q21) says new part sale credits cannot be created and
existing ones print in the legacy layout. The tech plan (Phase 2) says the part sale credit creation request "returns 410" and must
not be revived, and Phase 3 says "Existing historical credits capture release-day baseline". Mudassir's two part sale credit cases
(TMS 10002835 and 10002870) ask the tester to "create" and "issue" one, and both show Passed in run 54, so what was printed was
probably a different document.

**Where we found it.** PRD v17 Story 3 table, S4 prerequisites, S6-R3; tech plan Phase 2 and Phase 3; Invoice Design Selection
spec Q21. **Cases held on it:** drafts LL-B-15 and LL-B-50.

---

## 2. A document "whose location cannot be found": how does a tester get one?

**Question.** S3-E1 says "A document whose location cannot be found prints the organization logo", and S8-R2 says the same for an
AccountingHub manual invoice. What, in the product, makes a document's location "not found", so a tester can set it up?

- **(a) Deleting the location in Settings > Locations (our suggestion).** After a location is deleted, its documents that do not
  keep a logo (for example a purchase order, or an AccountingHub manual invoice whose AccountingHub location was linked to it) can
  still be opened, and print the organization logo. Please say from where a tester opens them.
- **(b) It only happens through data problems** a user cannot cause, so S3-E1 and S8-R2 are developer checks only.
- **(c) Something else** (please describe).

**What we know.** S4-E5 says "Deleting a location does not change the logo of any final document it issued", so deleting a
location seems to exist. The tech plan (Appendix C) describes the AccountingHub case as "An AccountingHub location exists, but its
corresponding ShopView location cannot be found", without saying how that happens. Mudassir's case for S3-E1 (TMS 10002862) needs
"dev/edge data". No source says which documents of a deleted location can still be opened, or from which screen.

**Where we found it.** PRD v17 S3-E1, S4-E5, S8-R2; tech plan Appendix C and D9. **Cases held on it:** draft LL-B-77 (S8-R2);
S3-E1 has no manual case until this is answered.

---

Questions considered and not asked (answered by a source we hold): whether letterhead also follows the work order in a stale tab
(SV-13307 answer 1); which documents the portal shows (tech plan: invoices and approval requests only; "no dedicated
inspection/statement portal route was found"); which documents have a legacy layout (Invoice Design Selection spec: the estimate,
work order invoice, credit invoice, part sale estimate, part sale invoice and part sale credit).
