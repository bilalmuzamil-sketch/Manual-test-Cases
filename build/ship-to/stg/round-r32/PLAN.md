# Round r32: the same tests again on Staging v26.52.5-e27884c

- **Why:** while round r31 ran (29 Dec, 20:16 to about 22:45 UTC) the page of Staging said v26.52.5-15cfb97, but its server still ran older code. Seen on credit memos whose tax has two rates: SV-14408 (in 15cfb97) was refused by QuickBooks 6 times before 22:45 and went over 5 times after it, with the same records; a brand-new tax went over at once (S2-83143, CM-5251). So r31 does not prove the server part of 15cfb97.
- **What is new in e27884c against 15cfb97** (`git log 15cfb97..e27884c`): the VIN field of New / Edit Asset, ShopCoach, fault codes, event handlers of the server. Nothing about Ship To, invoices or QuickBooks.
- Same lists as r31 (`round-r31/PLAN.md` says why each group). Results of r31 that already ran on e27884c count (start time 22:55 UTC).
- Made by `next_round.py 31 32 e27884c <epoch>`.
