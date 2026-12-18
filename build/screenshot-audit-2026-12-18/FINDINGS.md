# Screenshot audit, 18 Dec 2026 (Rule 131)

QA lead, verbatim: "Make sure that you verify the screenshots of those tickets which you have moved to ready for production too in this task, maybe the other tickets also have bad images".

Scope: every ticket this account moved to Ready for Production / QA Complete in the last 10 days (JQL `status CHANGED TO ("Ready for Production","QA Complete") BY currentUser() AFTER -10d`), 34 tickets. 24 of them have no pictures (SV-12303..SV-12321 Bill To stories). The account is shared, so some of these moves may be the QA lead's.

Every picture was downloaded from Jira itself (what the reader sees) and looked at: 60 files + 2 duplicate uploads on SV-14207 (byte-identical to 66260).

## Result
| Ticket | Status | Pictures | Clean | Faulty |
|---|---|---|---|---|
| SV-13947 | Ready for Production | 1 (replaced today) | 1 | 0 |
| SV-14000 | Ready for Production | 1 (replaced today) | 1 | 0 |
| SV-14053 | Ready for Production | 2 (replaced today) | 2 | 0 |
| SV-14207 | Ready for Production | 5 | 1 (66259, text card) | 4 |
| SV-14105 | Merged to Staging | 10 | 0 | 10 |
| SV-14102 | Merged to Staging | 4 | 0 | 4 (2 are text cards with large empty areas; 65941 boxes touch the text) |
| SV-14101 | Merged to Staging | 7 | 0 | 7 |
| SV-14093 | Merged to Staging | 3 | 0 | 3 |
| SV-14092 | Merged to Staging | 15 | 0 | 15 |
| SV-14081 | Merged to Staging | 7 | 0 | 7 |
| SV-14080 | Merged to Staging | 2 | 0 | 2 |
| SV-14077 | Merged to Staging | 4 | 0 | 4 |
| SV-14072 | Merged to Staging | 4 | 0 | 4 |

The same faults repeat in every faulty picture (one generator, positions placed by eye):
1. box lines drawn touching or through the text they mark (e.g. SV-14105 66128 "This work order is now billed…", SV-14101 66123 "Billed to…", 66124 "$20.00");
2. long pointer lines from each box to a caption in the right margin, running across the screen content (through fields, buttons, a profile menu on SV-14072 66051);
3. screenshots cut through a column (SV-14207 66258 and SV-14105 66130 "Net Amou…");
4. two full screenshots squeezed side by side until the text can't be read (all T*-named pictures, SV-14105 65945/65946, SV-14092 65929..65932);
5. text cards with most of the picture empty (SV-14105 66134, SV-14102 66125/66126).

## What can be re-taken
- Pictures of the FIXED behaviour (SV-14207 4; the Bill To retest pictures named Screenshot-* / SV-140xx-*-2026-12-14, 37 files) can be re-captured on staging, where the fixes now are. Exception: SV-14105 66171 shows behaviour during a core outage that cannot be reproduced at will.
- Pictures of the BUG before the fix (T*-named and S06, 19 files) cannot be re-taken: the Bill To QA branch has moved on, staging has the fixes, and Bill To is not on production. The raw screenshots were not saved anywhere in git.

## QA lead's scope ruling (18 Dec 2026)
- "Leave Bill To tickets": the 9 Bill To tickets' pictures stay as they are.
- Then clarified, verbatim: *"I was referring to the screenshots correction for the tickets from this task and to ensure that you are not making the same mistake of doing wrong annotations again like you did on this task"* (filter 10069, Stefan Mitrovic's TESTING STAGE tickets).
- So the correction scope is this batch only: SV-14053 (84003), SV-14000 (84008), SV-13947 (84009). All three were already rebuilt per Rule 131, posted and read back. **SV-14207 is out of scope and was NOT changed** (re-capture work was stopped before anything was written to Jira).
- Remaining tickets in the batch (SV-13949, SV-14179, SV-14155, SV-11149) are annotated with annotate_exact.py from the start.
