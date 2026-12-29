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

**Blocked:** the sign-in for sv13755 has ended. Records script for the four new tests is ready: `probe/v43_41_seed.mjs ph`, then `v43_14_inv.mjs pPH11,…`, `v43_42_print.mjs`; group print as in `probe/w73_ahprint.mjs`.
