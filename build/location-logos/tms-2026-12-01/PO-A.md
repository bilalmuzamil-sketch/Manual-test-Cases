# Location Logos — new questions for Chris Ward (worker A: Stories 1, 2, 5; boards Main and Organization)

Drafted 1 Dec 2026 from PRD v17 (Confluence 1020198918, 25 Nov 2026), the tech plan (21 Nov 2026, PRD v15 baseline), the design export
of 1 Dec 2026 and the Jira tickets under SV-12801 (SV-13307 answers included). Only two questions survived the checks: each one is
either a disagreement between two sources or something the source leaves open that a tester must judge, and none is answered in
SV-13307 or settled by another sentence in the PRD, the design or the tech plan. Format chosen by the QA lead: Google Sheet; these
rows are for the coordinator to merge.

Checked and NOT asked (settled by a source): the order of the Logo label, options, AccountingHub line, upload box and red text (design
board 3 and tech plan D18); the two different picker looks for location and organization (design boards 2 and 4, D18); whether a refused
file clears the red no-logo text (Story 1 Error Handling: it stays until "Use organization logo" is chosen or a logo is uploaded);
whether S2-R8a's "Save & Close without a new file saves the other changes" can save a location on "Use location logo" with no logo of its
own (S1-N2 says it never can); SV-13194 in this release (SV-13307 answer 4); the epic text (SV-13307 answer 6).

---

## Q-A1 · Upload failure message — what words should the tester see?

**Project / feature:** Location Logos · Settings > Locations, location logo upload (Story 2), and the S2-R8a failure.

**Question.** When a location logo upload fails for a reason other than size or file type (for example the connection drops), the PRD
says ShopView "shows the same error message ShopView shows today for that failure". The design draws no failure state, so a tester has
no words to check. What should the tester accept?
- **(a)** You give us the exact words of today's message for a failed logo upload, and the case checks them word for word. **(our suggestion)**
- **(b)** Any error message that says the upload failed is a pass; the words are not checked.
- **(c)** The tester compares the message with the one Settings > Organization shows on production for the same failure, both seen in
  one sitting.

**Why we suggest (a):** it is the only option where the case can catch a wrong or missing message; (b) passes a confusing message, and
(c) asks a tester to make a logo upload fail on production.

**What we know:** PRD v17 Story 2 Error Handling: "Any other upload failure (for example a lost connection or a server error) shows the same
error message ShopView shows today for that failure." S2-R8a: "ShopView shows the same error message it shows today for that failure".
Tech plan NFR-007: "Keep existing generic upload failure contract." Our draft case for this ("A failed upload keeps the saved logo in the
box") checks only that an error message appears until you answer.

**Where we found it:** PRD v17 Story 2 (Error Handling and S2-R8a); tech plan section 1 (NFR-007); design page 1 (no failure picture).

---

## Q-A2 · Story SV-12957 and the six verification tasks do not have S2-R8a

**Project / feature:** Location Logos · Upload a location's own logo (Story 2).

**Question.** PRD v17 added S2-R8a on 25 Nov 2026 (your answer 5 on SV-13307). The story ticket SV-12957 still lists S2-R1 to S2-R8 only,
the verification tasks SV-13220 to SV-13225 say "Source: Location Logos PRD (page version 15)", and the tech plan's requirement list
(FR-001 to FR-079) is also on page version 15. Should the story and the tasks be brought up to v17?
- **(a)** Yes: add S2-R8a to SV-12957 and point the tasks and the tech plan at PRD v17. **(our suggestion)**
- **(b)** No: the PRD is the source; the ticket and the tasks stay as they are.

**Why we suggest (a):** developers and the verification tasks read the story, so the one v17 rule could be built or checked without
it; the change is one line in each place.

**What we know:** SV-12957 "Requirements" ends at S2-R8; SV-13220 to SV-13225 each end "Source: ... (page version 15)"; the tech plan's
"PRD baseline" is page version 15 (21 Nov 2026). SV-13307 answer 6 updated the epic only.

**Where we found it:** Jira SV-12957, SV-13220 to SV-13225 (read 1 Dec 2026); tech plan section 0 "PRD baseline"; PRD v17 change log row of
2026-11-25.
