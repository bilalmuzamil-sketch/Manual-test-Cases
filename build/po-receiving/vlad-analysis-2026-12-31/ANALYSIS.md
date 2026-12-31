# PO and Receiving: analysis of the proposal to cut the suite (31 Dec 2026)
Asked by the QA lead: analysis only. No rule, skill, lesson or test was changed because of it. Nothing written in TMS or Slack.
Source: "Cutting the PO and Receiving test suite without losing coverage" https://claude.ai/artifact/VbQNhFUFu89fDjtbVxuiez (Vladimir Tomovic), message in #fs-pos-and-receiving 1798713743.194889.

**Live fact.** On 31 Dec, 11:31 to 12:22 UTC, Sanja Bjelanovic (TMS user 26) changed 105 of our tests: priority Medium -> Critical and test layer on all 105, text on 56 (longer: 9.8 -> 12.5 steps on average). None archived, none new. Run 99: 1,621 entries, all Untested; the 56 rewritten ones still point to our older text there. Originals of all 1,657: `ORIGINALS-1657-before-31-Dec-changes.json.gz` (TMS keeps the versions too).

**His numbers that check out:** 1,657 tests; 12,683 steps; all Medium; 1,591 "Not available on Build"; 989 on 21 Dec + 668 later; 505 rules in the References field; 1,301 + 206 + 113 + 37 = 1,657, every id exists once.

**The five rules "not referenced":** S3-R19, S7-R5, S7-N5 left out on purpose (CODE-COVERAGE-2026-12-21.md, not doable by hand). S9-N2: its test (10007085) was removed on 25 Dec because Ammar answered question 116 "Invoicing without See Financial Data isn't possible, as today". S16-N1: small real miss: 10007465 does not check that costs stay locked for the Receive Later user (10008274 and 10006970 cover the neighbours).

**What does not hold:** 889 of the 1,301 first-pass tests have no named partner (only a family total). His text says a full read of about 35 tests. 168 of 235 named merges mix different sign-ins, 7 need a setting both on and off. A TMS run entry holds one status per test. 118 of our 313 must-pass tests (29 Dec ranking) are outside his 527. Freight account: 22 tests need it not mapped (or a record made while it was not); the rewritten 10007476 maps it and leaves it mapped.
Of 11 pairs in his named merges that our second check of 29 Dec had judged, 9 need extra clicks and 2 would lose a check (10007654, 10007603).

**Our own faults:** ranking of 29 Dec (313 / 834 / 369) stayed in the Excel file, all tests Medium in TMS; repeats were first cleared on 29 Dec (198 of 1,714); some overlap remains (10007597 and 10007046); reasons for rules without a test were only in our files.

**Correction (31 Dec, later):** the Freight account clash is not new: our older text of 10007476 also needed the account mapped. It is a shared-setting risk in both versions, not a fault of the rewrite. The 168 merges "with different sign-ins" = the first precondition lines differ in wording or permissions.
