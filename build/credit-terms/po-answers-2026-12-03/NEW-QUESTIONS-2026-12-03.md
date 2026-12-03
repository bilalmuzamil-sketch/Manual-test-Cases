# Credit Terms — new questions for Chris Ward after PRD v11 (draft, 3 Dec 2026)

For the same sheet (15S4Giqs10rQZ69CSK4RgqoYalryaSqxHM0iWBv7fdVw), new rows at the bottom, numbered on from 19 (the sheet as renumbered by the
QA lead on 3 Dec), in a colour not yet used, added to the colour guide with the date (Rule 131). All three are engineering-plan-vs-PRD
contradictions, which go on the sheet even though the PRD is clear (Rule 144); our cases follow PRD v11 meanwhile and are not held.
Checked against PRD v11 (Confluence 963346440, version 11, 3 Dec 2026 13:06Z), the 19 answers, and the plan revised 1 Dec 2026.

Header line for the new block: "Thank you, Chris, for the answers and version 11. Three more points where the engineers' plan (revised 1 Dec)
reads differently from version 11. Our tests follow version 11; please confirm in the yellow column."

---

**20 · Credit terms: the message for a name that differs from a standard term only in accents**

Question: Someone types "Nét 30" as a new term's name. Which message shows?
(a) Our suggestion — as version 11: "Net 30 is already a standard term. Pick another name."
(b) As the engineers' plan reads: "A term called Net 30 already exists."
(c) Something else (please say)

What we know today: S3-R9 (v11): "Name matches a standard term ignoring capitals, spaces and accents (for example "net 30", "Net30" or "Nét 30"):
"{Standard name} is already a standard term. Pick another name."" The plan (decision D30): "Name uniqueness also folds accents ("Café" = "Cafe"),
because `utf8mb4_unicode_ci` does. A duplicate is refused with S3-R9's "A term called {existing name} already exists."" — the plan's standard-name
check strips capitals and spaces only, so an accented standard name would reach the database check and get the second message.

Where we found it: Spec v11 S3-R9 (changed 3 Dec 2026); Jira SV-11672 (Story 3); engineers' plan (revised 1 Dec 2026), decision D30 and ADD-3.

---

**21 · Credit terms: a new term in a screen opened again without reloading the page**

Question: Another user creates a term while I have the app open. If I close New Customer and open it again (without reloading the page), is the
new term in its Credit Terms dropdown?
(a) Our suggestion — yes, as version 11: opening the screen again lists it
(b) Only after I reload the page, as the engineers' plan reads (the term list is kept for the whole browser session)
(c) Something else (please say)

What we know today: S3-R7 (v11): "A screen another user already had open lists it once that user reloads the page or opens the screen again."
The plan: "`useCreditTermsQuery` is cached for the session (`staleTime: Infinity`, plan §9). Every term mutation invalidates
`creditTermsKeys.all`." and "The dropdown list is fetched once per session cache (`useCreditTermsQuery`) and reused by every dialog, card and the
invoice preview." — only the user who changes a term refreshes the list; another user's open session keeps the old list until a reload.

Where we found it: Spec v11 S3-R7 (changed 3 Dec 2026, answer 18); Jira SV-11672, SV-11674; engineers' plan (revised 1 Dec 2026), §0
"Auto-decisions" and §9 "Known risks".

---

**22 · Credit terms: "balance" in the Over Credit rule**

Question: The Over Credit warning compares a customer's "balance" with the credit limit. The engineers' plan compares the customer's "amount owed"
(the rule SV-9493 put in place). Are they the same thing for this feature?
(a) Our suggestion — yes: "balance" in S9-R1 means the amount owed that SV-9493 uses (please say so in S9-R1)
(b) No: "balance" means something else (please say what it includes)
(c) Something else (please say)

What we know today: S9-R1: "When a user opens a new work order for a customer whose balance exceeds a credit limit above $0 …". The plan (decision
D6, rewritten 27 Nov 2026): "The measure stays SV-9493's "amount owed". PRD S9-R1 says "balance", but the PRD lists SV-9493 as a source of the
problem it fixes." Our tests set the amount as unpaid invoices, which is the same under both readings; a customer with unapplied payments or
credit memos could differ.

Where we found it: Spec v11 S9-R1, S9-N1; Jira SV-11678 (Story 9); engineers' plan (revised 1 Dec 2026), decision D6.

---

Checked and not asked: v11 against the 19 answers — no contradiction (answers 6–11, 13, 14, 18 and 19 are written into v11; answers 1–5, 12 and
15–17 match v11's unchanged text). The design canvas is still the 23 Oct version (answers 1 and 11 said it "will be fixed"): reported to the QA
lead, not a question.
