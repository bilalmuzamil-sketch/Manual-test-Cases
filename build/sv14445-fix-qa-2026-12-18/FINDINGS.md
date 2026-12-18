# SV-14445 — QA on the fix branch (18 Dec 2026)

QA lead's choices for this ticket: API mode, no recording, no technical section. Ticket TESTING QA, developer Dipesh,
QA Assignee Bilal. No Powertools plan; PR #5071 (front end only, Invoice.vue + spec) test plan mirrored.
Branch https://sv14445.qa.shopview.com, index last-modified Fri 18 Dec 2026 10:36:20 GMT (after PR head 8ddb413,
09:14 UTC), app-version reads v26.50.3-4c1633a (the develop base it merged). Location South Dallas Service Center
(the branch's default; it shows an unrelated "IBS Location ID is not configured" toast). Before = Staging
v26.50.3-4c1633a (develop, without #5071), US Location. Production has no Bill To yet, so Staging is the before.

**COMPARISON ONLY (all slow/offline/failed states):** made in the test browser — the Bill To save request held back
(6 s, or 0.8 s/0.3 s), the warning's code held 3 s (served from memory so it also loads offline), a forced 500 on the
Bill To save, or the browser switched offline. Not a ShopView feature; users cannot do this.

Seed (branch): customer Abbey Custom Harvesting (contact Ryan Murphy, 2020 Ford Transit), one $100 fixed line,
discount "ZZAUTOTEST big discount" $90,000, mileage 12345, line + work order completed. Bill To picked = first other
customer in the list: **Abbott & Sons Well Drilling** (COD).

## Matrix (every cell observed)
| # | Case | Branch result | Verdict |
|---|---|---|---|
| 1 | Bill To changed in the gap after Create Invoice, Continue pressed while the save is still running (S-19852, S-19860) | warning stays open, spinner on Continue; invoice request waits for the save (save 18.33 s → create 18.70 s, one request, 201); invoice billed to Abbott & Sons Well Drilling; printed PDF: CUSTOMER Abbey Custom Harvesting / BILL TO Abbott & Sons Well Drilling, Terms COD | PASSED |
| 2 | Normal speed, no Bill To change (S-19853) | warning → Continue → invoice created, one request | PASSED |
| 3 | Bill To change first, then Create Invoice (S-19859) | invoice billed to Abbott & Sons Well Drilling | PASSED |
| 4 | Save fails after Continue (forced 500) (S-19854, S-19861) | "Invoice not created. The Bill To change could not be saved."; no invoice; Bill To stays This Customer | PASSED |
| 5 | Save fails before Continue (S-19856, S-19862) | same message on Continue; no invoice; Bill To unchanged | PASSED |
| 6 | Cancel while the save is running (S-19855) | no invoice; Bill To saved to Abbott & Sons Well Drilling | PASSED |
| 7 | Offline before picking (S-19857, S-19863) | "Invoice not created. The Bill To change is waiting for a connection."; back online the save goes through; no invoice created by itself | PASSED |
| 8 | Connection lost right after the save (S-19858, S-19864) | "Invoice not created. The connection was lost before the work order could be reloaded."; no invoice; back online Bill To shows the new payer | PASSED |
| B | BEFORE on Staging, case 1 (S-46033, S-46034, S-46045) | warning closes at once, no invoice request, no message; Bill To ends on 10 Trucking with no invoice; Create Invoice still offered | bug reproduced |

The two "Ooooops! An error occurred" toasts in cases 4/5 come from the forced 500 itself (the app's general error
toast), shown next to the fix's own message.

Not tested: a real slow network or a real phone; the review step and two-tab behaviour (the PR says they are unchanged
and out of scope). Logs: /tmp only for runs before the exhibit runs; exhibit runs in ev2/*x.

## Posted (18 Dec 2026)
Comment **84027** (OVERALL QA STATUS: PASSED, 8 of 8). Pre-post gate 12:21:32Z: branch index last-modified 10:36:20 GMT
and Staging v26.50.3-4c1633a unchanged; ticket still TESTING QA with only comment 83994. Pictures: 66334
SV-14445_before-staging.png, 66335 SV-14445_after-branch.png, 66333 SV-14445_messages.png (read back as attachments).
Then label QAcomplete + transition 10 → **QA Complete** (QA Assignee already Bilal), re-read: confirmed.
Repeat counts: cases 4, 5, 7, 8 observed 5 of 5 (S-19854…S-19876); case 1 twice; staging before 3 of 3.
Ready-made WO for the reader: **S14445-19877** (not invoiced).
Annotation check (Rule 131): before 3 marks, after 3 marks (+ PDF word boxes from pdftotext -bbox), messages = crops to the
measured toast (no box); every review crop viewed. Two of my own errors caught before posting: (1) a caption said
"Create Invoice still offered" on a 0.6 s screenshot where the button was still a spinner — removed; (2) toast crops first
caught a half-transparent fade-in, then page text cut at the window edge — fixed by waiting for full opacity and a
2800 px-wide window so the toasts sit on blank margin.
Tool fixes: annotate_exact.crop_snap searched outward/inward alternately and collapsed a crop to a 6 px strip — now
outward first, ≤16 px inward, picture edge counts as boundary, must keep ≥75 % of the requested rect.
Side note for the QA lead (not in the comment): the branch shows "IBS Location ID is not configured for location South
Dallas Service Center" toasts — a branch location setting, unrelated to this ticket.
Learning check: playbook §BN; lessons row.
