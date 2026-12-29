# Ship To: is every test build verified? 29 Dec 2026
Order (QA lead): "Start now, verify all the Ship To test cases". Run 70 read live 05:44 to 06:00 UTC: 553 tests (4 new since 28 Dec: C10008661 to C10008664), nothing written.
Tool: `checked_since_change.py` (compares the text when our check line was written with the text now; L0119).

| Group | Tests |
|---|---|
| Verified, text unchanged since the check | 370 (358 Ready, 12 developer-only checks: C10005550, 5551, 5564, 5596, 5605, 5658, 5676, 5677, 5779, C10007825, 7826, 7897) |
| Walked 28 Dec, ending line not written | 40 (`walked-not-written.json`) |
| **Reworded on 24 to 26 Dec, after our check** | **119** |
| **New, never looked at** | **4: C10008661 to C10008664** (phone number in one piece on the other prints, SV-15020) |
| Run on staging against records from before the release | 16, passed 26 Dec by the running session; not ours to redo (his ruling) |
| Retired | 4: C10005574, C10005682, C10005708, C10005890 |

**Correction of my 28 Dec note:** "everything else carries a check later than its text" was wrong. I had looked only at what was reworded that day.

**The 119.** 86: one sentence added to a step, 'If a "New Line" window opens by itself, close it with its X.' The window was met on 28 Dec on a work order with no line; step numbers still match the expected results (checked on all 549 not retired). To see once more on each kind of page.
33 with other new words: C10005538, 5539, 5593, 5594, 5637, 5698, 5723, 5765, 5782, 5784, 5812, 5813, 5818, 5819, 5820, 5821, 5825, 5833, 5895, C10006539, 6551, 6562, C10007814, 7834, 7838, 7839, 7851, 7899, 7900, 7901, 7905, 7906, 7912.
Of these, already seen on screen by us and recorded: the API page words (`OBSERVED-UI-LABELS-sv13430.md`, w121 to w129: C10005782, 5784, 7814), "Delete Address" (C10005825, 6562), no red "!" icon and the blue + and x inside the field (C10005813, 5818 to 5821).
Still to walk: the four new ones, 5538/5539/5593/5637/5723/7851/7899 to 7901 (shortened steps), 5765/7834 (icon beside the gear), 5594, 5698/6539 (records only a developer can prepare), 5812, 5895, 6551, 7912, and the New Line step per kind of page.

## Result on STAGING, 29 Dec, v26.52.4-487fd3d (same version 06:07 and 06:38 UTC)
QA lead, 29 Dec: "The Branch for SHip To is staging". So the site is staging, not sv13755; the line above that asked for sv13755 is superseded. Nothing was written to TMS. List: `seen-on-staging-2026-12-29.json`. Records: ours, "Test-SV-13430 ...".

| Seen | Result |
|---|---|
| New C10008661, 8662, 8663, 8664 | as written: phone in one piece, nothing cut (S2-76467, S2-76468, P2-3483, P2-3484, group print of S-76469 and S-76470). The app writes the phone "(250) 555 - 0131", the tests "(250) 555-0131" |
| The added sentence about the "New Line" window (86) | that window has an X and it closes |
| C10005538, 5539, 5637, 5723, 5765, 5782, 5784, 5812, 5813, 5818 to 5821, 5825, 5895, C10006551, 6562, C10007814, 7834, 7851, 7899 to 7901 | the new words match the screen, except the points below |
| Settings > Taxes, Delete greyed out or not (code of this part is new in this version) | right after a second reading, all states; see point 5 |

**Points found (nothing changed):**
1. C10005593 step 2: on a phone the Customer card is not there until the pencil at the top right of the work order box is tapped. That instruction was taken out on 26 Dec; C10005634 and C10005829 still have it.
2. C10005536, 5673, 5722, C10007814: the step says "Confirmation window"; the window is titled "Delete Address" (Chris, 24 Dec: the title stays).
3. C10005637 set-up: a closing quote is missing after the name ending in #.
4. C10007850, 7851, 7899, 7900, 7901 set-up: names "the script named in this feature's setup notes"; the notes file (`SETUP-NOTES.md` of the test-writing session) names no script and a hand tester has neither.
5. Settings > Taxes keeps its list for 30 seconds. Coming back sooner shows the old state of Delete: C10007805, 7806, 7807, 7820, 7821, 7829 can look failed. Reload the page, or wait. Not new in this version (L0121).

**Not looked at today:** C10005594, 5698, C10006539 (records only a developer can prepare; only their set-up words changed) and C10007838, 7839, 7905, 7906, 7912 (developer-only checks).
**QA site against staging:** the program of sv13755 on 28/29 Dec (6efa9de) and staging (487fd3d) differ in three files, all about how the app works out whether a tax may be deleted. All 159 tests above were also run on staging by the running session (26 and 28 Dec).
**Settings:** Legacy invoice layout on staging was on for about two minutes and is off again, read at 06:38 UTC. sv13755: Remit To and Legacy put back and read.

## Written, 29 Dec 07:21 UTC (QA lead: "Yes", to the wording of 22 tests and the last-checked line on 159)
Tool: `tms_ship_to_1229.py` (one update per test, read back; other words unchanged). Its permission in `tms_client.py` is closed again.
- Five corrected tests looked at once more on staging, v26.52.4-487fd3d, 07:11 to 07:18 UTC, `probe/v43_51_last5.mjs`: C10005536, C10005673 ("Delete Address" window, address gone, asset back to This customer), C10007806 (invoiced: Delete can be clicked; reversed: greyed out), C10007807, C10007829 (Delete can be clicked straight after the delete, with the reload).
- Wording: C10005593, C10005536, 5673, 5722, C10007814, C10005637, C10008370 to 8379, C10007805, 7806, 7807, 7820, 7821, 7829. Last-checked line: 119 tests with today's staging build, 40 with their own check of 28 Dec. C10005635 keeps its mark "run for the tester in the test browser". C10005593 keeps its 23 Dec line (not in the approved 159).
- Run 70: 549 entries with results compared before and after, 0 changed; every entry shows the newest wording except the retired C10005682.
- Text checks on the 160: 9 flagged before, 8 after; the 8 are the screen's own word "Open API", a quoted requirement number, and one developer-only test.

## Ready for the test-running session? YES (29 Dec)
553 in run 70: 515 Ready (511 passed, 4 never run), 18 developer-only (passed), 16 staging-before-the-release (passed), 4 retired. See `HANDOVER-TO-TEST-RUNNING-2026-12-29.md`. To run now: C10008661 to C10008664.
SV-15114 (own address saved without asking, clearer message on closed jobs) moved to "In Progress" on 29 Dec: when it arrives, 14 drafted tests come in and C10005583, C10005584, C10005822, C10005884 change.

