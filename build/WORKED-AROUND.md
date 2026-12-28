# Faults my scripts go round (Rule 182): each with its ticket or decision
A row without a ticket or a decision is open work and is put to the QA lead.

| # | What happens in ShopView | What the script does | Seen | Ticket or decision |
|---|---|---|---|---|
| 1 | Saves that touch a tax re-check every tax of the company one by one: 51.6 s with 578 taxes and seven tests side by side, 2.6 s with about 280 | left-over test taxes deleted on Staging; every test deletes its own (`ST_TIDY`) | 28 Dec 2026, Staging; times in `ship-to/evidence/slow-tax-save-1228/times.txt` | SV-15078 (Dipesh, 28 Dec). QA lead 28 Dec: no comment; test the fix when it comes, first make several hundred taxes again |
| 2 | Leaving a work order or merging assets: red "Not found. Please try to resolve this." / "Failed to load vehicle data." although everything was saved | the two messages are accepted by name | 23-24 Dec 2026, test site and Staging | SV-14886 (Ready for Production, read 28 Dec 2026) |
| 3 | "This section could not load. Your connection may have dropped. Reload the page to try again." on a page opened by its address | reloads the page | 31 times in five days, mostly Finance; test site, Staging, once Production | by design: the page says this when one of its program files does not arrive (`ErrorBoundary.vue`, SV-11183 Done). My connection from the cloud machine; no ticket. Not seen by hand |
| 4 | Reading a work order gets no answer in 30 s | asks again, up to three times | three times, Staging | same busy moments as row 1; watch after SV-15078 |
| 5 | After "work as another user" the first call answers "not signed in" | signs in again and repeats | once in a full run | only the test sites' quick sign-in; nothing a customer uses |
| 6 | New Timesheet: letters that match no name crash the window | types only a listed name | 27 Dec 2026 | SV-12503 (Ready to Fix) |
| 7 | The list of taxes answers with a red "Ooooops! An error occurred" when a tax is deleted at the very moment another page loads the list (server error SHOPVIEW-API-3AS: 8 times on Staging since 26 Dec, never on Production in 90 days) | nothing; it only happened while my clean-up deleted hundreds of taxes | 28 Dec 2026 09:39 UTC | no ticket of its own: same one-by-one loop as SV-15078; told to the QA lead 28 Dec |
| 8 | Receiving parts fails with a server error when a line has no inventory part | not worked around; seen once in the server log at 09:58 UTC | 28 Dec 2026 | SV-15018 (Open) |
| 9 | Deleting a time entry that is still running, straight through the server, answers with an error (SHOPVIEW-API-2RZ, 220 times on test sites, never on Production in 90 days) | my clean-up script does this; no button of a screen checked yet | 24-28 Dec 2026 | no ticket: no screen uses this call (the screens send `technician-tasks/delete`, read in the program 28 Dec 2026), so no user can meet it; only our scripts do |

Looked at and no fault: Save in Edit Customer does nothing in the first seconds after the window opens; the whole window is greyed out with a turning circle then, and a second press saves (`e2e/tests/154-save-at-once.spec.ts`, 28 Dec 2026).
