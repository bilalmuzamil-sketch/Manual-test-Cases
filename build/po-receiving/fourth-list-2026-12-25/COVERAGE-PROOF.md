# PO and Receiving, fourth list: coverage proof for the 3 removed tests (Rule 155), 25 Dec 2026

| Removed test | What it checked | Where that is checked now |
|---|---|---|
| C10007738 (PR-D-67, held on question 33) Design: Quick Receive's greyed-out button names what is missing | The tooltip lists everything missing at once ("Still needed: Vendor from the list, Vendor Invoice #, at least one part.") | Settled by answer 33: the tooltip shows only the first thing missing. PR-S6-74 (C10006990) checks each message in order; PR-S6-84 (new) checks the job endings; PR-S6-28 (C10006944) and PR-S6-73 (C10006989) check the number and date messages |
| C10007730 (PR-D-78, held on question 55) Design: Mark Reviewed clears Needs Freight Review on the work order | (1) the flag with the amounts and the difference; (2) Mark Reviewed clears it; (3) "Freight reviewed." message; (4) the Audit Log entry with who and when | Settled by answer 55: on the credit and the vendor invoice, not on the work order. (1) PR-S11-42 (C10007169); (2) to (4) PR-S11-41 (C10007168); the vendor invoice page: PR-S11-48 (new) |
| C10007251 (PR-S13-78, held on question 61) The QuickBooks bill shows both PO numbers | One vendor invoice over a work order PO and an inventory PO: the bill shows both PO numbers | PR-S17-16 (C10007484), live: same setup, and its last step reads "Its note lists both PO numbers: the work order PO and the inventory PO." |

Each surviving test was read in full before the removal was proposed.
