# Ship To: PO questions from tech plan revisions 8-10 (DRAFT ONLY, 22 Dec 2026)

**Feature squad:** Ship To (FM). **PO:** Chris Ward.

**Status:** none of these has been sent. They belong at the bottom of the Ship To question page
(https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR). Questions 1-33 on that page are all answered.

**How this file relates to the first draft:**
- The source check's draft (`source-check-2026-12-22/PO-QUESTIONS-DRAFT-2026-12-22.md`) holds questions 34-36. I have not edited that file.
- This file gives **revised wording for 35 and 36** and **new questions 37-39**. The coordinator merges them.
- **Question 34 does not change.** The plan still lists Edit Work Order in S1-R11 (its Section 1 copies PRD v33 word for word) and adds nothing about where the window opens.

**Rules followed:**
- Rule 144: every difference between the tech plan and the PRD is asked, even where the PRD is clear. Where the PRD is clear, our tests follow it and are not held.
- Rule 139 / 154: every question starts with the feature, and the recommended option comes first with the reason for it.
- Source: `sources/TECH-PLAN-Ship-To-2026-12-22.md` (revision 10, readiness 21 Dec 2026). Line numbers are given as "plan L…".

---

## 35 (revised). Ship To (FM): a click or a second pick while the Ship To is still saving (tech plan vs PRD)

**Which PRD rules:** S5-E3, S5-E4 and S5-E5 (added in v32 from questions 30-33), and S11-R9 (Print Work Order).

**What the PRD says.** If any of these happens *while the Ship To change is still saving*, it waits for the save and then uses the newest pick:
- a click on Create Invoice;
- a click on Continue in the "Discount exceeds subtotal" window;
- a second pick;
- picking an address right after editing it;
- printing with Print Work Order.

**What the plan says.** Revision 10 builds the Bill To way for all of these (decision D40, plan L751, "Not asked of Product"):
- "Create Invoice shows busy and can't be pressed while a Ship To change saves".
- "Print Work Order stays unavailable until the save and the re-read finish".
- "the Ship To field stays locked while a pick saves and during a Create Invoice run".
- "the Edit Address window stays over the page until the edit and the re-read finish".
- The plan's traceability notes (plan L1521, L1605) say the user presses again after the save.
- The plan names three places with a Create Invoice button where this applies (plan L750, L1368-1369):
  - the Finance tab;
  - the button at the top of the work order and the work order lines' bar;
  - a part sale.
- Only Continue in "Discount exceeds subtotal" works the PRD's way. It waits for the save, then creates the invoice.

**What the user sees.** The end result is the same either way: the newest pick and its tax. With the plan's way, though, the click made during the save is not taken. The user has to click again once the button can be used.

**Question:** Which should the PRD say?
- **(a) The plan's way: Create Invoice and Print Work Order are greyed out and the field is locked until the save has finished; Continue still waits** (Recommended). This is how the Bill To fix you pointed us to (SV-14445) works, the developer has built it, and the user still gets the newest pick and its tax. We then change our timing tests to check the wait and then the result. That covers six tests:
  - Create Invoice right after a Ship To change, from the Finance tab;
  - the same from the button at the top of the work order;
  - the same on a part sale;
  - a second pick;
  - picking an address right after editing it;
  - Print Work Order right after a Ship To change.
- (b) The PRD's way: the click or pick is taken during the save and acted on after it. The build then needs a change in all three Create Invoice places and in Print Work Order.

**Tests:** our timing tests follow the PRD as it reads now and are not held (Rule 144). That is these four live tests, plus the two new drafts named in brackets:
- Create Invoice right after a Ship To change (Finance tab, and the two new drafts for the button at the top of the work order and the part sale);
- Continue in "Discount exceeds subtotal";
- a second pick;
- picking an address right after editing it;
- Print Work Order right after a Ship To change.

---

## 36 (revised). Ship To (FM): the two messages when Create Invoice cannot go ahead

**Which PRD rule:** S5-E3: "If the change cannot be saved or the invoice cannot be created, a message says why."

**What the plan says.** The plan (D40, plan L751; Phase 10, plan L1358-1364) gives two exact messages. In both cases no invoice is created:
- when the Ship To save failed: "Invoice not created. The Ship To change could not be saved."
- when the save is paused because there is no connection: "Invoice not created. The Ship To change is waiting for a connection."

The PRD gives no wording. The first draft of this question had only the second message.

**Question:** Are these the two messages users should see?
- **(a) Yes, add both to S5-E3** (Recommended). They say exactly what happened. A tester can produce the second one by turning off the computer's network just before clicking Create Invoice. We then add a test for that.
- (b) Different words: please give them.

**Tests:** our Create Invoice timing tests check that "a message says why", the PRD's words. No test names the exact text until this is answered.

