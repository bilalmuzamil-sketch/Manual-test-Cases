> 25 Dec 14:35 UTC: all these words were taken out of the tests again (QA lead). What was seen on the screen stays true and can be used on Staging.

# The added words, carried out by hand on the screen (25 Dec 2026)
Why: the QA lead read "closing that window with its X removes the invoice" as the instruction and doubted all added words. The test script makes the records in the background and skips these sentences, so its run proves only the steps, not the added set-up words. Each sentence is done by clicks, exactly as written: `e2e/tests/90-words-check.spec.ts` (all), `89-unpaid-invoice.spec.ts` (invoice). Ledger: `build/words-proved.json`; without it `corrected_case_gate.py` refuses a run that skipped the words.
**QA lead, same day: the check of all the other tests is done once Ship To is on Staging, not before.** Where it stands:

| Words | QA site sv13430, 25 Dec | Staging |
|---|---|---|
| do not click the X, refresh the page (unpaid invoice) | true: X deletes, refresh keeps (work order and part sale). Reworded in 9 tests, all 9 passed again | after Ship To is there |
| "One part sold at $100.00 on it is enough" (42 tests) | TOO SHORT: a vendor part must be received, a stock part picked, the line completed first. Better words ready: `run70/edit_1225e.py` (100 tests: how to invoice 40, stock part 43, any Name 15, one line 2); written into the 9 tests above, the other 91 are written after they pass on Staging | first thing |
| list closes after saving (13 tests) | true: closed every time, one click opens it; all 13 passed again | main run |
| one-off address (27) | true on work order and part sale; some tests give no Name (in edit_1225e) | after Ship To is there |
| contact and asset needed (257) | true: without a contact the customer is not found, without an asset the New Asset window opens | seen on Staging too |
| tax switches (59) | true: Tax Labor, Tax Parts, Tax Shop Supplies are in the New Tax window | seen on Staging too |
| Counter Sale names (7) | true: Bowline Energy Services | true: Gennadiy's Mobile Truck Repair |
| yesterday's dates (1) | true: Invoice Date and Payment Date can be typed | dates accepted, payment not finished |
| not yet carried out by hand | Remit To elsewhere · own address for suggestions · Issue Credit · bin icon · other location · "brovander" · Edit Location / Organization names · the 5 "made in bulk" tests | all of them on Staging |
