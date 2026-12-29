# PO and Receiving: QuickBooks "STAGING Canada" pictures taken before the release (29 Dec 2026)
Look only, with the QA lead's own sign-in (kept in /tmp only). Company id 9341456794918254, https://sandbox.qbo.intuit.com, bills 4493 to 4496.
| Bill | Supplier | Bill date | Total | Line | Test |
|---|---|---|---|---|---|
| PR-S15-S08-INV | PR-S15-S08 Vendor | 21/12/2026 | $50.00 | PR-S15-S08-A-PR-S15-S08 Part A | 10007422 |
| PR-S15-S08-INV-1 | PR-S15-S08 Vendor | 21/12/2026 | $25.00 | PR-S15-S08-B-PR-S15-S08 Part B | 10007422 |
| PRS17-18-LEGACY | PR-S17-18 Vendor | 21/12/2026 | $33.00 | PR-S17-18-PULLEY-PR-S17-18 Pulley | 10007486 |
| PRS17-19-LEGACY | PR-S17-19 Vendor | 21/12/2026 | $66.00 | PR-S17-19-PULLEY-PR-S17-19 Pulley | 10007487 |

How: `pick.mjs` (company chooser, saves the session), `ids.mjs` (supplier ids from page 4 of Suppliers), `bills2.mjs "<vendor>" <number>` (one bill per run; four runs side by side are fine, but four supplier pages in ONE browser do not load their lists).