---

## 37. Ship To (FM): Edit Address on a saved address set to "Default Tax Settings": should the tax be pre-filled? (tech plan vs PRD)

**Which PRD rules:** S4-R2 and S4-R1.

**What the PRD says.**
- S4-R2: when the same street, city and ZIP/Postal is already the Ship To of a document with a Ship To tax, "the most recently updated one's tax is pre-selected, only if no tax is picked yet."
- S4-R1: "'Default Tax Settings' means no Ship To tax."
- So, on our reading, a saved address on "Default Tax Settings" has no tax picked yet. Changing its street in Edit Address to one already used would pre-fill that tax.

**What the plan says.** Phase 6 (plan L1170, the plan's own review SR-10/SR-1): the pre-fill happens "in Add Address only; on Edit Address a saved 'Default Tax Settings' is a choice and gets the hint alone". In Edit Address the user sees only the grey hint "Used before in [ZIP/Postal]: [tax]", and the tax stays on "Default Tax Settings".

**Example.**
1. Customer "Kelowna Shop" has a saved address "North Yard" on "Default Tax Settings".
2. In Edit Address, the user changes its street to 2313 Water Street, V1Y 9S2.
3. Another document already uses that street with tax "HST BC (12%)".
4. Under the PRD, as we read it, Taxes changes to "HST BC (12%)". Under the plan, it stays "Default Tax Settings" and shows the hint.

**Question:** In Edit Address, is a saved "Default Tax Settings" treated as "no tax picked yet"?
- **(a) No: in Edit Address the saved choice is kept and only the hint shows (the plan's way); add "in Add Address" to S4-R2** (Recommended). It never changes a tax that someone saved on purpose without them noticing. The developer has built it. All our four pre-fill tests use Add Address, so none of them changes.
- (b) Yes: Edit Address also pre-fills (the PRD's words as we read them). The build then needs a change.

**Tests:** one new draft, "Edit Address on a no-tax saved address pre-selects the tax used before there". It is held on this question (marked AUTOMATION: HOLD). The PRD sentence "only if no tax is picked yet" can be read both ways for a saved address, so we ask rather than guess (Rule 58).

---

## 38. Ship To (FM): can a tax be deleted once the only open work order using it is deleted? (tech plan vs PRD)

**Which PRD rule:** S9-E1: "A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings."

**What the PRD says.** Once the only open work order whose Ship To uses a tax is deleted, no open document uses the tax, so it can be deleted.

**What the plan says.** Section 9 (plan L1425, SR-5, accepted by the developer's reviewer):
- The "can this tax be deleted" flag is "Not" refreshed "on document deletion ... a stale flag only ever blocks a delete ... The flag corrects itself at the next recompute in the organization."
- So after the work order is deleted, Settings → Taxes may keep the tax's "Delete" greyed out until some other Ship To tax change in the organization refreshes the flag.
- The plan notes that the existing hand-set tax on a work order has the same gap today.

**Question:** After the only open document using a Ship To tax is deleted, must the tax be deletable straight away?
- **(a) Yes, straight away, as S9-E1 says** (Recommended). A user who deletes a work order and then cannot delete an unused tax has no way to know why, and no way to fix it themselves. The build then needs the flag refreshed when a document is deleted.
- (b) No: the short delay the plan accepts is fine, and it matches today's behaviour for a hand-set tax. We then add "until the next tax change in the organization" to S9-E1 and change the test.

**Tests:** one new draft, "Deleting the only work order that uses a Ship To tax frees the tax". It follows the PRD and is not held (Rule 144).

---

## 39. Ship To (FM): history mode when the saved version has no customer address (tech plan vs PRD)

**Which PRD rule:** S5-N2: "In history mode the field is read-only and shown only when it differs from the customer's own address."

**What the plan says.** Phase 9 (plan L1271) fixes a defect: history mode showed every Ship To as different. The fix compares with the customer's address only "when the history payload's company carries them (check the stored snapshot shape first). If it doesn't, treat a company with no address fields as 'not loaded'".

For older versions saved without the customer's address, the plan's choice is "not loaded". With "not loaded", a Ship To that is really the customer's own address may show on the card in history mode.

**The PRD gives no exception.**

**Question:** When an old saved version does not hold the customer's address, what should history mode do with the Ship To?
- **(a) Compare with the customer's address as it is today, so a Ship To equal to it is still hidden** (Recommended). It keeps S5-N2 true for every version, and the customer's current address is the best thing available.
- (b) Show the Ship To (the plan's "not loaded" way). Add "when the saved version holds the customer's address" to S5-N2.

**Tests:** one new draft, "In history mode a Ship To equal to the customer's own address is not shown". It follows the PRD and uses a work order whose versions are made after the release, so it does not depend on this answer and is not held.
