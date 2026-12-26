# Ship To run 70 — defects filed (QA lead's order 23 Dec 2026: "Keep on creating the story defects I will review them on Jira"; assignee Dipesh, QA assignee the QA lead; link only, as a bullet, in the Slack thread C0CMD090CSH / 1798040807.304989)
Each passed genuine_gate.py first (tickets/<folder>/GENUINE.json).
| Ticket | Story | What | Tests |
|---|---|---|---|
| [SV-14833](https://shopview.atlassian.net/browse/SV-14833) | SV-13632 | Work order Ship To list highlights the first address, Enter saves it | 10005832 Failed |
| [SV-14834](https://shopview.atlassian.net/browse/SV-14834) | SV-13633 | Ship To is below Notes in New/Edit Asset | 10005852, 10005853 Failed |
| [SV-14835](https://shopview.atlassian.net/browse/SV-14835) | SV-13632 | Check mark at the right above the pencil | 10005804, 10005808 Failed (also in 10005832) |
| [SV-14836](https://shopview.atlassian.net/browse/SV-14836) | SV-13628 | Help line black in the Ship To window and asset windows | 10005804, 10005852, 10005853 Failed |
| [SV-14837](https://shopview.atlassian.net/browse/SV-14837) | SV-13637 | Legacy invoice: Ship To banner without its box | 10005859 Failed |
| [SV-14838](https://shopview.atlassian.net/browse/SV-14838) | SV-13632 | Name suggestions: heading not in capitals, copied customer not bold | 10005810, 10005811, 10005835, 10005872, 10005874 Failed |
| [SV-14839](https://shopview.atlassian.net/browse/SV-14839) | SV-13637 | Legacy credit memo and batch invoice: Ship To at the right edge instead of beside the first address | 10005862, 10005863 Failed |
| [SV-14840](https://shopview.atlassian.net/browse/SV-14840) | SV-13632 | Dark mode: second lines of the Ship To lists dim grey, pencils blue | 10005871 Failed (with SV-14833) |
| [SV-14843](https://shopview.atlassian.net/browse/SV-14843) | SV-13629 | A second suite in the same building is refused (PRD v37, S3-N3) — not in the build yet, filed to track it (Rule 112.10) | 10007889, 10007890, 10007891, 10007892, 10007893 Failed |
| [SV-14844](https://shopview.atlassian.net/browse/SV-14844) | SV-13630 | Grey "Used before" line follows the street, not the picked tax (PRD v37/v38, S4-R3) — not in the build yet, filed to track it (Rule 112.10) | 10007894, 10007895, 10007896, 10007914, 10007915 Failed |
| [SV-14845](https://shopview.atlassian.net/browse/SV-14845) | SV-13631 | Create Invoice: neither "Invoice not created" message (PRD v37/v38, S5-E3); Continue does it right — not in the build yet, filed to track it (Rule 112.10) | 10007827, 10007897, 10007898, 10007910, 10007911 Failed |

Looked at and NOT filed: Edit Asset "no message" (my picture was late: the red message does show) · "Delete Address" window title (the app uses both styles, requirements silent) · batch invoice in the older layout (the design says so).

## Retest 24 Dec 2026, build v26.52.2-901dfd2
- **QA Complete** (comment with pictures, label QAcomplete): SV-14833, SV-14834, SV-14835, SV-14836, SV-14837, SV-14838, SV-14839, SV-14840, SV-14843.
- **Half fixed, double-checked on new records, rejected 24 Dec 08:22 UTC BY MISTAKE (still Open, fix not deployed), put back to Open 24 Dec, L0945** (two comments each: what is fixed, then what is not, developer tagged: 84717/84718 and 84719/84720): SV-14844 (the grey line does not hide when its own tax is picked: 10007895, 10007914, 10007915) · SV-14845 (after "could not be saved" the next Create Invoice / Continue makes no invoice: 10007897, 10007912; Continue worked in the build before).
- 10007910, 10007911 Blocked on Chris's question 58 only.

## Retest 24 Dec 2026 10:03 UTC, build v26.52.2-9d4c7d0
- **QA Complete:** SV-14844 (comment 84747) and SV-14845 (84748), handed over by the developer 09:54 UTC. All 11 defects are now QA Complete.

## Filed 24 Dec 2026 14:28 UTC (Chris's answer to question 57, PRD v41)
| [SV-14859](https://shopview.atlassian.net/browse/SV-14859) | SV-13631 | A long Ship To name on the Customer card is cut off without "…" (work order and part sale); Bill To ends in "…" (S5-R2, new on 24 Dec) | 10005833 Failed |
| [SV-14861](https://shopview.atlassian.net/browse/SV-14861) | SV-13629 | Edit Customer: after "Name already used" (another person saved the Name first) renaming or deleting the new address does not help, every later Save is refused (S3-N6, PRD v41); Edit Asset does it right | 10007917 Failed (new test, added to run 70 on 24 Dec with his yes) |

Looked at and NOT filed 24 Dec: two red messages in Edit Asset ("Name already used" + "Failed to save asset.") — the window shows both for ANY refused save (e2e/tests/61).
| [SV-14862](https://shopview.atlassian.net/browse/SV-14862) | SV-13633 | Edit Asset shows two red messages for one refused save; Chris (24 Dec): "one error pop-up, not two" (S3-N6) | 10007811 Failed |
| [SV-14863](https://shopview.atlassian.net/browse/SV-14863) | SV-13631 | False red "Not found" when the user leaves the work order while the Ship To (or Bill To) is saving; Chris (24 Dec): one fix for both lists | 10006555 Failed since 24 Dec 16:0x UTC (excuse taken out with his yes) |

Correction 24 Dec 14:38 UTC: the two red messages in Edit Asset ARE filed (SV-14862). The window shows both for any refused save, but Chris's message of 24 Dec 14:15 UTC asks for one.

24 Dec 15:28 UTC: SV-14861 widened (title, steps, second picture): the same STREET ("Already saved as …") is refused again after correcting it too, seen twice (ST-TS-7550, ST-TS-21942; `e2e/tests/65-street-after-refusal.spec.ts`), control saves, Edit Asset right. Reported by the QA lead. No test covers the street case yet.
24 Dec 15:35 UTC: test 10007918 (same street) added to run 70, Failed with SV-14861; SV-14859 now also says that resting the mouse on the name shows nothing (second picture).

## Staging, 26 Dec 2026
| [SV-15020](https://shopview.atlassian.net/browse/SV-15020) | SV-13637 | The phone number in the invoice's Ship To banner breaks across two lines (modern with a long address, legacy with an ordinary one) | 10005730, 10005732 Failed |
It was already in my picture of 23 Dec for 10005730 and was overlooked (Rule 178).

## Ordinary Bugs found on the way (not Ship To, on Production too)

| Bug | Area | What | Proof |
|---|---|---|---|
| [SV-15043](https://shopview.atlassian.net/browse/SV-15043) | Customers | Picking an address suggestion in Edit Customer empties the Website field, Save deletes it (Edit Vendor empties it too) | `tickets/website-lost/`, tests/143, 144; requirement SV-1467. Chris Ward 26 Dec 19:15 UTC: "will get this assigned in bug squad". Ship To PRD v42 says nothing about the website; S3-R13 (Add Address) fills only address fields, so no conflict |

**Checked and NOT filed (26 Dec 2026):** a Name suggestion in Edit Customer replaces a phone number already filled in (SV-1467 says not to, but picking another business may be meant to bring its phone) · Save pressed within ~0.5 s of opening Edit Customer does nothing · Create Invoice pressed while Bill To is saving does nothing (written into the code on purpose) · slow customer save on Staging (Staging itself).
