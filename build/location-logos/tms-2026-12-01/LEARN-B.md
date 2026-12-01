# Location Logos — what Mudassir's folders 3 and 4 teach us (batch B, 1 Dec 2026)

Proposals only. Nothing here changes a rule or skill until the QA lead says yes (Rule 72). Examples are his TMS cases in
"3. Which logo each document prints" and "4. Final documents keep their logo" (42 cases).

## Worth adopting (proposals)

1. **Test pictures that name themselves.** He used the design's own names (ORG A, LOGO B, LOGO C, Heavy Duty, Lethbridge), so a
   tester can compare a printout with the design pictures at a glance. Proposal: every logo case uses a test picture whose words
   say which logo it is (we did this with "LL-S4-1 OWN", "LL-S4-4 ORG TWO" and so on).
2. **Say what the developers' tests cover.** 10002827, 10002829 and 10002859 end with a note naming the developers' render tests
   that check what a manual tester cannot reach. Proposal: when a behaviour goes to "no manual case", name the developer check or
   ticket that covers it, as he did.
3. **Record the app facts you trip over.** His note "The app does not open another location's work order without switching the top
   bar to it (SV-7262)" saved us from writing impossible steps. Proposal: such facts go to the project's facts file the same day.
4. **The two-tab ("stale tab") technique.** 10002948 reaches the tech plan's D19 case (a document opened while the top bar shows
   another location) by switching the top bar in a second tab. It is the only way the sources give for the signed-in location to
   differ from a document's, and we reused it in LL-B-32, LL-B-38 and LL-B-39.
5. **Asking the PO early, in one place.** SV-13307 got six answers and a new PRD version (S2-R8a) within a day. Our own questions
   still go to the Google Sheet the QA lead chose, but the speed shows the value of asking before the run starts.

## Practices that hurt (with examples)

1. **One shared precondition block for every case.** Every case lists an Admin, the organization logo, Heavy Duty and Lethbridge and
   nine test files (600,000/600,001-byte PNGs, .gif, .svg, a renamed .pdf, wide and tall PNGs) that most cases never use
   (lesson L-11, Rule 137). Example: 10002877 (voided credit memo) lists all nine files.
2. **Several actions in one step.** "Print, download, email and (if offered) batch print it" (10002827 to 10002838) and "Change HD to
   C and replace org logo" (10002868 to 10002935): when it fails, nobody can tell which action failed (Rule 135, L-08).
3. **Steps a tester cannot do.** "Switch top bar to LB; reopen and print" (10002828, 10002830 to 10002838) contradicts his own note
   that the app will not open another location's record without switching to it; "At HD create a part sale credit" (10002835,
   10002870) cannot be done because new part sale credits cannot be created; "Repeat in legacy invoice design" after an invoice exists
   cannot reprint it in legacy, because an invoice keeps the design it was created in.
4. **Passed results for steps that cannot be done.** 10002835 and 10002870 (part sale credit) show Passed in run 54. A result
   recorded for an action that does not exist hides a real gap. Proposal for the QA lead to consider: when a reviewed case contains an
   impossible step and a Passed result, tell the person who ran it, with the step quoted.
5. **Copy and paste across documents.** The statement and count sheet cases (10002839, 10002840) carry a third step "Run a report
   spanning both locations" and an expected "multi-location report", copied from the report case. 10002840 failed in run 54; with the
   wrong step in it, the failure cannot be read.
6. **Shared records changed by many cases.** Heavy Duty's logo is switched, replaced and switched back by most of folder 4, and the
   organization logo is replaced in 10002866 and 10002868 to 10002935 with no warning, so the cases depend on the order they are run
   in (Rule 137).
7. **Developer-only preconditions in a manual suite.** "dev corrupts HD logo file" (10002861), "dev/edge data" (10002862),
   "dev corrupts/removes HD's logo file in storage" (10002947): a manual tester cannot set these up (lesson L-14).
8. **Results a tester cannot judge.** "Same file/logo" (10002857), "(Loom demo)" (10002859), "Still B" with no check of the logo before
   the change (10002868 to 10002935), and no "Step N:" result anywhere.
9. **Whole stories missing.** No case covers Story 6 (release day), Story 7 (customer portal) or Story 8 (AccountingHub), nothing
   checks the look against the design pictures, and nothing checks what must stay the same (letterhead, totals, email bodies,
   QuickBooks). His suite was written against PRD v15; S7-E2 (v15), S8-R2/S8-N2 (v14) and the S3-N1 wording (v13) have no case.
10. **"Automated" on cases that cannot run as written.** 38 of the 42 cases in these two folders are flagged Automated although
    their steps bundle actions or cannot be done. The flag was set by Dipesh on 1 Dec; anyone automating from these steps inherits
    the same problems.
