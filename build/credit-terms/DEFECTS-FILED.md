# Credit Terms — story defects filed (run 66, QA site sv-11638-credit-te-fedc26)

QA lead, 4 Dec 2026: *"for credit term, I would suggest keep on creating the story defects as you find one and give me the list of all the defects which you have created so that I can later verify them."*
Each ticket: Story Defect · parent = owning story · Medium · relates-to link · one inline picture · Sources quoted from the live design/story · Test case link. Status read live when listed.

| # | Ticket | What it reports | Story | Test (run 66) | Filed |
|---|---|---|---|---|---|
| 1 | [SV-13828](https://shopview.atlassian.net/browse/SV-13828) | New Customer: Credit Limit starts at $0.00 instead of blank | SV-11674 | 334053 · https://tms.shopview.com/cases/724187 | 4 Dec, approved |
| 2 | [SV-13830](https://shopview.atlassian.net/browse/SV-13830) | Credit Terms list: "Default" tag is an outline, not a light-blue pill | SV-11670 | 334029 · https://tms.shopview.com/cases/724162 | 4 Dec, approved (batch) |
| 3 | [SV-13831](https://shopview.atlassian.net/browse/SV-13831) | COD lock/info tooltips open below the row; lock text on three lines | SV-11670 | 334025 · https://tms.shopview.com/cases/724158 | 4 Dec, approved (batch) |
| 4 | [SV-13832](https://shopview.atlassian.net/browse/SV-13832) | Active/Inactive tab count pills have no fill; unselected label black | SV-11670 | 334027 · https://tms.shopview.com/cases/724160 | 4 Dec, approved (batch) |
| 5 | [SV-13833](https://shopview.atlassian.net/browse/SV-13833) | "Make Default" confirmation 605 px wide, design confirm window 520 px | SV-11671 | 334040 · https://tms.shopview.com/cases/724173 | 4 Dec, approved (batch) |
| 6 | [SV-13834](https://shopview.atlassian.net/browse/SV-13834) | New Customer term list: "Default" tag outline at the row's far right | SV-11674 | 334054 · https://tms.shopview.com/cases/724188 | 4 Dec, approved (batch) |
| 7 | [SV-13838](https://shopview.atlassian.net/browse/SV-13838) | Vendor invoice: Due date shown while editing keeps the old date until Save — **question to Chris Ward (PO)**: acceptable? If yes → Obsolete | SV-11676 | 333915 · 334012 · 333923 · 333924 (cases 724038, 724144, 10000146, 10000147) | 4 Dec, QA lead's instruction |
| 8 | [SV-13839](https://shopview.atlassian.net/browse/SV-13839) | Greyed Move Customers hover box wraps onto three lines (design: one line) | SV-11673 | 334037 · https://tms.shopview.com/cases/724170 | 4 Dec, standing "file as found" (Credit Terms) |
| 9 | [SV-13847](https://shopview.atlassian.net/browse/SV-13847) | Empty Inactive tab: "No inactive terms" at the left instead of centred | SV-11670 | 334031 · https://tms.shopview.com/cases/724164 | 4 Dec, standing "file as found" (Credit Terms) |
| 10 | [SV-13859](https://shopview.atlassian.net/browse/SV-13859) | COD row menu with one item is 260 px wide; design 158 px, as wide as its one item | SV-11671 | 334034 · https://tms.shopview.com/cases/724167 | 4 Dec, standing "file as found" (Credit Terms) |
| 11 | [SV-13860](https://shopview.atlassian.net/browse/SV-13860) | Edit Customer: a 31-character inactive term name is cut off with "..." in the Credit Terms field | SV-11674 | 333894 · https://tms.shopview.com/cases/724015 | 4 Dec, standing "file as found" (Credit Terms) |
| 12 | [SV-13889](https://shopview.atlassian.net/browse/SV-13889) | Customer card shows "Net 30" for a customer stored as "NET 30" (S11-E2: card shows the stored text) — Staging; production shows "NET 30" (Rule 143 gate PASS, `run66/cmp-net30/`) | SV-11680 | 333970 · https://tms.shopview.com/cases/724098 ; 334077 · https://tms.shopview.com/cases/10005502 | 7 Dec, standing "file as found" (Credit Terms); assigned Parth. **8 Dec ~06:10 UTC: Ready for QA → re-tested on Staging v26.48.2-96ac993, both tests Passed; "→ QA Status: Passed" comment 83061 with 3 pictures; "SV-13889 - " title prefix removed (Rule 133)** |
| 13 | [SV-13892](https://shopview.atlassian.net/browse/SV-13892) | Credit term changed through the Public API does not update the QuickBooks customer (S8-R6) — Staging Heavy Duty → STAGING Canada; Edit Customer control reaches QuickBooks in seconds; **question to Chris Ward in the ticket** ("as today" unconfirmable: production QuickBooks disconnected) | SV-11677 | 334106 · https://tms.shopview.com/cases/10005497 | 7 Dec, standing "file as found"; assigned Parth. **8 Dec: Ready for Production; Mudassir verified on Staging (comment 83073); 334106 Passed on the QA lead's one-off choice (L0759); prefix removed** |

## Status read live on 7 Dec 2026
| Ticket | Status | Developer | What happened | Test now |
|---|---|---|---|---|
| SV-13828 | QA Complete | Parth Fadadu | Fixed; Mudassir passed it on qb2 (6 Dec); re-measured on sv-11638 7 Dec | 334053 Passed |
| SV-13830 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334029 Passed |
| SV-13831 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334025 Passed |
| SV-13832 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334027 Passed |
| SV-13833 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334040 Passed |
| SV-13834 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334054 Passed |
| SV-13838 | Obsolete | Parth Fadadu | Chris: acceptable; S7-R9 updated (PRD v13) | 333915, 334012, 333923, 333924 Passed |
| SV-13839 | Obsolete | Parth Fadadu | Chris: three lines is fine | 334037 Passed |
| SV-13847 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334031 Passed |
| SV-13859 | QA Complete | Parth Fadadu | Fixed; Mudassir passed (5 Dec); re-measured 7 Dec | 334034 Passed |
| SV-13860 | Obsolete | Parth Fadadu (assigned 7 Dec) | Obsoleted by the QA lead 4 Dec; still cut off on 7 Dec; S5-R14 unchanged | 333894 Failed — question to the QA lead |
| 14 | [SV-13896](https://shopview.atlassian.net/browse/SV-13896) | No way to change an existing invoice's date (S7-R8 "existing behavior") — question to Chris | SV-11676 | 333922 · https://tms.shopview.com/cases/724046 ; 334074 · https://tms.shopview.com/cases/10005495 | 7 Dec, QA lead "create a story defect and tag chris"; Parth. **Production is the same** — under his later rule (L0750) it would not have been raised; **OBSOLETE 7 Dec** — Chris deleted S7-R8 (PRD v14, story updated); both tests retired 7 Dec 14:39 UTC on the QA lead's "yes" (cases 724046, 10005495 soft-deleted, snapshots in run66/recheck/) |
| 15 | [SV-13897](https://shopview.atlassian.net/browse/SV-13897) | Every new organization gets a settings record (S11-E1 cannot occur) — question to Chris | SV-11680 | 334097 · https://tms.shopview.com/cases/724096 (retired 7 Dec by the QA lead, soft-deleted) | **OBSOLETE 7 Dec** (QA lead option B: production the same, test retired); comment added |
| 16 | [SV-13898](https://shopview.atlassian.net/browse/SV-13898) | No customer/vendor can be saved with a blank term — question to Chris | SV-11680 | 333847, 333856, 333943, 334016 (cases 723966, 723975, 724067, 724148) | **OBSOLETE 7 Dec** (QA lead option B: production the same; blank records made by QA on production, L0750); comment added; "SV-13898 - " title prefix removed from the 4 cases |

**From 7 Dec 2026 (QA lead): new story defects are not assigned to Parth — the link goes to the QA lead (L0751).**
| 17 | [SV-13906](https://shopview.atlassian.net/browse/SV-13906) | IBS batch invoice PDF prints the shop's own term name (S8-R8 says own names never reach IBS); batch CSV has no due date — question to Chris; production compared (same files, no own terms there) | SV-11677 | 334094 · https://tms.shopview.com/cases/724058 | 7 Dec, QA lead "1. A"; **not assigned** (L0751). **OBSOLETE 7 Dec 10:26 EST** — Chris: PDF is the printed invoice (S5-R11), batch file unchanged; S8-R8 corrected (PRD v16, story updated, verified). 334094 Passed on it; case text to align awaits the QA lead |
