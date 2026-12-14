# Text inventory, Fixed Rules design (14 Dec 2026)

- Texts in the design's files: 64; unclassified 0; {'OUT-OF-SCOPE': 43, 'DATA': 1, 'SPEC-CONFLICT': 4, 'COVERED': 16}.

| Text | Class | Why | Where |
|---|---|---|---|
| Work Orders | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Search customers, work orders, parts... | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Calgary North | DATA | sample location | FR01-Fixed.dc.html:20 |
| Labor Rates | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Canned Lines | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Fees & Discounts | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Asset Types | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Bin Locations | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Payment Methods | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| Shop supplies kit | SPEC-CONFLICT | Description column drawn only on the Tiered Pricing board: PO question 6, held case D-06 | FR01-Fixed.dc.html:20 |
| Tire valve stem | SPEC-CONFLICT | Description column: PO question 6, held case D-06 | FR01-Fixed.dc.html:20 |
| Switch hub | OUT-OF-SCOPE | unchanged ShopView top bar or Settings menu drawn around the tab on the Tiered Pricing board | FR01-Fixed.dc.html:20 |
| 10.12 Click the Fixed Rules tab | OUT-OF-SCOPE | board caption of the Tiered Pricing flow (navigation is in every case: Click the Fixed Rules tab) | FR01-Fixed.dc.html:5 |
| The three rules a developer is most likely to get wrong | OUT-OF-SCOPE | board heading | Behaviour.dc.html:27 |
| Drawn with real values from Automotive - 4700. | OUT-OF-SCOPE | board note about where the sample data came from | Behaviour.dc.html:28 |
| S1-R15 and S1-R18 · the sort belongs to the user | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:32 |
| 1. Sort by QuickBooks column | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:35 |
| 2. Edit a category, save | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:42 |
| Today: back to Name A to Z | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:49 |
| S1-R17 · no blanks: never mapped reads Parts | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:61 |
| Parts · never mapped | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:66 |
| A category that has never been mapped shows Parts in that column, as the page does today.  | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Behaviour.dc.html:76 |
| S3-R6 · numbers compare as numbers | COVERED | S3-02, D-02 (and design order D-03, held on question 5) | Behaviour.dc.html:80 |
| Character by character | OUT-OF-SCOPE | the left column shows today's order (character by character), not an expected result | Behaviour.dc.html:83 |
| Numeric aware | SPEC-CONFLICT | the design's numeric-aware column puts 10953464 before 11133EA: PO question 5; D-02 follows the PRD, D-03 held | Behaviour.dc.html:91 |
| Both columns are sorted ascending and both are correct by their own rule. The left one is  | SPEC-CONFLICT | board note on the numeric order: PO question 5, D-03 held | Behaviour.dc.html:99 |
| Numbers inside a value compare as numbers, so | COVERED | S3-02, D-02; the board's order: question 5, D-03 held | FixedRules.dc.html:103 |
| come before | COVERED | part of the sentence above: S3-02, D-02 | FixedRules.dc.html:103 |
| Fixed prices print with whatever decimals the value carries: | COVERED | S3-28 (SV-10387: two decimals and a comma for thousands) | FixedRules.dc.html:108 |
| rather than | COVERED | part of the sentence above: S3-28 | FixedRules.dc.html:108 |
| Real part numbers from Automotive - 4700. The order is the whole point. | COVERED | D-02, D-03 use the design's real part numbers | FixedRules.dc.html:27 |
| Pricing Matrices(22) | OUT-OF-SCOPE | the Before board: today's production state, not an expected result | FixedRules.dc.html:38 |
| Fixed Rules(30) | OUT-OF-SCOPE | the Before board: today's production state, not an expected result | FixedRules.dc.html:39 |
| No header sorts. The order comes from the server, character by character, which is why | OUT-OF-SCOPE | the Before board: today's production state, not an expected result | FixedRules.dc.html:63 |
| lands before | OUT-OF-SCOPE | the Before board: today's production state, not an expected result | FixedRules.dc.html:63 |
| After · Story 3 | OUT-OF-SCOPE | board label | FixedRules.dc.html:69 |
| Pricing matrices (22) | COVERED | S3-20, S3-23 (the matrices tab); its own label is Story 2, parked | FixedRules.dc.html:74 |
| Fixed rules (30) | COVERED | S3-07 (held on question 2: the Tiered Pricing board writes Fixed Rules (2)) | FixedRules.dc.html:75 |
| After · Story 1 | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:26 |
| New Category | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:36 |
| QuickBooks Products And Services | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:47 |
| HD-ABS Comp | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:57 |
| HD-Air Brakes & Air Suspension | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:58 |
| HD-Belts, Pulleys & Tensioners | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:60 |
| What changes, and what does not | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:64 |
| Name sorts, and says so. | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:65 |
| The header carries an arrow for the direction applied, ascending on open. | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:65 |
| The QuickBooks column sorts too. | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:66 |
| A category that has never been mapped shows Parts there and sorts under P with everything  | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:66 |
| Default stays pinned, exactly as it is today. | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | Main.dc.html:67 |
| Categories - after | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | canvas.json:17 |
| Fixed rules - before and after | OUT-OF-SCOPE | board title (the boards are attached to the cases) | canvas.json:33 |
| The three rules that bite | OUT-OF-SCOPE | board title (the boards are attached to the cases) | canvas.json:41 |
| Drawn from production screenshots of Automotive - 4700, taken 2026-09-15. Every category,  | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | canvas.json:50 |
| Default rows do not move. Categories pins its Default row to the top and keeps doing so un | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | canvas.json:57 |
| Two of these three are the real work: a sort surviving a reload and a search share one cod | COVERED | S3-12, S3-17, S3-18, S3-19 (sort survives a reload), S3-08 (search keeps the sort) | canvas.json:64 |
| Categories - before | OUT-OF-SCOPE | Categories or Pricing Matrices board text: Stories 1-2 moved to Tiered Pricing (QA lead ruling 14 Dec 2026), cases parked | canvas.json:9 |
| Roles & Permissions | COVERED | the text is already in a case | FR01-Fixed.dc.html:20 |
| Fixed Rules | COVERED | the text is already in a case | FR01-Fixed.dc.html:20 |
| Part Number | COVERED | the text is already in a case | FR01-Fixed.dc.html:20 |
| Fixed Price | COVERED | the text is already in a case | FR01-Fixed.dc.html:20 |
| , and | COVERED | the text is already in a case | FixedRules.dc.html:103 |
| Add Fixed Rule | COVERED | the text is already in a case | FixedRules.dc.html:46 |
| Pricing matrices | COVERED | the text is already in a case | canvas.json:25 |
