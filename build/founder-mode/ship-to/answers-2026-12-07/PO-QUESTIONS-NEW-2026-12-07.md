# Ship To: new questions for Chris Ward (from 16), 7 Dec 2026

Draft for the coordinator. Format chosen for this suite: the claude.ai question page (Rule 131 amendment, 16 Nov), so these become new question
documents 16-25 on https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR (same fields as questions 1-15: area, story, title, stem, options with our
suggestion first and why, context, where, held cases). None repeats an answered question: where a plan difference was already settled by an
answer (4, 6, 10), it is only named inside question 24. Every tech-plan difference is here (Rule 144); where the PRD is clear our tests follow it
and are not held.

Skill 07 §6.0 check per question (not settled by a source we hold, testable, the PO's to answer): passed for all ten; the reason is in "Why we ask".

---

### 16 · Story 6 · Another customer's address at the same place as one of this customer's
**Question:** In Add Address, is another customer's address suggested when it is at the same street, city and ZIP/Postal as an address this customer already has?
- **(a) Suggested: No, it is left out, as PRD v21 and the tech plan say.** *(our suggestion)* Why: saving it would only be refused with "Already saved as [name]" (S3-N3, S5-R10), so offering it leads nowhere.
- (b) Yes, it is suggested: today's S6-N1 covers only this customer's own addresses.
- (c) Something else (please say).

**What we know:** PRD v22 S6-N1: "No address of this customer (its main address or any of its saved addresses) and no address of the walk-in Counter Sale customer is ever suggested, nor a main address with no street." PRD v21 S6-N1 said: "An address this customer already has (same street, city and ZIP/Postal, matched as S3-N4 says) is never suggested." The tech plan (Phase 1): "PHP then drops S6-N1 (same location as this customer's own address or book, AddressMatchKey)". Example: this customer has "Yard" at 619 Pandosy Street, Kelowna V1Y 2K9; customer "Velmora Freight" has "Same Yard" at "619 PANDOSY street", V1Y2K9.
**Why we ask:** v22's wording no longer says whether a match at the same place is left out; S6-R6 already leaves this customer out. **Where:** PRD S6-N1 (v21, v22); tech plan Phase 1. **Held:** 10005654.

### 17 · Story 9 · The toast when the tax falls back to the customer's or the location's tax
**Question:** When picking "This customer" (or a Ship To with no tax) moves the tax back to the customer's or the location's tax, which toast shows?
- **(a) "Tax changed back to your usual tax." in every fallback, as answer 2 and the tech plan say; S9-R5 reworded and the "This customer" design picture updated.** *(our suggestion)* Why: one message for one rule, and it is what you chose in answer 2 and what the plan builds.
- (b) "Tax changed to [tax] ([rate]%)." whenever a tax remains (S9-R4), and "Tax changed back to your usual tax." only when no tax remains (S9-R5 as written).
- (c) Something else (please say).

**What we know:** Answer 2: "Falls back as with "This customer": the customer's tax, else the location's. The toast is "Tax changed back to your usual tax."" PRD v22 S9-N3: "...the tax falls back as in S9-R6 (toasts S9-R4, S9-R5)." S9-R5: "If the change leaves the document with no tax, the toast reads "Tax changed back to your usual tax."" The design picture "Tax follows the Ship To · This customer" shows "Tax changed to GST (5%)." The tech plan returns "usual" "when it moved and the document no longer has a Ship To tax". Example: work order on "Penticton job site" (HST 12%), customer on Default Tax Settings, location GST 5%, $100.00 of parts: picking "This customer" gives $5.00 tax with either answer; only the toast differs.
**Why we ask:** answer 2 and the plan name one toast, the PRD wording and the design another. **Where:** PRD S9-R4, S9-R5, S9-N3; design page 5; tech plan §5. **Affected (not held):** 10005707, 10005846 follow the PRD and design; 10005713 and new ST-S9-14 follow answer 2.

### 18 · Story 11 · May the city line break right before the postal code?
**Question:** When "City, State/Province ZIP/Postal" does not fit, may it break between the State/Province and the ZIP/Postal, or must the ZIP/Postal stay on the same line as the State/Province?
- **(a) The ZIP/Postal always stays on the same line as the State/Province; the line breaks only before the State/Province ("Kelowna," / "British Columbia V1X 7K5").** *(our suggestion)* Why: S11-R2 says the ZIP/Postal "stays with the State/Province", and it reads best.
- (b) It may also break right before the ZIP/Postal ("Kelowna, British Columbia" / "V1X 7K5"), as long as the ZIP/Postal itself is whole.
- (c) Something else (please say).

**What we know:** PRD v22 S11-R2: "The ZIP/Postal never breaks across lines and stays with the State/Province; a long city line wraps before the State/Province or the ZIP/Postal. The Bill To block follows the same rule." The two halves of that sentence can be read two ways.
**Why we ask:** a tester must know whether "V1X 7K5" alone on a line passes. **Where:** PRD S11-R2; answer 14. **Affected (not held, follow (a)):** 10005876, 10005727, 10005858, 10005860, 10005861, new ST-D-79 to ST-D-82.

### 19 · Story 9 · Tax when neither the customer nor the location has a tax
**Question:** A document whose customer and location have no tax of their own: does the organization's default tax apply?
- **(a) Yes, the organization's default tax applies last, as the tech plan says (and as without Ship To).** *(our suggestion)* Why: the plan says this is where today's tax lookup already ends, so Ship To changes nothing there.
- (b) No: the order ends at the location's tax and the document has no tax.
- (c) Something else (please say).

**What we know:** PRD S9-R3 and Key Decisions: "a manual tax change, then the customer's Exempt tax, then the Ship To's tax, then the customer's tax, then the location's tax." Tech plan D4: "... customer tax → location tax → organization default." Our test follows the PRD; its setup now makes sure the organization has no default tax, so both readings give $100.00 with no tax.
**Why we ask:** Rule: every tech-plan difference goes to you. **Where:** PRD S9-R3; tech plan D4. **Affected (not held):** 10005708.

### 20 · Story 1 · New Customer opened from New Work Order by a user without Customers access
**Question:** A user with 'Work orders → Create & Edit' but not 'Customers → Create & Edit' can open New Customer from New Work Order or New Part Sale. What does the Ship To field do there?
- **(a) The window opens as it does today and the Ship To field is hidden; S1-N1 is reworded to say so.** *(our suggestion)* Why: the plan says this path exists today, and hiding the field keeps saved addresses with 'Customers → Create & Edit' (Key Decisions).
- (b) The window must not open for that user from anywhere (S1-N1 as written).
- (c) Something else (please say).

**What we know:** PRD S1-N1: "Without 'Customers → Create & Edit', the window does not open, as today." Answer 12 (a): "such a user cannot open New or Edit Customer, as today". Tech plan D27: "On develop, New Customer also opens from New Work Order and New Part Sale for Work-orders editors, and the create route admits ROLE_WORK_ORDER_CREATE_AND_EDIT, so S1-N1's "the window does not open" doesn't hold there; hiding the field gives the outcome the PRD describes."
**Why we ask:** the plan adds a fact answer 12 did not have. **Where:** PRD S1-N1, Release day; tech plan D27. **Affected (not held):** 10005548; a new case follows the answer.

### 21 · Story 3 · Contact Phone format for New Zealand and Australia
**Question:** Does Contact Phone use the app's phone format for New Zealand and Australia too?
- **(a) Yes: the app's format for every country the app has one for (Canada, United States, New Zealand, Australia); other countries keep the digits as typed.** *(our suggestion)* Why: S3-R11 says "the app's phone format for the country", and the plan says the app has those four formats.
- (b) No: only Canada and the United States are formatted (answer 8 as written).
- (c) Something else (please say).

**What we know:** Answer 8 (a): "Canada and the United States use the app's phone format; other countries keep the digits as typed." Tech plan D22: "only for the countries that helper knows (CA, US, NZ, AU); any other country gets a plain, unmasked phone field."
**Why we ask:** the plan adds two countries answer 8 did not name. **Where:** PRD S3-R11; tech plan D22. **Affected (not held):** none (new ST-S3-35 uses Germany).

### 22 · Story 3 · A country with no State/Province list
**Question:** The tech plan says every country in the app's list has a State/Province list, so the free-text State/Province of S3-R8 never shows. Is that right, and should S3-R8 stay?
- **(a) Yes: every country has a list; S3-R8 stays as a safeguard and is not tested by hand.** *(our suggestion)* Why: a tester cannot reach a country without a list, so a manual test would always be blocked.
- (b) No: some countries should have a free-text State/Province (please name one).
- (c) Something else (please say).

**What we know:** PRD S3-R8: "For a country without a list, State/Province is free text and optional." Tech plan D23: "Every country in countryRegion.ts has a region list (S3-R8) ... No QA scenario for S3-R8 or S3-E1."
**Where:** PRD S3-R8; tech plan D23. **Held:** 10005574 (moved to "Not runnable by a manual tester").

### 23 · Story 4 · A user without 'Work orders → Create & Edit' edits a saved address that has a tax
**Question:** A user with 'Customers → Create & Edit' but not 'Work orders → Create & Edit' corrects the street of a saved address whose Taxes is "HST BC (12%)" and saves. What happens to the tax?
- **(a) The address keeps HST BC (12%); "no tax is saved" in S4-N1 means the user cannot set or change a tax.** *(our suggestion)* Why: removing the tax would change the tax of the next work orders without anyone choosing it.
- (b) The tax is removed and the address is saved with "Default Tax Settings".
- (c) Something else (please say).

**What we know:** PRD v22 S4-N1: "Without 'Work orders → Create & Edit', Taxes is disabled: no tax is pre-selected (S4-R2), the S4-R3 hint does not show, and no tax is saved." Tech plan §5: "the tax permission applies only when tax_id changes, so a Customers-only user can still edit an address that carries a tax".
**Where:** PRD S4-N1; tech plan §5. **Held:** new ST-S4-12.

### 24 · All stories · The tech plan and PRD version 22
**Question:** The tech plan (4 Dec) was built on PRD version 21. Today's version 22 changes rules the plan describes the older way. Will the plan be updated to version 22?
- **(a) Yes: the plan is updated to version 22 before the phases that touch these rules are built.** *(our suggestion)* Why: our tests follow version 22, so a build that follows the plan as written would fail them.
- (b) No: these rules stay as the plan describes (please say which).
- (c) Something else (please say).

**What we know (plan sentence → PRD v22, each already answered by you):** Sales Tax report: plan "column on invoice and credit rows" → S12-R4 "invoice rows only" (answer 4). Merges: plan "Both merge paths implement S7-R10" → S7-R10 "all three merges" (answer 6). Suggestions: plan filters same-location, no ZIP/Postal and out-of-list regions only → S6-N1 also leaves out the Counter Sale customer and a main address with no street (answer 10). Also new in v22 and not in the plan's list of 179 requirements: S6-N5, S10-N4; reworded: S2-R1, S4-N1, S6-R2, S9-N3, S11-R2, S11-R7, S12-R1.
**Why we ask:** Rule: every tech-plan difference goes to you, even when the PRD is clear. **Where:** tech plan §0 (PRD baseline v21), Phases 1, 3, 4; PRD v22 change log. **Affected (not held):** 10005760, 10005674, 10005675, new ST-S6-27, ST-S6-28, ST-S7-20, ST-S7-21.

### 25 · Story 7 · Which asset is kept when a VIN is changed to another asset's VIN
**Question:** When an asset's VIN is changed (in Edit Asset or on a work order) to the VIN another asset of the customer already has, which asset is kept?
- **(a) The asset that already had that VIN is kept; the edited asset is merged into it.** *(our suggestion)* Why: it already holds the VIN, so its history stays where it is.
- (b) The edited asset is kept; the other one is merged into it.
- (c) Something else (please say).

**What we know:** PRD v22 S7-R10: "Merging two assets of one customer keeps the kept asset's Ship To; it takes the merged asset's only when it has none. This holds on all three merges: ..., editing an asset's VIN to one another asset has, and changing the VIN on a work order." Answer 6: "Today the asset-form path overwrites (and can clear) the kept asset's Ship To". To test "overwrites" a tester must know which asset is kept.
**Where:** PRD S7-R10; answer 6. **Held:** new ST-S7-22.

---

**Held cases after this pass (waiting on these questions):** 10005654 (16), 10005574 (22, also moved to not-runnable), new ST-S4-12 (23), new ST-S7-22 (25).
**Released from the 15 earlier questions:** all 11 (10005713, 10005749, 10005760, 10005759, 10005679, 10005606, 10005659, 10005800, 10005660, 10005876, 10005877).
