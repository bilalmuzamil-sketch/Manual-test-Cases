# Location Logos — what we can learn from Mudassir's cases (worker A: folders 1, 2 and 5, 42 cases)

Proposals only. Nothing here changes a rule or a skill until the QA lead says yes (Rule 72).

## Worth adopting

1. **A QA question ticket to the PO before testing, with the PO's answers in the same ticket.** SV-13307 (25 Nov) got six answers the
   same day and one PRD change (v17, S2-R8a). Everything is in one place a developer also reads. Proposal: consider a Jira question
   ticket beside our question sheet when the PO prefers Jira; the sheet stays our format until the QA lead decides.
2. **Worked boundary numbers in the expected result.** 10002818 gives "600,001 bytes → 601 KB", 10002819 gives "1,250,400 bytes →
   1251 KB". A tester sees at once how "rounded up" works. Proposal: every rounding or limit rule gets one worked number in the case.
3. **Reading the tech plan's decisions for things a tester can try.** 10002811 (edit another location than the top bar, from D5),
   10002824 (same file again), 10002886 (SV-13194) and 10002950 (API compatibility) came from the tech plan or a related bug, not the PRD.
   We do this already (Rule 115); his set is a good reminder that bugs filed under the epic (SV-13194) need a case too.
4. **A note tying a case to a follow-up ticket.** 10002808 and 10002884 say the AccountingHub line must be rechecked when SV-13132 ships.
   Proposal: keep such notes for the QA lead or the suite record (not in tester text), so a later change finds the cases.
5. **Fast reaction to a PRD change.** 10005170 (S2-R8a) was written within a day of PRD v17.
6. **One list of test files for the suite** (600,000 and 600,001-byte PNGs, GIF, SVG, PDF renamed .png, very wide and very tall PNGs).
   Useful as a test kit; see "hurts" 2 for where it went wrong.

## Practices that hurt (with examples)

1. **Shared records that many cases change.** Almost every case uses "Heavy Duty (HD)" and "Lethbridge (LB)", and many of them change
   those locations: 10002811 gives LB its own logo, 10002803 and 10002826 give HD logo C, 10002801 moves HD back to the organization logo.
   So 10002797 ("organization logo selected everywhere"), 10002804 and 10002813 (LB "with no own logo"), 10002798 (empty box on HD) and
   10002802 (box shows "LOGO B again") pass or fail by the order they run in. **The two Story 1 failures in run 54 (10002802, 10002803)
   cannot be read as product failures until they are re-run on records made for each case** (their expectations are right and our copies
   keep them). Rule 137 and lesson L-11 are about exactly this.
2. **One precondition block pasted into every case.** All 42 cases list "test images: logoB.png, logoC.jpg, 600000-byte PNG, 600001-byte
   PNG, .gif, .svg, .pdf renamed .png, very wide and very tall PNGs", including cases that use none of them (10002795, 10002810). The
   wide/tall images are listed but no case in these folders uses them.
3. **Several actions in one step, one result for several steps.** "Edit HD → 'Use location logo' → upload logoB" (10002799), "Upload logoC;
   Save" then "Open existing invoice, open estimate, invoice a new WO" with one result line (10002826). When it fails, the tester cannot tell
   which action failed (Rule 135, L-08).
4. **Developer tools and developer help in manual cases.** "DevTools Slow 3G" (10002815, 10002816), "DevTools offline" (10002822),
   "block the upload request" (10005170), "dev breaks logo file" (10002825). A manual tester does not use these (Rule 114). Where a
   by-hand way exists we used it (turning the computer's network off, LL-A-28/29); the rest is listed as no manual case.
5. **"As today" with nothing to compare against.** "Blocked as today" (10002810), "Same as today for a no-logo shop" (10002812), "same
   place" (10002879). A tester cannot judge these (Rule 141); our copies state the exact result from the PRD or compare with the design picture.
6. **"Does not appear" without a control.** 10002809 ("Line never shown") and 10002884 (non-AccountingHub half) pass even if the tester is
   on the wrong screen (L-15). Our copies name what must show instead (the two logo options, the logo and pencil button).
7. **Labels that are not on the screen.** "Close window (X/Cancel)" — the design has no Cancel (10002800); "closes on X" — the toast's button
   is "Close" (10002821); "Save" — the button is "Save Details" (10002886).
8. **Plan codes and spec codes in tester text.** "D18", "tech D5", "Spec: S1-R1" sit in the preconditions and results (10002798, 10002879).
   They belong in the References field.
9. **A wrong requirement label.** 10002883 says "Spec: S5-E1" but checks the new 600 KB limit (S5-R3); S5-E1 (files accepted before the
   release are still accepted) had no case.
10. **Cases flagged Automated while their data is shared.** 75 of the 84 cases are flagged Automated; an automated run of order-dependent
    cases will give the same false failures as point 1. Worth telling the automation owner (Rule 65 is about our edits; this is information).
