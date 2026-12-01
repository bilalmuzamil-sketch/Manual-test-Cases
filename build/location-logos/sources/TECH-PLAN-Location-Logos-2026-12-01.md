# Location Logos — Technical Implementation Plan

**Date:** 2026-11-21  
**PRD:** [Location Logos](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1020198918) — Confluence page version 15 (no separate PRD version label)  
**Jira epic:** [SV-12801](https://shopview.atlassian.net/browse/SV-12801)  
**Design:** [Location Logos canvas](https://claude.ai/artifact/T6vYmLwRcjmVv8MLTmz99A), pages 1–4; opened and verified 2026-11-23 (source + board screenshots)  
**Tech stack:** Symfony/PHP, Doctrine/MySQL, private file storage; Vue/Quasar/TypeScript/TanStack Query; separate Laravel/Vue customer portal  
**Estimated complexity:** High — financial-document preservation and concurrent deployment; the portal needs verification only

## 0. Execution State

- **Status:** Planning complete (wizard done 2026-11-24). PRD v15, audited, every question answered, verification tickets SV-13220–SV-13225 created. Implementation has not started.
- **Current phase:** Ready for implementation: run /loop /implement on this plan.
- **Last completed:** Phase 10: verification tickets SV-13220–SV-13225 created and linked to the stories (2026-11-24).
- **Continuation:** Implementation starts at Phase 1. Before cutting the branch, create or pick the work ticket (no ticket, no branch); the verification tickets are the post-implementation checklist, not work tickets.
- **Related tickets in this epic (outside the PRD's scope, filed 2026-11-23):** [SV-13194](https://shopview.atlassian.net/browse/SV-13194) Bug — Settings > Organization upload discards unsaved organization edits (pre-existing on production; cheapest to fix in the Phase 4 Organization.vue change, see D17); [SV-13195](https://shopview.atlassian.net/browse/SV-13195) Task — clean up location logo uploads never saved (depends on Phase 1 storage; replaces NFR-008's "no automatic cleanup" for unattached uploads only).
- **Branch:** None. One branch/PR in core (the portal and AccountingHub need no code change); one quiet-time release followed by baseline/backfill commands; no separate compatibility release is required.
- **Phase commits:** None.
- **Open questions / blockers:** None. Q1–Q3, Q6 and Q7 are resolved; the design is verified.

| Item | Owner | Status / exact blocker | Blocks |
| --- | --- | --- | --- |
| Q1 | Product | Resolved in comment 1033076752 and PRD v13: keep each document's existing no-logo/default output; freeze final output; inspection unreadable exception remains. | None |
| Q2 | Product | Resolved in v13: portal header keeps ShopView placeholder; no header change. | None |
| Design | Agent | Verified 2026-11-23: all four canvas pages and their board screenshots inspected; every PRD screen rule matches. Two implementation pins recorded as D18. | None |
| Release direction | User + engineering | Quiet-time deployment, then baseline/backfill commands. Shared initializer protects original bytes; old-writer overlap must be controlled. | Detailed runbook/rollback checked in final audit |
| Q3 | User supplied data | Resolved: 932 organizations, 718 stored-logo markers, 214 absent; approximately 939358 final document rows across four owner tables. | None; staging measures actual elapsed time |
| Q6 | Product | Resolved in reply 1035960321 and PRD v14: S8-R2 reworded ("the letterhead ShopView supplies"), new S8-N2 (no AH location: AH's header with no logo, as today). No AH change. | None |
| Q7 | Product | Resolved in reply 1035206665 and PRD v15: new S7-E2, an estimate approval request opened in the portal keeps the logo it was sent with; the estimate in ShopView still shows the current logo. Closes the review page's OQ-1. No portal change. | None |

[Product answered both posted questions](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1020198918&focusedCommentId=1033076752); five source rules were updated in PRD v13. No Jira issue has been created or changed. Portal approval estimates keep the logo they were sent with (Q7, S7-E2), so no approval-estimate work is planned and stored approval copies are never rewritten. The async-PDF program remains separate; it is not a prerequisite or implementation phase of this PRD.

### PRD baseline

| | |
| --- | --- |
| **PRD version this plan is built on** | Unversioned PRD — Confluence page version **15**, published 2026-11-23; read in full 2026-11-24 |
| **Exact baseline text** | [Page version 15](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1020198918&pageVersion=15) |
| **Last audited against** | Page version 15, 2026-11-24 — scoped fresh-eyes re-audit of the v15 delta and every rev 9 change (coverage, consistency, 4 code claims); findings applied in rev 9. Full audit of the rest on page 14 (rev 8) |
| **Design baseline** | Canvas "Location Logos" (claude.ai/artifact/T6vYmLwRcjmVv8MLTmz99A), pages 1–4, published version 1795457581-4521; inspected 2026-11-23 |

**When the PRD changes:** diff the exact baseline against the complete current page, update requirements, decisions, phases and traceability, re-run the independent audit, then advance this baseline and add a revision row. A comment or changelog is not a substitute for the full diff.

### Plan revision history

| Rev | Date | PRD (page version) | Audited | What changed |
| --- | --- | --- | --- | --- |
| 1 | 2026-11-21 | Unversioned (12) | Pending | First draft; all eight stories mapped, unresolved fallback/design/rollout questions explicit |
| 2 | 2026-11-21 | Unversioned (12) | Pending | Posted approved Q1/Q2 comment; batched ENG decisions; narrowed E4 recommendation using the existing read-after-write pin |
| 3 | 2026-11-22 | Unversioned (13) | Pending | Folded in Product replies and all five changed fallback rules; design ownership corrected; coordinated async-PDF delivery under analysis |
| 4 | 2026-11-22 | Unversioned (13) | Pending | Restored PRD scope: removed async delivery phase and conditional async Product questions; existing PDF/count-sheet consumers remain logo-only changes |
| 5 | 2026-11-22 | Unversioned (13) | Pending | Adopted quiet-time deploy plus postdeploy commands; shared first-use/before-overwrite initializer; supplied two sizing queries |
| 6 | 2026-11-22 | Unversioned (13) | Pending | Recorded production sizing, closed Q3, selected bounded 500-row benchmark batches and separate organization baseline pass |
| 7 | 2026-11-22 | Unversioned (13) | Partial — page 13 | Independent audit: corrected credit capture, consumer traceability/ticket links, rollback labels, builder path and stale prose; AH-null boundary remains Q6 |
| 8 | 2026-11-23 | Unversioned (14) | Partial — page 14 (Q7 open) | Folded in v14 (FR-072 wording, new FR-078 for S8-N2, Q6 closed). Design verified and pinned (D18). Scope trimmed to the PRD: removed frozen ShopView default bytes (D15), historical-import re-homing (D16), Organization dirty-field fix (D17) and the portal command rewriting stored approval HTML; approval-estimate branding on hold pending Q7. Fixed traceability, phase and ticket mismatches |
| 9 | 2026-11-24 | Unversioned (15) | Page 15 (delta re-audit) | Folded in Q7 / v15: new FR-079 (S7-E2), approval copies keep the logo they were sent with. Removed the conditional approval-branding endpoint, template marker and portal read-time swap. Added the approval-send path to Phase 3 (logo from the work order's issuing location, not the top-bar location passed in). Fixed D12, which still described frozen ShopView bytes contradicting D15. Re-audit fixes: stale portal-rollback paragraph, D19 (estimates use the work order's location), S7-E2 edge-case checks, NFR-010 traceability, D12 wording. Phase 9: dropped rollback build R (D20); D15 and D19 now cite the PRD text they implement |

> 🛑 **About to implement? Run /loop /implement 2026-11-21-location-logos.md.** Route a whole-plan or single-phase request through that orchestrator; do not begin free-hand edits. If already in /loop /implement, continue there. The orchestrator maintains this state and dispatches every code edit, including one-line fixes, through the matching implementer/test-writer. Subagents execute only their assigned scope and do not invoke the orchestration loop. A live explicit user instruction can override this routing; receiving only the plan filename does not.
>
> 🎨 **Design access.** Design files are never copied into the repo; open them from the link. The canvas is a claude.ai/artifact link: use the **Artifact** tool with action "read". Its source is published as project/canvas.json plus project/Main.dc.html (page 1), Estimates.dc.html (page 2), Invoices.dc.html (page 3) and Organization.dc.html (page 4). Each board's screenshot is an asset, read one per call by the 32-character id after "_blob/" in those files. WebFetch and curl return 403. Project sub-agents can't open it, so the orchestrator passes the boards a phase needs into the agent's prompt. The boards are screenshots of a working prototype, so treat them as exact targets and follow D18 for control order and the two picker layouts. Document changes retain each live template's geometry.
>
> ⚡🔒 **Read Section 9 before every phase.** Every new read/write is tenant-scoped and authorized; lists/batches are bounded; immutable content is loaded by distinct revision, never per line/member; backfills are resumable and never one long deployment transaction.

---

## 1. Requirements (extracted from PRD)

The 76 numbered source rules of PRD v15 are preserved verbatim below as FR-001–FR-074, FR-078 (S8-N2, added in v14) and FR-079 (S7-E2, added in v15); each new rule takes the next free id. FR-075–FR-077 preserve the three unnumbered error-handling rules. Every functional requirement has an existing epic story; no new story is needed.

- **FR-001 (SV-12956; S1-R1):** The Edit Location and New Location windows show a Logo choice directly under Default Color: two radio options side by side, "Use organization logo" and "Use location logo".
- **FR-002 (SV-12956; S1-R2):** "Use organization logo" is chosen for every existing location on release day and for every new location.
- **FR-003 (SV-12956; S1-R3):** While "Use organization logo" is chosen, no upload box shows and the location prints the organization logo.
- **FR-004 (SV-12956; S1-R4):** Choosing "Use location logo" shows the location's upload box right below the choice (Story 2).
- **FR-005 (SV-12956; S1-R5):** The choice takes effect on Save & Close, not before.
- **FR-006 (SV-12956; S1-R6):** Choosing "Use organization logo" again and saving returns the location to the organization logo at once.
- **FR-007 (SV-12956; S1-R7):** Choosing "Use organization logo" again keeps the location's own logo.
- **FR-008 (SV-12956; S1-R8):** For an organization that uses AccountingHub, a line of small grey text sits directly under the two logo options and reads "Changing this logo also changes it on AccountingHub manual invoices, including old ones you reprint." (S8-R3).
- **FR-009 (SV-12956; S1-R9):** When the line shows, it shows on both New Location and Edit Location, whichever logo option is chosen, and it stays in place when the choice changes.
- **FR-010 (SV-12956; S1-R10):** After S1-R7, choosing "Use location logo" again shows the location's own logo in the upload box and uses it on Save & Close, with no new upload.
- **FR-011 (SV-12956; S1-N1):** If the user does not have the 'Page Access → Settings → App Settings' setting, they cannot open Settings \> Locations, as today.
- **FR-012 (SV-12956; S1-N2):** If "Use location logo" is chosen and the location has no logo of its own, Save & Close saves nothing and shows "Upload a logo for this location, or choose Use organization logo."
- **FR-013 (SV-12956; S1-N3):** On New Location, the window's own required-field checks (Name, Address, City and the rest) run first, as today; the logo message shows once those pass.
- **FR-014 (SV-12956; S1-N4):** An organization that does not use AccountingHub never sees the line, on New Location or Edit Location, whichever logo option is chosen.
- **FR-015 (SV-12956; S1-E1):** If the organization has no logo, a location on "Use organization logo" prints what each document prints today for a shop with no logo (S3-N1).
- **FR-016 (SV-12956; S1-E2):** Closing the window without saving leaves the location's logo choice as it was.
- **FR-017 (SV-12956; S1-E3):** If a new logo is uploaded and "Use organization logo" is then chosen before Save & Close, saving keeps the new upload as the location's own logo, unused (S1-R7); choosing "Use location logo" later brings back that new upload.
- **FR-018 (SV-12957; S2-R1):** With no logo yet, the upload box is empty with a pencil button; its tooltip reads "Add logo".
- **FR-019 (SV-12957; S2-R2):** With a logo, the box shows it with the pencil button; its tooltip reads "Change logo".
- **FR-020 (SV-12957; S2-R3):** The pencil button opens the file picker.
- **FR-021 (SV-12957; S2-R4):** An uploaded logo is used only after Save & Close. Closing the window without saving leaves the location's logo as it was.
- **FR-022 (SV-12957; S2-R5):** Accepted files: PNG or JPEG, up to 600 KB (600,000 bytes), the same rule as the organization logo.
- **FR-023 (SV-12957; S2-R6):** Saving with a new logo changes the location's estimates and future invoices; documents already final keep theirs (Story 4).
- **FR-024 (SV-12957; S2-R7):** A chosen file uploads at once and shows in the box.
- **FR-025 (SV-12957; S2-R8):** While a chosen file uploads, the box shows a spinner (over the current logo when there is one), and Save & Close waits until the upload finishes, then saves with the new logo.
- **FR-026 (SV-12957; S2-N1):** A file over 600 KB is refused before upload with "The file is too large (N KB). Allowed maximum size is 600 KB.", where N is the file size in KB, rounded up.
- **FR-027 (SV-12957; S2-N2):** A file that is not PNG or JPEG is refused with "Please upload a valid PNG or JPEG image".
- **FR-028 (SV-12957; S2-E1):** Uploading several files before saving: the last one shown in the box is the one saved.
- **FR-029 (SV-12957; S2-E2):** If the location's saved logo cannot be loaded for the preview, the box shows empty with "Add logo", and a new upload is one click away.
- **FR-030 (SV-12958; S3-R1):** Each document prints the logo in the table below, in both the modern and legacy designs.
- **FR-031 (SV-12958; S3-R2):** Printing, downloading, batch printing and emailing a document all print the same logo.
- **FR-032 (SV-12958; S3-R3):** A document a location issued prints that location's logo whatever location the user is signed in at.
- **FR-033 (SV-12958; S3-R4):** Statements, count sheets and report PDFs print the logo of the location shown in the top bar, including reports that span several locations.
- **FR-034 (SV-12958; S3-R5):** Switching location in the top bar changes the logo on the next statement, count sheet or report PDF printed; it never changes an issued document.
- **FR-035 (SV-12958; S3-R6):** The email attachment is the same file as the download.
- **FR-036 (SV-12958; S3-R7):** A location logo prints in the same place and inside the same size box as the organization logo prints today, on every document; a very wide or very tall image is scaled down to fit that box, as the organization logo is today.
- **FR-037 (SV-12958; S3-N1):** When there is no logo to print (no organization logo and the location is on "Use organization logo"), each document prints what it prints today for a shop with no logo. Estimates, invoices of every kind, credit memos, part sale credits, report PDFs and AccountingHub manual invoice letterheads print no logo. Imported invoices, purchase orders, vendor remittance slips, inspection reports, customer statements and inventory count sheets print the ShopView logo.
- **FR-038 (SV-12958; S3-N2):** An inspection report whose logo file cannot be read prints no logo, rather than the ShopView logo in place of the shop's.
- **FR-039 (SV-12958; S3-E1):** A document whose location cannot be found prints the organization logo.
- **FR-040 (SV-12958; S3-E2):** Any other document whose logo file cannot be read follows today's fallback for that document.
- **FR-041 (SV-12959; S4-R1):** A final document keeps the effective logo of its location at the moment it became final.
- **FR-042 (SV-12959; S4-R2):** Switching a location between the two logo choices, or changing its logo, never changes a document that is already final.
- **FR-043 (SV-12959; S4-R3):** Replacing the organization logo never changes a document that is already final.
- **FR-044 (SV-12959; S4-R4):** Only documents that become final after a change carry the new logo.
- **FR-045 (SV-12959; S4-R5):** Every way of opening a final document (ShopView, download, batch print, email attachment, customer portal) prints its kept logo.
- **FR-046 (SV-12959; S4-N1):** Estimates, purchase orders, remittance slips, inspection reports, statements, count sheets and report PDFs do not keep a logo; they show the current one (Story 3).
- **FR-047 (SV-12959; S4-E1):** A reversed invoice no longer exists. Re-invoicing the work order creates a new invoice, which keeps the logo current at re-invoicing.
- **FR-048 (SV-12959; S4-E2):** Closing the Create Invoice window undoes the invoice, as today; no logo is kept for it.
- **FR-049 (SV-12959; S4-E3):** A final document issued while the organization had no logo keeps what it printed then after a logo is uploaded: no logo, or the ShopView logo on an imported invoice (S3-N1).
- **FR-050 (SV-12959; S4-E4):** A voided credit memo keeps the logo it was issued with.
- **FR-051 (SV-12959; S4-E5):** Deleting a location does not change the logo of any final document it issued.
- **FR-052 (SV-12960; S5-R1):** The organization logo stays in Settings \> Organization, with the same upload box in the same place.
- **FR-053 (SV-12960; S5-R2):** Replacing it changes the logo of every location that is on "Use organization logo", from that moment on.
- **FR-054 (SV-12960; S5-R3):** Its upload rule becomes PNG or JPEG up to 600 KB, the same as a location logo.
- **FR-055 (SV-12960; S5-R4):** Every logo uploaded is kept, so a replaced logo still prints on the documents issued with it.
- **FR-056 (SV-12960; S5-R5):** For an organization that uses AccountingHub, the same line of small grey text sits directly under the organization logo and reads "Changing this logo also changes it on AccountingHub manual invoices, including old ones you reprint." (S8-R3).
- **FR-057 (SV-12960; S5-N1):** A file over 600 KB is refused before upload with "The file is too large (N KB). Allowed maximum size is 600 KB." (this replaces today's "...Allowed maximum size is 500kB" message).
- **FR-058 (SV-12960; S5-N2):** A file that is not PNG or JPEG is refused with "Please upload a valid PNG or JPEG image", as today.
- **FR-059 (SV-12960; S5-N3):** An organization that does not use AccountingHub never sees that line.
- **FR-060 (SV-12960; S5-E1):** Every file the organization picker accepted before release is still accepted.
- **FR-061 (SV-12961; S6-R1):** Every existing location is set to "Use organization logo".
- **FR-062 (SV-12961; S6-R2):** Each organization's current logo becomes the first logo on record for it, unchanged.
- **FR-063 (SV-12961; S6-R3):** Every invoice, imported invoice, credit memo and part sale credit already issued is locked to the logo it shows that day.
- **FR-064 (SV-12961; S6-R4):** After release, every document prints exactly the logo it printed the day before.
- **FR-065 (SV-12961; S6-N1):** An organization with no logo keeps today's no-logo output (S3-N1); its already-issued final documents are locked to it (S4-E3).
- **FR-066 (SV-12961; S6-E1):** Logos replaced before release cannot be restored; documents issued with them stay on the logo they show on release day.
- **FR-067 (SV-12962; S7-R1):** The portal header shows the organization logo, whatever the locations' choices.
- **FR-068 (SV-12962; S7-R2):** An invoice opened or downloaded in the portal prints the same logo it prints in ShopView, its kept logo included (S4-R5).
- **FR-069 (SV-12962; S7-N1):** If the organization has no logo, the portal header shows the ShopView logo, as today.
- **FR-070 (SV-12962; S7-E1):** A location changing its logo changes nothing in the portal header.
- **FR-071 (SV-12963; S8-R1):** The letterhead ShopView supplies carries the issuing location's effective logo at print time.
- **FR-072 (SV-12963; S8-R2):** If the issuing location cannot be found, the letterhead ShopView supplies carries the organization logo.
- **FR-073 (SV-12963; S8-R3):** A manual invoice does not keep the logo it was issued with: a reprint after the location or organization logo changes carries the new logo.
- **FR-074 (SV-12963; S8-N1):** ShopView makes no change inside AccountingHub.
- **FR-075 (SV-12956; Story 1 Error Handling):** Save blocked with no logo: the message "Upload a logo for this location, or choose Use organization logo." shows in red under the upload box and stays until the user chooses "Use organization logo" or uploads a logo. The same text shows as an error toast, which stays up to 2 minutes or until closed.
- **FR-076 (SV-12957; Story 2 Error Handling — refusal):** Both refusal messages show as error toasts that stay up to 2 minutes or until closed. The location's saved logo is unchanged.
- **FR-077 (SV-12957; Story 2 Error Handling — other failures):** Any other upload failure (for example a lost connection or a server error) shows the same error message ShopView shows today for that failure. Nothing is uploaded, the box keeps what it showed before, and choosing the file again tries again.
- **FR-078 (SV-12963; S8-N2):** A manual invoice with no AccountingHub location prints AccountingHub's header with no logo, as today.
- **FR-079 (SV-12962; S7-E2):** An estimate approval request opened in the portal shows the logo it was sent with, even after the location's logo changes. This is the one exception to S7-R2's rule that a document in the portal prints what it prints in ShopView.

### Non-functional requirements

- **NFR-001 (Analysis, enforcing PRD permissions):** Tenant and purpose scope every asset/source lookup and save. Keep existing permission grants; derive organization from trusted context. Portal assets require verified client/customer/document ownership.
- **NFR-002 (Analysis, enforcing S4):** Distinguish unresolved legacy capture, captured no-logo, and captured immutable asset. Captured absence must never fall through to the current logo; capture once on persisted issuance, not on read.
- **NFR-003 (Analysis, enforcing S4/S6):** Snapshot creation participates in existing invoice, carry-credit, credit-memo and imported-record write boundaries. Reversal/new invoice creates a new capture; void, recompute and reprint retain the original.
- **NFR-004 (Analysis + repository rollback rules):** Migrations are additive and previous-release compatible; retain legacy current-logo readers and writer mirror during compatibility. Never delete retained images or snapshots with a location/document.
- **NFR-005 (Analysis, existing batch/report consumers):** Use batched scoped read ports and bounded render-local asset reuse. No new per-member DB/S3 reads; cap memory independently of document count. Explicit reader/writer choice per touched read.
- **NFR-006 (Analysis, release safety):** Use resumable keyset backfill, bounded transactions and idempotent capture. Establish an old-writer drain/cutover barrier, immutable per-organization baseline and reconciliation; random UUID scans alone do not prove concurrent completeness.
- **NFR-007 (PRD S2/S5 + enforcement):** Validate PNG/JPEG and <=600000 bytes consistently on both boundaries; preserve actual MIME when serving/embedding assets. Keep existing generic upload failure contract.
- **NFR-008 (PRD S5-R4, settled review storage item):** Retain every saved, replaced or document-referenced logo version. No remove action is introduced. Cleanup of uploads never attached to a location is SV-13195, outside this plan's phases.
- **NFR-009 (PRD scope and Key Decisions):** Desktop settings only; no new feature flag, logo history entries, email-body/logo sync or AccountingHub issuance storage. Logo geometry follows each live template.
- **NFR-010 (Analysis, portal parity; enforces S7-E2):** Stored approval-estimate copies in the portal are never rewritten, regenerated or re-branded. Core renders the copy once at send time with the logo embedded as image data; the portal serves it unchanged. No read-time swap, approval-branding endpoint or release gate on historical markup.

### Document routing matrix (S3-R1)

| Document | Prints the effective logo of | Keeps its logo once final |
| --- | --- | --- |
| Estimate (any work order or part sale not yet invoiced) | Issuing location, now | No |
| Invoice: service, part sale, batch member, credit invoice | Issuing location | Yes, from the moment it is invoiced |
| Imported invoice | Its location | Yes, from the moment it is imported |
| Credit memo | The location it was issued at | Yes, from the moment it is issued |
| Part sale credit | The location of the invoice it credits | Yes, from the moment it is issued |
| Purchase order | The location that placed it, now | No |
| Vendor remittance slip | Its location, now | No |
| Inspection report | The work order's location, now | No |
| Customer statement | Logged-in location, now | No |
| Inventory count sheet | Logged-in location, now | No |
| Report PDFs (all reports, Technician Efficiency and Aging included) | Logged-in location, now | No |
| Customer portal header | The organization logo | Not applicable |
| AccountingHub manual invoice letterhead | Issuing location, now | Open (Story 8) |

### Clarifications & PRD comment outcomes

| Question/source | Asked via | Answer/status |
| --- | --- | --- |
| Intake | Engineering intake | “Nothing to add — analyze the PRD as-is.” No deviations requested. |
| Save during upload | Product PRD Review, comment 1025802271, page v11 | Accepted: spinner shows and Save waits for upload, now S2-R8. |
| Stories after Product review | Same review | Accepted process; SV-12956–SV-12963 now exist and contain every numbered rule. |
| AccountingHub issued-logo exception | PRD Key Decisions and resolved review OQ-2 | Accepted: manual invoices use current branding on every print; no AccountingHub code change or freeze in this release. |
| Existing picker/radio design | Resolved review OQ-5 | Design authority chose radios and reuse of organization's existing picker; whole-canvas inspection remains an agent-owned access check. |
| Logo size/placement | Resolved review OQ-4 | Same live per-template slot, wide/tall contained; no new sizing system. |
| Organization notice | Resolved review OQ-3 | Same exact notice on organization and location settings, only for organizations with Accounting. |
| Portal parity OQ-1 | Product review child page (still OPEN there; decider: engineering, portal owner) | Product: "the rule stands; any gap is fixed in the build". Engineering check: invoice HTML/PDF proxy core, so parity holds; header unchanged; no inspection/statement portal page, attachments stream original bytes. Approval estimates are stored copies taken when the request was sent, so they keep the logo they were sent with. Q7 closed it: Product added S7-E2 (keep as sent). |
| Q1/Q2 | PRD reply 1033076752; page v13 | Confirmed existing no-logo output, imported invoices keep their ShopView default, unchanged portal header. All five changed source rules folded in; exact original posted questions remain in Appendix A. |
| E1/E2/E4/E5 | User follow-ups 2026-11-22 | Design already linked; cutover explanation simplified; existing report connections retained. Async-PDF delivery was discussed but is outside this logo plan. |
| Q3 | User-run production SELECTs, 2026-11-22 | 932 organization-detail rows: 718 with logo marker, 214 without. InnoDB estimates: invoice 284644, imported 649991, CM 4448, legacy credit 275. Full results and queries below; files/throughput not inferred. |
| Epic summary drift | Source comparison | Epic still says checkbox/open AH question; current PRD and all eight stories settle radios/current AH logo. Follow current PRD; no silent Jira edits. |
| Q6 | PRD comment 1035862017; reply 1035960321; page v14 | Confirmed: the S8-R2 fallback is the letterhead ShopView supplies; new S8-N2 keeps AH's no-logo header for manual invoices with no AH location; no AH change. |
| Design | Canvas inspection 2026-11-23 | All four pages match the PRD. Pins: control order radios, then AH notice, then upload box; Organization picker keeps its own layout (D18). |
| Q7 | PRD comment 1035698178; reply 1035206665; page v15 | Confirmed: an approval request opened in the portal keeps the logo it was sent with (new S7-E2, FR-079); the estimate in ShopView shows the current logo. No portal change. |
| Scope trim | User request 2026-11-23 + fresh-eyes audit | Removed work no PRD rule asks for: frozen ShopView default bytes (D15), historical-import re-homing (D16), Organization dirty-field fix (D17), portal command rewriting stored approval HTML (NFR-010). |

Product accepted Q1/Q2 in v13, Q6 in v14 and Q7 in v15. No question is open. FR-075–077 are explicitly extracted error-handling rules, not newly invented scope. User-visible defaults, permissions, copy and limits otherwise follow the PRD verbatim.

## 2. Architecture Overview

Create Organization/Logos as a module inside the existing Organization context. It owns immutable logo revisions and published query/storage ports. OrganizationDetails owns the active organization pointer and release baseline; Workplace owns its saved source and retained own pointer. Invoice, CreditMemo, imported invoice and historical PartSaleCredit each own their capture-once reference.

~~~text
Settings upload -> Organization/Logos immutable revision (private bytes + metadata)
                  -> staged location id; no location changes yet
Save location -> authorized target context -> Workplace(source, retained own revision)

Persisted finalization -> writer effective-logo port -> owner.keepLogo(ref or absence)
Reprint -> owner's kept reference / immutable release baseline -> existing template
Current document -> explicit issuing or top-bar workplace -> effective-logo port

Portal invoice -> core kept HTML/PDF
Portal approval estimate -> stored copy as sent, logo embedded (S7-E2; never rewritten)
AH manual PDF -> existing core letterhead.logo_data_uri -> unchanged AH renderer
~~~

New cross-context reads use owning Application query ports; writes use owning aggregate repositories. No new Domain dependency on Connection, EntityManager or another context's entities/repositories. Legacy providers delegate at an Application seam; do not expand the old architectural violation. The historical importer delegates bounded persistence to VehicleService ownership instead of adding further foreign-aggregate writes.

The customer portal is a separate shopview-portal repository; it needs verification against its own checks, but no code change or PR (header unchanged per Q2, approvals kept as sent per S7-E2). Core's accounting UI and the separate shopview-accounting backend were both inspected. The existing manual-letterhead contract works for normal AH location rows, including when their core workplace is missing, AH location=null deliberately ignores the supplied logo; PRD v14 S8-N2 keeps that as today, so no accounting-repository change is planned.

## 3. Technical Decisions

| ID | Decision | Chosen by / rationale |
| --- | --- | --- |
| D1 | Append immutable LogoRevision bytes and metadata; keep compatible current-logo routes and legacy fixed-key mirror. | Agent: current logo_url is a temporary-path/existence marker, not immutable identity. |
| D2 | Upload location image before a workplace exists; claim it and source atomically on Save. | Agent: required by New Location, cancellation and retaining an unused own logo. Organization uploads remain immediate. |
| D3 | New wire fields are logoSource, locationLogo, locationLogoId and keptLogoUrl. | Agent, reconciled planners: explicit captured absence, no rename of unrelated legacy snake-case fields. |
| D4 | Owner-local capture-at + nullable revision is tri-state; capture only on persisted issuance. | Agent: null alone cannot distinguish unprocessed legacy rows from deliberately no logo. InvoiceBuilder also constructs unsaved estimates. |
| D5 | Validate target organization membership, then WorkplaceDecoratorInterface::runAs(target, operation) for target-owned reads/writes. | Agent: existing Settings can edit B while top bar is A. Use WorkplaceOwnershipQueryRepositoryInterface::belongsToCurrentOrganization; restore context/memoization in finally. No authorization exemption or narrowed access. |
| D6 | Batch document/revision metadata and use bounded render-local content reuse. | Agent: existing batch printing otherwise repeats DB/object-storage reads. No new Redis cache/dependency needed. |
| D7 | Never rewrite, regenerate or re-brand stored approval copies; no approval-estimate work in the portal. The copy carries the issuing location's logo from send time (Phase 3). | Product confirmed in reply 1035206665 and PRD v15 (S7-E2). |
| D8 | Retain established report connections and use the matching branding-query service; no blanket report-to-writer refactor. Existing writer-side issuance/capture remains writer; future async PDF adoption will consume the same stable logo identity. | Agent: renderer placement, queue scheduling and logo selection are separate concerns. Existing sync reports keep current routing. Any future async adoption owns its own data-connection decision outside this plan. |
| D9 | Core supplies current effective issuing-location logo in existing logo_data_uri; unresolved core workplace supplies organization fallback. | Agent, confirmed by Product in v14 (S8-R2, S8-N2): normal AH location rows consume it; AH location=null keeps AH's no-logo header as today. No ledger/event/schema/AH renderer change. |
| D10 | No logo cleanup or removal action. | PRD/agent storage choice: retain replaced and abandoned uploads; no history UI/audit or new quota introduced. |
| D11 | One quiet-time deployment followed immediately by organization-baseline initialization and restartable historical reference backfill. Reuse one baseline-before-use/change guard; do not wait for the large backfill to allow normal use. | User-requested direction, reconciled with backend planning: preserve original bytes before first replacement, drain old processes and protect only branding writes during any old/new overlap. No second feature release or broad app downtime. |
| D12 | Preserve each document type's existing absence/default policy. A final document captured with no logo keeps its type's no-logo output: nothing on invoices, credit memos and part sale credits, the ShopView logo on imported invoices (D15). Portal header unchanged. | Product confirmed in reply 1033076752 and PRD v13. Inspection unreadable remains the explicit no-logo exception. |
| D13 | Start with 500-row owner/tenant keyset batches; initialize 932 organization baselines separately from approximately 939358 historical references. Reuse existing scoped indexes unless measured need proves otherwise. | Agent, grounded in user-supplied production estimates. Benchmark runtime/lock duration in staging; do not infer a deployment duration from row counts. |
| D14 | Scope remains location-logo selection, immutable final-document branding, release baseline and existing document consumers. The separate async-PDF program is not included or a prerequisite. | Agent scope correction following user’s question: expose reusable logo read/capture ports, without building PDF queues, jobs, progress UI or migrating render infrastructure here. |
| D15 | No frozen ShopView default image. A final document captured with no logo prints its own type's no-logo output (D12): nothing for invoices, credit memos and credits; the bundled ShopView logo for imported invoices. No internal document_default purpose and no per-organization copy of ShopView's bytes. | Agent, scope trim: S4-E3 and S6-N1 ask that output stays as it printed; the captured no-logo state already guarantees that. Freezing ShopView's own wordmark bytes is not asked for. PRD-backed: S3-N1 and S4-E3 say an imported invoice issued with no logo prints the ShopView logo. |
| D16 | Import capture via strangler. ImportCommandHandler::saveBatch keeps its persistence, flush and reading-queue order and calls a VehicleService-owned capture step for each imported invoice. No new ImportHistoricalInvoices command and no repository saveBatch. | Agent, scope trim: the PRD needs capture at import (S3-R1 imported row, S4-R1), not relocation; api/.claude/reference/architecture.md puts that move on the "bigger or risky" rung, a separate SV-12051 ticket. |
| D17 | Organization.vue keeps today's form behavior around an upload. The existing refetch that overwrites unsaved name/address fields is a pre-existing bug, filed as SV-13194 in this epic and not part of this plan. | Agent, scope trim: PRD section 2 says the page gains only the AH line and the 600 KB limit. |
| D18 | Design pins from the canvas. Location window order: "Logo" label, two radios, AH notice (when shown), upload box, missing-logo red text. The shared picker keeps two layouts: Organization exactly as today (pencil above the image, no grey box); location as a grey box with the pencil on its top-left corner. | Agent, from canvas page 1 boards 2–5 and page 4. The PRD says both the notice and the box sit "directly under" the radios; the design settles the order. |
| D19 | Estimates take their location from the work order: the estimate view and the approval send pass the work order's own workplace to InvoiceEstimateDataProvider instead of the top-bar location. Logo and letterhead (name, address, phone) then both belong to the issuing location. | Agent, from the v15 re-audit: S3-R3 requires the issuing location's logo; both callers pass the top bar, which differs from the work order only in a stale tab or a direct API call (work orders are mapped organization-scoped). Changing only the logo would print location B's logo under location A's letterhead in that case; the PRD's business case says the letterhead already belongs to the issuing location. PRD-backed: the Business Case says "the name, address and phone at the top of an estimate or invoice come from the location that issued it", and S3-R3 says the same for the logo. |
| D20 | No separate rollback build R. The rollback target is the previous release; on roll-forward the backfill re-runs, and an organization logo replaced while rolled back is reconciled by hand. | User, Phase 9 review 2026-11-24. R would only help with a fault in the settings screens, because it carries the same rendering code. |

No new runtime package is required. Reuse private FileStorage, Symfony validation, existing Query integration, DOM parsing in portal and the organization picker visual pattern. Phase 9 will review these named engineering choices after the independent audit.

## 4. Database Changes

All changes are additive. Names below are planned schema, not a supplied final migration. Generate real-time migration names during implementation; never hand-pick a migration version.

| Table/mapping | Intended change | Previous-release compatibility |
| --- | --- | --- |
| New logo_revision; Organization/Logos/Infrastructure/Persistence/Doctrine/LogoRevision.orm.xml | BINARY(16) id/org, unique storage key, media type, byte length, SHA-256, created timestamp, purpose (organization/location); nullable attached workplace claim. | New table ignored by prior images. Index org/id; attachment lookup scoped by org/workplace. |
| organization_detail; OrganizationDetails.orm.xml | Nullable active logo_revision_id, logo_baseline_revision_id, logo_baseline_captured_at. Retain logo_url. | Prior inserts/hydration work; legacy marker meaning unchanged. Baseline timestamp distinguishes absence from uninitialized. |
| workplace; Workplace.orm.xml | logo_source VARCHAR(16) NOT NULL DEFAULT 'organization'; nullable location_logo_revision_id. | Old inserts get organization default; values live only in new columns, not old enums. |
| invoice, credit_memo, work_order_imported, part_sale_credit; each owner's mapping | Nullable logo_revision_id and logo_captured_at. | Old inserts remain legal. New readers tolerate omitted snapshot JSON properties; old readers ignore additive fields. |
| Optional owner capture indexes | Only measured, mapping-matched indexes for scoped reconciliation if staging access-path measurements prove a need. | Additive online indexes; no dropped indexes. Avoid redundant indexes against existing tenant/PK access paths. |

~~~sql
-- Illustrative only; the implementer authors and verifies actual migrations.
ALTER TABLE workplace
  ADD logo_source VARCHAR(16) NOT NULL DEFAULT 'organization',
  ADD location_logo_revision_id BINARY(16) NULL;
ALTER TABLE invoice
  ADD logo_revision_id BINARY(16) NULL,
  ADD logo_captured_at DATETIME NULL;
~~~

No cascade removes retained revision bytes when a workplace, invoice or imported document is deleted. Do not add a foreign-key/check/unique constraint the prior binary can violate. Any hand-authored FK is reviewed and registered in MANUALLY_MANAGED_FOREIGN_KEYS as required. No table/column rename, drop, tightening or down() operation belongs here.

Keep bytes outside per-document rows; millions of documents can reference a few revisions. Actual detected MIME is retained, including JPEG. Ownership claim can change once, but content identity/key/hash never changes.

### Data migration

Every existing/new location defaults to organization source. Capture each organization's actual logo bytes into immutable baseline once; logo_url alone is insufficient. Existing finalized documents immediately resolve unresolved state through that immutable baseline, allowing physical owner-local reference backfill afterward. New documents capture in their issuance/import transaction. Product confirmed that imported invoices keep their ShopView default when no uploaded logo exists. The captured no-logo state renders that default (D15), so no default bytes are copied. Preserve the approved absent/unreadable outcomes per document.

Imported records lack organization_id/status/created_at; derive ownership through verified existing location/import evidence, never the requester. Legacy credits derive through scoped parent invoice. Inventory orphan records and repair only with durable attribution. Do not invent an organization or resurrect financial content.

## 5. API Changes

All list shape/order/bounds remain as today. Add metadata with joins, no image bytes per list row.

| Endpoint | Request/response change | Authorization / errors |
| --- | --- | --- |
| New POST /api/workplaces/logo-uploads | Multipart logo; 201 {data:{id,url}}. Upload has no saved-location side effect. | Existing applicable workplace create-or-change grants; tenant from trusted context. <=600000 bytes, PNG/JPEG; malformed/foreign/purpose-conflicting data is 4xx. |
| New GET /api/logo-revisions/{id} | Private immutable bytes, detected Content-Type/ETag. | UUID, organization/purpose/claim scope; staged settings preview rights. Final document clients use authorized document-specific kept-logo routes, not broad asset enumeration. |
| GET /api/workplaces | Add logoSource:'organization'\|'location', locationLogo:{id,url}\|null. | Existing location visibility. Retained own asset returned even under organization source. |
| POST /api/workplaces/create, /change | Add logoSource and optional locationLogoId. Omitted choice: default on old-client create, preserve on old-client change. Omitted id preserves; explicit null removal rejected. | Existing create/change grant. Validate target membership before entering target workplace scope; lock and revalidate claim/source. Preserve data.workplace_id response. |
| POST /api/organization/organization-details/upload-logo | Existing immediate multipart action; additive {data:{id,url}}. | Keep ROLE_ORGANIZATION_CREATE_AND_EDIT and its existing broader grants. Do not tighten to a new role. Same 600000-byte server rule. |
| Organization details/current-logo and portal organization-logo routes | Existing organization-only identity; compatible current route/marker retained. | Existing trusted organization/customer-portal authorization. Never switch portal header to active workplace. |
| Imported detail and imported-work-orders/{id}/pdf | Detail adds required keptLogoUrl:string\|null; null is explicit capture, not fallback permission. PDF uses same source. | Existing imported-document scope. Return a document-authorized logo URL; handle unreadable reference by approved policy. |
| Invoice JSON, logo route, HTML/PDF/preview/estimate/snapshot/batch/merged routes | Existing shapes retained; finalized identity resolves capture even in /estimate with isEstimate=0. | Existing ownership/member guards preserved. No cross-tenant context switching. |
| Accounting PDF bridge | Existing logo_data_uri becomes current issuing-location effective image; core-unresolved workplace supplies organization fallback. AH location=null keeps AH's no-logo header (S8-N2, FR-078). | Existing proxy/accounting auth; payload field names, disclaimers and financial behavior unchanged. |

Location save invariant: organization source allows no own asset; location source requires a usable saved/staged own reference. A staged revision must belong to this organization, be location-purpose, and be unattached or already claimed by exactly this workplace. Recheck atomically. Boundary RequestDtos are declarative; validators hold cross-field/scoping rules; aggregates enforce the same invariant. Existing normal form required checks precede the missing-logo message.

For current organization upload cache, keep existing stable current route and timestamp revalidation for compatibility. The new response can seed the immediate preview. Do not remove cache-busting globally until organization detail guarantees a revision URL; do not turn an absent URL into '?t=...'. Today's refetch behavior around unsaved organization fields is unchanged (D17).

## 6. Implementation Phases

Phases are ordered by dependency, not necessarily separate deployments. **Release direction is one quiet-time deployment followed by baseline/backfill commands.** Core contract/capture/baseline readiness precedes UI and portal activation. Each phase gets meaningful unit/integration tests; final cutover is Phase 6. Paths marked “Create” are proposed new files. Backend paths in the tables start at api/src unless prefixed otherwise.

### Phase 1: Immutable assets and atomic saved logo selection

**Implements:** FR-001–029 persistence support, FR-052–060 organization behavior, FR-061–062 defaults/baseline foundations; FR-075–077 backend failure-preservation support (UI in Phase 4); NFR-001, 004, 007–009.  
**Depends on:** None.  
**Database:** New logo_revision and additive organization/workplace fields from Section 4; no large history UPDATE in migrations.

| Backend file/group | Action | Specific change |
| --- | --- | --- |
| Organization/Logos/Domain/Model/LogoRevision.php, LogoRevisionId.php, LogoUploadPurpose.php | Create | Typed revision identity; immutable key/media/hash/length/org/purpose; claim-once workplace ID. Intent-revealing aggregate methods, no external entity dependency. |
| Organization/Logos/Domain/Repository/LogoRevisionRepositoryInterface.php | Create | Scoped aggregate loads/save; claim under transaction, persist ownership once. |
| Organization/Logos/Application/Query/Logo/LogoRevisionQueryRepositoryInterface.php; Query/EffectiveLogo/EffectiveLogoQueryRepositoryInterface.php; Query/ReleaseBaseline/LogoBaselineQueryRepositoryInterface.php, matching ReadModels | Create | IDs-in/maps-out DTO ports; explicit org-only, effective-workplace, immutable revision and release-baseline results. Batch variants required. |
| Organization/Logos/Infrastructure/Persistence/Repository/Doctrine/DoctrineLogoRevisionRepository.php; Query/Dbal/DbalLogoRevisionQueryRepository.php, DbalEffectiveLogoQueryRepository.php, DbalLogoBaselineQueryRepository.php | Create | Scoped/locked persistence and bounded joins; no SQL in handlers/Domain. Mapping at Infrastructure/Persistence/Doctrine/LogoRevision.orm.xml. |
| Organization/Logos/Application/Service/LogoRevisionStorageInterface.php, LogoContentResolver.php, LogoBaselineCaptureService.php; Infrastructure/FileStorage/LogoRevisionStorage.php | Create | Private immutable bytes, actual MIME, explicit asset/absent/unreadable outcomes; reuse existing FileStorage abstraction. No revision overwrite/delete. |
| Organization/Logos/Application/Command/UploadLocationLogo/UploadLocationLogoCommand.php; Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php; UI/HTTP/UploadLocationLogo/UploadLocationLogoController.php and DTO/UploadLocationLogoRequestDto.php | Create | Validate, write immutable bytes, persist metadata, return id/url; no workplace update until Save. |
| Organization/Logos/UI/HTTP/ViewLogoRevision/ViewLogoRevisionController.php and DTO/ViewLogoRevisionRequestDto.php; Infrastructure/Validator logo constraints | Create | Scoped authenticated preview bytes and counted cross-field/claim validators. |
| Organization/OrganizationDetails/Application/UploadLogo/CreateCommand.php, CreateCommandHandler.php, UploadLogoController.php; Application/Change/UploadLogo.php, LogoAdded.php | Modify | Delegate old upload to immutable append/current pointer; eliminate duplicate fixed-key event write. Preserve existing grant/immediate behavior and response compatibility. |
| Organization/OrganizationDetails/Domain/OrganizationDetails.php; Infrastructure/Doctrine/OrganizationDetails.orm.xml; Infrastructure/FileStorage/LogoStorage.php; Application/ViewLogo/ViewLogoController.php; Application/View/ViewQueryHandler.php | Modify | Active revision and capture-once baseline; compatible current logo routes/legacy mirror; no temp path used as immutable key. |
| Organization/Workplaces/Domain/Workplace.php; Infrastructure/Doctrine/Workplace.orm.xml, WorkplaceRepository.php; Application/Create/CreateController.php, CreateCommand.php, CreateCommandHandler.php; Application/Change/ChangeController.php, ChangeCommand.php, ChangeCommandHandler.php | Modify | Default organization source, retained own asset, atomic source/claim changes; legacy input omission preserves existing choice. Same locks/order and current location enrollment/events. |
| Organization/Workplaces/UI/HTTP/Create/DTO/CreateWorkplaceRequestDto.php and Change/DTO/ChangeWorkplaceRequestDto.php | Create | Move touched HTTP mapping out of legacy command into declarative boundary; preserve old wire names. |
| Organization/Workplaces/Application/Listing/ListingQueryHandler.php, Dto/WorkplaceDto.php; new Application/Query/Listing/WorkplaceListingQueryRepositoryInterface.php and Infrastructure/Persistence/Query/Dbal/DbalWorkplaceListingQueryRepository.php | Modify/Create | Extract touched list SQL; add source/own metadata through scoped joins; preserve existing sort/search/bounds/DTO fields and no per-row storage requests. |
| api/config/services.yaml; api/migrations/Version*.php | Modify/Create | Explicit aliases/mappings/storage injection; generated migration versions, old-binary-safe defaults. |

**Key logic:** immutable object write succeeds before an upload is acknowledged; metadata failure never mutates saved source. Establish one lock order: organization branding row then sorted target workplace/revision claims. Issuance performs no object upload under its financial locks. For settings target B while top bar A, use existing organization ownership port then runAs(B); hydrate target-owned inputs after that boundary and restore memoized context in finally.

**Frontend:** no consuming UI activation yet. Agreed response schema is Section 5.

**Tests:** domain source/default/retain/claim invariants; real 600000/600001-byte and MIME boundaries; foreign-org/purpose/already-claimed denial; concurrent attach/source save; no state change on storage/DB failure; legacy clients and broader existing organization-upload grants; cross-location edit in same organization, rejection across organizations; list query tenant joins and bounded query count.

**Verification:** scoped BE cs-fix/PHPStan/Pest; migrate then schema diff reports no changes; endpoint smoke plus logs; authenticated upload/list/create/change API checks. Probe ports before runtime checks and ask before starting a stopped stack.

### Phase 2: Capture every persisted final document and retain historical identity

**Implements:** FR-023 capture support, FR-041–051, FR-055, FR-063–066 foundations; NFR-001–004, 006, 008.  
**Depends on:** Phase 1.  
**Database:** Add nullable capture fields to four owner tables and corresponding mappings; timestamp null is unresolved legacy, timestamp set/ref null is terminal absence.

| Backend file | Action | Specific change |
| --- | --- | --- |
| Invoicing/Invoice/Domain/Invoice.php; Infrastructure/Doctrine/Invoice.orm.xml | Modify | keepLogo reference/absence once; sent/paid/void/recompute preserve it. |
| Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php | Modify | Resolve issuing workplace via writer port after existing lock/recheck, capture before save/event snapshot in the same transaction. Covers UI/OpenAPI/service/part-sale/zero-total. |
| Invoicing/Invoice/Application/HTTP/Builder/InvoiceBuilder.php; Invoicing/Invoice/Domain/Service/InvoiceViewDetailsProvider.php | Verify/delegate only as needed | No capture side effects in buildInvoice, which constructs unsaved estimates too. Existing invoice recompute does not restamp. |
| Customer/Customers/Domain/CreditMemo/CreditMemo.php; Infrastructure/Doctrine/CreditMemo/CreditMemo.orm.xml | Modify | Capture-once state retained through consumption/refund/void. |
| Customer/Customers/Application/Handler/CreditMemo/Create/CreateCommandHandler.php; Application/Service/CarryCredit/IssueCarryCreditService.php | Modify | Capture at both manual/public issue and automatic carry-credit issue, inside their existing transaction; own issuing location wins. |
| VehicleService/WorkOrders/Domain/Imported/WorkOrderImported.php, WorkOrderImportedRepository.php; Infrastructure/Doctrine/Imported/WorkOrderImported.orm.xml, WorkOrderImportedRepository.php | Modify | Owner capture behavior (keep logo once); persistence methods unchanged. |
| Administration/Import/Application/WorkOrderHistorical/ImportCommandHandler.php::saveBatch; new VehicleService/WorkOrders/Application/Service/ImportedInvoiceLogoCapture.php | Modify/Create | D16 strangler: saveBatch calls the VehicleService capture step for each imported invoice before its existing flush. Persistence, flush, reopen-after-failed-flush and reading-queue order (SR-17) stay as they are. Capture import time, not historical invoice_date; resolve the batch's distinct workplaces once, not per row. |
| VehicleService/WorkOrders/Domain/PartSale/Credit/PartSaleCredit.php; Infrastructure/Doctrine/PartSale/Credit/PartSaleCredit.orm.xml, PartSaleCreditRepository.php | Modify | Historical read/backfill capture. Do not revive HTTP creation, which returns 410. Any retained internal issuance path must supply capture. |
| VehicleService/WorkOrders/Domain/Service/Snapshot/WorkOrderSnapshotDataProvider.php; Invoicing/Invoice/Application/Snapshot/View/ViewQueryHandler.php | Modify | Add capture timestamp/ref/explicit absence to final snapshot JSON; old omitted fields remain readable; retain stored monetary content even after invoice deletion. |
| Invoicing/Invoice/Application/Service/InvoiceReversalService.php; Application/HTTP/Delete/DeleteCommandHandler.php; VehicleService/WorkOrders/Domain/Service/WorkOrderDeletionService.php; imported deletion flow | Verify/change only retention seam | Deleting/canceling removes document link, never revision bytes. Re-invoice is new ID/new capture. Existing surviving history remains readable. |

**Key logic:** new issuer serializes against logo/source changes using shared writer branding context; no per-member S3 read in financial transactions. An existing pending invoice is already issued; “sent” is delivery, not the freeze trigger. Captured none cannot later adopt an uploaded logo. Q1 is resolved: every final type captures explicit absence when there is no logo, and each type renders its own no-logo output from it (D15: ShopView logo for imported invoices, nothing for the rest). The tri-state design remains unchanged.

**Frontend:** no separate finalization logic or client logo injection.

**Tests:** service/part-sale/batch member/zero-total; carry-credit and manual CM; imported historical date vs current import; rollback leaves no partial capture; close invoice window/reverse then re-invoice; void preserves CM logo; location deletion; old/new final/estimate snapshots; hard-deleted invoice snapshot; concurrency between issue/upload/change.

**Verification:** scoped static/unit/functional gates; schema migration/sync; smoke/logs; issue and reprint with two different logos and compare actual embedded image/hash. Financial balances and events remain unchanged.

### Phase 3: Route every document through kept/current branding

**Implements:** FR-023 render support, FR-030–051, FR-067–074, FR-078, FR-079 (approval copy sent with the issuing location's logo) and rendered organization behavior; NFR-001–005, 007, 009, 010 (logo embedded at send time).  
**Depends on:** Phases 1–2; fallback policy confirmed in v13.  
**Database:** None beyond owner read ports/indexes sanctioned by measured query plans.

| Backend file/group | Action | Specific change |
| --- | --- | --- |
| Shared/Application/Pdf/CustomerDocumentLogoResolver.php, OrganizationLogoResolver.php, OrganizationLogoResolverInterface.php, PdfContextResolver.php, PdfContextResolverInterface.php | Modify | Explicit organization-only vs effective workplace vs kept owner resolution; preserve per-document fallback policies, no universal replacement. Cross-context read through published port. |
| New Invoicing/Invoice/Application/Query/DocumentLogo/InvoiceLogoQueryRepositoryInterface.php and Infrastructure/Persistence/Query/Dbal/DbalInvoiceLogoQueryRepository.php; equivalent owner ports/adapters for CM/imported/legacy credit | Create | Batch scoped capture + baseline metadata; IDs to keyed maps. New Application InvoiceDocumentLogoResolver delegates content; no SQL in Domain providers. |
| Invoicing/Invoice/Domain/Service/InvoiceDataProvider.php, InvoicePreviewDataProvider.php, InvoiceEstimateDataProvider.php, InvoiceSnapshotDataProvider.php | Modify | Application seam selects kept final, current genuine estimate. Alternate /estimate with isEstimate=0, saved snapshot, HTML/PDF and email source all agree. An estimate's logo is its work order's issuing location (S3-R3), never the top-bar workplace a caller passes (D19). |
| Invoicing/Invoice/Application/BatchPdf/BatchInvoicePdfQueryHandler.php; Handler/InvoicePdf/OwnLocationInvoiceRenderer.php; Handler/InvoicesPdf/InvoicesPdfQueryHandler.php | Modify | Bounded member/revision lookups, existing cap100/order/ownership retained, content reused by distinct revision with bounded memory. Missing current location must not discard final frozen logo/header when sufficient frozen identity exists. |
| Invoicing/Invoice/Application/HTTP/View/Organization.php, ViewDetails/DTO/OrganizationDto.php, ViewLogo/ViewOrganizationLogoController.php | Modify | Document-facing JSON/bytes resolve kept reference; null/unreadable guards, no temp-path exposure. New mapping logic goes in counted assemblers, not DTOs. |
| Customer/Customers/Application/Service/CreditMemo/CreditMemoPdfDataProvider.php; VehicleService/WorkOrders/Application/Service/PartSaleCredit/PartSaleCreditPdfDataProvider.php | Modify | Own captured logo for CM. For PartSaleCredit, derive only the issuing location from the parent invoice, then use the credit's own kept capture (or release baseline while unresolved); never inherit the parent's frozen logo reference. Existing historical credits capture release-day baseline; any retained internal issuance captures at the credit's own issue time. Parent-missing financial data is reported, not fabricated. |
| VehicleService/WorkOrders/Application/ImportedInvoice/Pdf/ImportedInvoicePdfDataFetcher.php, ImportedInvoicePdfQueryHandler.php; Application/ViewImported/ViewQueryHandler.php, DTO/WorkOrderImportedDto.php | Modify | Same kept selection in PDF and required keptLogoUrl detail. Extract touched legacy SQL behind owner query port; current-location visibility preserved. |
| Inventory/Orders/Application/Pdf/PurchaseOrderPdfQueryHandler.php; PartsCatalogue/Vendors/Application/RemittanceSlip/RemittanceSlipPdfQueryHandler.php | Modify | Current issuing order/payment location; preserve amounts, identity/layout and approved document fallback. |
| Customer/Customers/Application/CustomerTransaction/StatementPdf/StatementPdfQueryHandler.php; Inventory/Parts/Application/Pdf/CountSheetPdfQueryHandler.php | Modify | Current top-bar effective logo; next print changes after top-bar switch. |
| VehicleService/Inspections/Infrastructure/Persistence/Query/Dbal/Instance/DbalInspectionReportDataFetcher.php | Modify | Return issuing location metadata; move logo storage composition to Application; unreadable image means no logo under S3-N2; close streams, remove hardcoded /app asset path from touched helper. |
| Reporting/Shared/Infrastructure/Pdf/ReportPdfRenderer.php; Reporting/Dashboard/Application/TechnicianEfficiency/Pdf/TechEfficiencySummaryPdfQueryHandler.php, TechEfficiencyExpandedPdfQueryHandler.php | Modify | Current top-bar logo, independent of multi-location filters; preserve live template geometry. Match branding-query connection to the established report path; no blanket writer migration. |
| External/CustomerPortal/Http/Controllers/OrganizationsController.php, InvoicesController.php | Modify | Header endpoint remains organization-only; invoice HTML/PDF use kept source and frozen identity if current location gone; retain signed service/customer ownership boundaries. |
| External/Accounting/Application/Service/AccountingInvoiceLetterheadAssembler.php | Modify | Current effective issuing_location.shopview_id logo; supply organization fallback when core workplace is unresolved. Existing AH location consumes it; AH location=null ignores it and keeps AH's no-logo header (S8-N2, FR-078). Existing logo_data_uri/tax/disclaimer/identity untouched. |
| api/config/services.yaml; api/tests/Functional/Reporting/ReportFetchersReadReplicaTest.php and PDF graph tests | Modify | Add assertions for the new branding-query services only, each on its report's established connection/mode; existing fetcher pins untouched. Match branding port to each report's established connection/mode. Pin connection intent and preserve financial JSON/CSV/report routing; async adoption is handled by existing SV-11131 tickets. |
| Invoicing/Invoice/Application/Estimate/View/ViewQueryHandler.php; VehicleService/WorkOrders/Application/Approvals/CreateApprovalRequest/CreateApprovalRequestCommandHandler.php | Modify + test | Both callers of InvoiceEstimateDataProvider pass workplaceFetcher->getCurrent() (the top-bar location). Pass the work order's own workplace instead (D19), so the logo and the letterhead both belong to the issuing location. The approval handler's generateInvoice() renders the portal copy once at send time; with this change it embeds the issuing location's effective logo as a data URI (FR-079, NFR-010). No template marker. |

**Frontend:** existing invoice/batch/send consumers already consume core output; verify them, do not duplicate selection logic. Imported SPA change is Phase 4. Accounting native UI's manual-vs-mirrored routing stays as it is.

**Tests:** complete Section 1 matrix, modern/legacy, uploaded/absent/unreadable/foreign, current vs kept, all entry points including local-date changes, snapshots after deletion, mixed-location merged/batch100, credit void, report top-bar vs filter, email attachment image hash, inspection broken bytes, AH old manual print changes while mirrored core stays fixed. Explicit credit test: invoice kept A, logo changes to B, later credit keeps B independently. Approval test: send an approval while the top bar shows another location; the HTML sent to the portal embeds the work order's location logo and letterhead (FR-079, D19); the same holds for the estimate view. AH contract tests distinguish existing AH location/core-missing fallback (works) from AH location=null (no logo, as today, FR-078). Assert encoded image/MIME/output, not only mocked method calls.

**Verification:** static/Pest and connection tests; smoke/logs; actual rendered HTML and PDFs, print/download/email source comparisons. No regression in the existing logo box or calculations.

### Phase 4: Desktop settings and imported-invoice UI

**Implements:** FR-001–029, FR-052–060, FR-075–077; imported display FR-045/049; NFR-001, 007–009.  
**Depends on:** Core Phases 1–3 and baseline-ready deployment before activation. Design verified; follow D18.  
**Database/backend:** No additional changes; consume Section 5 contract.

| Frontend file | Action | Specific change |
| --- | --- | --- |
| app/src/api/administration/AdministrationModel.ts; index.ts; queries.ts | Modify | LogoAsset/source types, additive workplace payloads, typed staging mutation without workplace invalidation; keep create/change workplaces + myWorkplaces invalidation. Organization upload immediate cache seed with compatible revalidation. |
| app/src/components/ts/administration/Model.ts | Modify | Draft/picker rejection types live with feature; reuse API asset type rather than duplicate wire shapes. |
| app/src/components/ts/administration/BusinessLogoUpload.vue; logoUpload.ts | Create | Presentational shared picker with the two D18 layouts (Organization exactly as today; location grey box with corner pencil), decimal 600000 cap and exact ceil(size/1000) message, replacing Organization.vue's 1024*520 limit and floor-KiB "500kB" message; no HTTP/domain persistence in visual field. |
| app/src/components/ts/administration/composables/useLocationLogoDraft.ts | Create | Per-opening draft, session+selection generation, staged upload promise, last displayed successful asset, wait-before-save/reset. No new Vuex server state. |
| app/src/components/ts/administration/WorkplaceDialog.vue | Modify | "Logo" label and radios directly below Default Color, then the AH notice (outside the source conditional), then the conditional upload box, then the missing-logo red text (D18 order, canvas page 1). Logo preflight before existing hours/remit/location writes. |
| app/src/components/ts/administration/Organization.vue | Modify | Shared picker in its existing layout and place, exact size rule, organization Accounting notice under the logo (canvas page 4). Immediate upload stays separate from Save details; today's refetch behavior is unchanged (D17). |
| app/src/api/work-orders/WorkOrdersModel.ts; app/src/components/ts/work-orders/imported/ImportedInvoice.vue | Modify | Required keptLogoUrl; computed kept image, no organization GET/live fallback. Keep fit=contain, slot and print/download endpoints. |
| app/src/testing/handlers.ts; app/cypress/fixtures/workplaces.json; app/cypress/fixtures/imported_work_order.json | Modify | Exact MSW envelopes/additive fields consumed by unit tests. Fixture-only shape alignment. |

**State machine:** choosing an accepted file starts upload immediately, keeps previous preview beneath spinner, and applies only the current session/current selection result. A late A result cannot replace newer B, including after B fails or the dialog closes/reopens. Same-file retry resets the input. Oversize refusal is before HTTP; server validates actual PNG/JPEG. Do not reject valid bytes merely because browser MIME metadata is empty.

Save remains clickable during upload: normal QForm checks run first, then submit guard waits for latest upload. If it fails, finish with dialog open and no hours/remit/workplace writes. If source is location with no own asset, emit exact inline+toast error. New successful upload or organization choice clears it; starting/failing upload does not. During committing Save, prevent source/file changes and reentrancy. X during staging discards local state without attaching/deleting images. Switching to organization retains any new completed own asset and sends its id on Save; switching back later restores it.

AH notice is exactly “Changing this logo also changes it on AccountingHub manual invoices, including old ones you reprint.” Use useOrganization().organizationHasFeature('Accounting'), not accountingView or bookkeeping_enabled. Notice shows in New/Edit under both sources and under organization picker; absent feature never shows it. Error notifications reuse dismissible 120000ms wrapper.

Touched core SFCs already use TypeScript script setup; do not invent migrations. Follow app/AGENTS.md wrappers/types/props/test-id rules. Preserve existing meaningful IDs; add snake_case IDs for radio, picker, input, notice, error and spinner. Do not modify base dialog behavior.

**Tests:** extend administration/tests/WorkplaceDialog.spec.ts and Organization.spec.ts; imported/tests/ImportedInvoice.spec.ts and relevant DTO fixtures; new BusinessLogoUpload, location-draft and typed mutation specs. Use real BaseFormDialog for required-field ordering and MSW controllable completions for races. Cover 600000 accept/600001 reject→601 KB, generic failures/retry, cancel/restore/source retention, double Save, D18 control order, exact notices and kept null after later organization upload. Run existing routeGuards settingsApp checks.

**Verification:** changed-file ESLint; related Vitest plus changed specs; vue-tsc --noEmit. Probe FE, verify Vite/console, then real admin browser at /administration/locations and /administration/settings. Check create/edit, required-field order, upload/wait/cancel/retain, Accounting on/off, no access without settingsApp, wide/tall preview and imported display/PDF. Use seeded QUICK_LOGIN_USERS; do not start a stopped stack automatically.

### Phase 5: Customer portal parity

**Implements:** FR-067–070, FR-079 and portal portions of FR-030/031/035/045; NFR-001, 005, 010.  
**Depends on:** Core Phases 1–3. The header keeps its existing placeholder per resolved Q2. Approval estimates keep the logo they were sent with per resolved Q7 (S7-E2), so this phase is verification only.  
**Database:** None.

| Repository/file | Action | Specific change |
| --- | --- | --- |
| Core External/CustomerPortal/Http/Controllers/InvoicesController.php, OrganizationsController.php | Verify (changed in Phase 3) | Portal invoice HTML/PDF already come from core, so they print the kept logo; the header route stays organization-only. |
| shopview-portal: resources/js/components/TenantLogo.vue; app/Services/LogoService.php; app/Http/Controllers/LogoController.php | Verify, no production change | Product confirmed the current ShopView placeholder is retained. Header source stays organization-only; location branding must not change it. |
| shopview-portal: app/Services/ApprovalCreationService.php, app/Services/InvoiceStorageService.php; app/Http/Controllers/ApprovalsController.php show/preview | Verify, no production change | The portal stores the HTML core sends with the approval and serves it unchanged; its logo is an embedded data URI, so an approval keeps the logo it was sent with after any logo change (FR-079, NFR-010). |

Removed from scope (S7-E2): the approval-branding endpoint and read-time logo swap, and the shopview-portal command app/Console/Commands/UpgradeApprovalLogoSlots.php and any other job that rewrites stored approval HTML, and any release gate on historical approval markup.

Portal invoice HTML and PDF already request core and need parity checks, not a second overlay. Generic attachments stream original bytes; no dedicated inspection/statement portal route was found. Do not invent portal pages.

**Tests/verification:** follow shopview-portal's own AGENTS/checks; no core-only review tooling there. Browse the portal as a real customer through invoice preview, download and email. Change the issuing location's logo and confirm the invoice keeps its kept logo and the header stays the organization logo (or the ShopView placeholder with none). Send an approval, then change the location's logo and the organization logo: the approval opened in the portal still shows the logo it was sent with, while the estimate in ShopView shows the current one (FR-079). Also check: an approval sent before release keeps its logo; an approval sent with no logo stays without one after a logo is uploaded; resending with new lines creates a new copy with the logo current at that send, and the old request becomes Obsolete. Core smoke/logs must pass.

### Phase 6: Measured cutover, release baseline, backfill and rollback check

**Implements:** FR-002, FR-041–051, FR-055, FR-061–066 and full release verification; NFR-001–006, 008.  
**Depends on:** Phases 1–5 and all blocking answers. Quiet-time command sequence selected; production sizing recorded below, elapsed-time budget measured in staging.  
**Database:** No monolithic historical data migration.

| File/group | Action | Specific change |
| --- | --- | --- |
| Organization/Logos/UI/CLI/CaptureLogoBaselinesCommand.php; Application/Service/LogoBaselineBackfill.php | Create | Thin command plus testable bounded organization-baseline orchestration/serialization. |
| Each final-document owner: UI/CLI/BackfillKeptLogosCommand.php; Application/Service/KeptLogoBackfill.php; candidate query port and DBAL adapter | Create | Owner-scoped binary-key pages, load→keep once→saveBatch→flush/events/commit→clear identity map, durable checkpoints and reconciliation. No cross-context bulk table writes. |
| api/config/services.yaml and existing deployment workflow/runbook | Modify for agreed quiet-time sequence | Define explicit drain/cutover/mirror-repair checks. Proposed operational instructions belong in committed release runbook when implementing; no automatic production execution from this plan. |
| Rollback check (Section 8) | Staging check | In staging, issue documents on the new release, roll back to the previous release, issue more, roll forward and re-run the backfill. Every document prints the logo it printed when issued. No separate rollback build (D20). |

**Chosen quiet-time sequence:**
1. Deploy additive schema and the new capture-aware backend/workers during a quiet window. Confirm old web requests, worker/import batches and fixed-key writers have finished or restarted before branding changes are accepted.
2. Run the organization-baseline command immediately after deployment. This copies each organization's current image once into immutable storage, or records explicit absence/default state. It does not scan or update every historical document.
3. Start the restartable owner-scoped document-reference backfill. Existing final documents already resolve the preserved baseline, and newly issued documents capture ready immutable references. The large backfill can continue while the application is used.
4. Release the frontend after backend/baseline readiness checks. Normal invoicing need not be paused; new logo changes do not have to wait for physical document-reference backfill.

Quiet time is scheduling, not a concurrency guarantee. If the rolling deployment permits old upload/finalization processes to overlap with new code, protect the logo-changing paths during that overlap and drain in-flight old fixed-key writes before first baseline capture. This is a short deployment safeguard, not an app-wide outage or a long backfill window. A deployment that already prevents that overlap does not need a separate manual logo pause.

**One shared initialization guard:** the CLI, first-use render preflight, issuance preflight and branding mutations use Organization-owned ensureBaselineInitialized(orgId). It takes the short organization branding lock, rechecks capture state, copies original bytes or records explicit absence/default, persists the immutable baseline/current reference and commits once. Concurrent command/upload/render callers get the same committed result. Invoke it at the outer Application boundary before the read use case or financial transaction; do not put provisioning in query handlers or object-storage I/O inside invoice/credit transactions. The command eagerly initializes remaining organizations, while the guard prevents a missed organization or an early new logo upload from corrupting historical branding.

At cutover, capture every organization's current active revision or verified legacy fixed bytes once; explicit absence differs from uninitialized. Coordinate storage write and DB publication with checksums/retryable publication, never acknowledge inconsistent fixed mirror/current pointer. Keep object I/O out of long per-document financial transactions; at most one bounded object per organization bootstrap under the protected publication protocol.

Unresolved old final documents immediately read immutable baseline, so physical backfill need not block all users. An uninitialized organization enters the same idempotent initialization preflight before rendering/issuing, rather than failing because the eager command has not reached it. Once initialized, a missing/corrupt referenced baseline is an invariant error to repair, never permission to substitute the new current logo. New organizations initialize explicit absence. Final snapshots with deleted invoice use trusted stored organization identity and baseline, not the current viewer's logo.

Backfill uses measured batches, initially benchmark 500 rows and reduce if lock/memory measurements require, tenant/owner binary-ID keysets and short transactions. UUID insertion behind a cursor is covered by live capture plus bounded reconciliation, not one-pass certification. Avoid rare-null filtering without supporting index; scan indexed ranges/checkpoints or add a measured matching index. No OFFSET, full-history GROUP BY or one transaction over millions of documents. Report failed/orphan rows with proven ownership evidence; do not silently skip or attribute to requesting tenant.

**Observed production sizing (user-run SELECTs, 2026-11-22):**

| Table | Estimated rows | Data MiB | Index MiB |
| --- | --- | --- | --- |
| credit_memo | 4448 | 1.3 | 2.1 |
| invoice | 284644 | 687.5 | 408.3 |
| organization_detail | 932 | 0.3 | 0.1 |
| part_sale_credit | 275 | 0.0 | 0.1 |
| work_order_imported | 649991 | 175.9 | 264.4 |
| workplace | 1034 | 0.3 | 0.3 |

Exact small-table count: **932** organization-detail rows; **718** have a logo marker and **214** do not. Marker count does not certify file availability or actual object sizes. Historical final-owner tables total approximately **939358** rows; these are InnoDB estimates, not exact migration-completion counts. Old object snapshots are additional read compatibility surfaces, not included in these SQL table totals.

The initial baseline pass inspects at most the 932 organization rows and their logo/default/absent state; it does not copy a logo per historical document. The background owner-specific reference backfill starts at 500 rows per tenant/owner transaction. Actual query/lock/S3 time is benchmarked in staging with production-shaped volume; no elapsed-time promise is made from row counts. Preserve restart checkpoints, no-op retries, no N+1 asset access and explicit missing-object/orphan diagnostics.

**Queries the user ran (read-only; not executed by the agent):**

Approximate table volumes and storage:

~~~sql
SELECT
    TABLE_NAME AS table_name,
    TABLE_ROWS AS estimated_rows,
    ROUND(DATA_LENGTH / 1024 / 1024, 1) AS data_mb,
    ROUND(INDEX_LENGTH / 1024 / 1024, 1) AS indexes_mb
FROM information_schema.TABLES
WHERE TABLE_SCHEMA = DATABASE()
  AND TABLE_NAME IN (
      'organization_detail', 'workplace', 'invoice',
      'credit_memo', 'work_order_imported', 'part_sale_credit'
  )
ORDER BY TABLE_NAME;
~~~

Exact organization detail/logo-marker counts:

~~~sql
SELECT /*+ MAX_EXECUTION_TIME(2000) */
    COUNT(*) AS organization_detail_rows,
    COUNT(NULLIF(logo_url, '')) AS rows_with_logo_marker,
    COUNT(*) - COUNT(NULLIF(logo_url, '')) AS rows_without_logo_marker
FROM organization_detail;
~~~

The first query's InnoDB row counts are approximate. The second counts stored organization-detail/logo markers exactly (with a two-second query cap), not actual file availability. Use them to size baseline object copying versus historical reference backfill and the benchmark budget, never to certify completion. Follow with deployed information_schema.STATISTICS verification and bounded known-tenant samples if needed. Invoice uses organization_id/work_place_id/created_on; CM organization_id/workplace_id/date_created; imported has workplace_id but no org/status/created_at; legacy credit has invoice_id but no own org/location/status. Use default unswapped UUID_TO_BIN. Do not run unbounded global counts.

**Verification:** large-fixture interruption/restart/idempotency; concurrent random-key inserts, baseline/upload/issuance race, fixed-alias repair, old-image inserts after migration, the previous release running on the new schema, preserved current locations and all historical final output. Run full applicable static/migration/compile/smoke/browser gates and compare complete document matrix in both designs and both core/portal. Rollback target is the previous release (D20); run the staging rollback check above. The confirmed fallback outputs and all attribution failures must be resolved before handoff.

## 7. Testing Strategy

Tests target behavior and integration boundaries, not getters, DTO carriers, events, thin controllers or command boilerplate.

- **Domain/Application:** immutable revision and claim, source defaults/retention, captured absence vs unresolved, capture-once, every real issuer including automatic carry credit/import, rollback/void/recompute, staged failure and mirror publication races.
- **Functional query/endpoint:** every new or changed repository query with real fixtures and tenant isolation; cross-location authorized target vs foreign tenant; all role grants; exact upload size/MIME; legacy wire compatibility; persisted rows after return; no per-row image reads.
- **Render/contracts:** actual embedded bytes/MIME/hash across the entire document matrix and modern/legacy templates; final /estimate alternate route; snapshots after invoice deletion; batch/merged bounded metadata/object I/O; current top-bar reports; portal and AH current-vs-kept split.
- **Frontend:** real QForm required-field order, no side effects before logo preflight, last-selected/session ordering, Save waits/failure/cancel, retained unused logo, D18 control order, exact messages/notices, imported kept URL/null.
- **Portal:** invoice parity with core and header unchanged; an approval keeps the logo it was sent with and its stored copy is never written (FR-079).
- **Release:** large synthetic history, original-image compatibility, rollback to the previous release with backfill re-run on roll-forward (D20), old-writer drain barrier, concurrent UUID insertion behind cursor, interrupted resume, orphan attribution, mirror checksum repair and baseline consistency.

Use existing Pest/FunctionalTestCase and Vitest/Testing Library/MSW conventions. Tests belong next to owning use cases/query repositories; add functional connection pinning beside api/tests/Functional/Reporting/ReportFetchersReadReplicaTest.php and meaningful document render tests. Do not copy existing architecture violations or test implementation-private refs.

### Manual verification

1. Admin with settingsApp: new/edit location, required fields first, organization default, own upload, spinner/Save wait, close before save, retain/restore unused own asset, same-file retry, oversize/type/generic errors, Accounting feature on/off.
2. Organization picker: immediate upload, 600000-byte accepted vs 600001 refused, unchanged placement and layout (D18); wide/tall contain.
3. Two locations/two logos: current estimate/PO/remittance/inspection identify issuer; statement/count/all report PDFs identify top bar even when report spans locations.
4. Issue each final kind, change both location choice/logo and organization logo, then print/download/send/batch/merge/open portal. Embedded image remains captured; null cannot adopt later image. Verify reversed/new invoice, canceled creation, voided CM, imported history and deleted location.
5. Portal: an invoice keeps its kept logo after a logo change; the header is unchanged, including the ShopView placeholder with no organization logo. An approval sent before the logo change still shows the logo it was sent with; the estimate in ShopView shows the new one (S7-E2).
6. AH: native accounting manual old reprint changes to current issuing logo; mirrored core invoice keeps its issued logo; existing AH location with unresolved core workplace uses organization; AH location=null keeps its existing header with no logo (S8-N2), with no AH changes.
7. Release fixture: all pre-cutover documents resolve baseline before physical backfill; retry/crash/race and a rollback to the previous release never substitute the current logo. Compare pre/post financial values and document geometry.

Quality/runtime commands are scheduled for implementation, not claimed run in planning. For each affected phase execute scoped BE cs-fix/PHPStan/Pest; FE ESLint/related+changed-spec Vitest/vue-tsc; schema migrate/no-op diff; running Vite check; canonical endpoint smoke and BE logs; real authenticated browser-walk. Probe ports, use QUICK_LOGIN_USERS, and ask before starting stopped services. Portal checks follow its own repository instructions.

## 8. Rollback Plan

**Rollback target is the previous release (D20).** No separate rollback build is prepared. The previous release keeps working on the new schema because every change in Section 4 is additive. While rolled back it prints the organization logo, as today, and records no logo on documents it issues.

**Roll-forward:** re-run the historical reference backfill. Documents issued while rolled back are unresolved, so it records the organization's release baseline for them, which is what they printed. One case needs manual repair: an organization logo replaced while rolled back. The previous release overwrites the legacy fixed file, so documents issued after that replacement printed the new logo. Detect it by comparing the legacy mirror's checksum with the active revision, then reconcile the affected organization's documents issued while rolled back.

Every migration in Section 4 is additive: old tables/columns/enum values/routes remain, source has an old-insert-safe default and capture/ref columns are nullable. No down() is run during rollback. Retain old serialized properties; additive fields default safely when absent from old queued/snapshot objects. No blob deletion or old JSON reinterpretation.

Keep legacy current organization key mirrored for older readers while new renderers use immutable keys. Storage and DB are not one transaction: publication must be retryable and verify committed active revision, fixed alias checksum and pending mirror operations before declaring rollback ready. A failed DB transaction must not leave an acknowledged contradictory mirror.

Rolling back does not erase saved logo choices, revisions, baselines or captures; they return on roll-forward. Preserve all of them so the roll-forward is lossless.

No portal deploy is part of this release, so core rollback alone suffices. Stored approval copies are untouched by any rollback; they keep the logo they were sent with (S7-E2).

No removal/rename is planned. Any later cleanup or schema contraction needs an explicit follow-up ticket and the repository's multiple-release removal procedure; this plan does not preauthorize one.

## 9. Performance & Security Considerations

### Performance

| Read/write path | Query/index/volume and representation | Connection / reason |
| --- | --- | --- |
| Workplace list + retained preview metadata | Existing tenant scope, joined revision metadata by org/id; current w__organization_id_idx/PK. No byte GET per row; existing list bounds unchanged. Production has about 1034 workplace rows and 932 organization-detail rows. | Writer: create/change invalidate workplaces/myWorkplaces immediately. |
| Revision preview/current organization/single imported or invoice detail | Scoped PK lookup, explicit purpose/claim or owning document authorization; immutable bytes/ETag, actual MIME. <=600000 bytes per uploaded image. | Writer: cheap identity/read-after-upload, no replica benefit. |
| Issuance/source change/baseline publication | Organization then target workplace locks; durable revision IDs, no per-document S3 inside financial lock. | Writer: read-before-write in existing transaction, never reader. |
| Final single/batch/merged | Owner-scoped keyed metadata pages, join immutable baseline/capture; current invoice tenant+PK and inv__organization_id_created_on_idx, CM org indexes, imported workplace index, PSC invoice index. Preserve batch100. | Writer: immediately after issue/save and shared with email/worker paths. |
| Estimate, PO, remittance, inspection | Scoped issuing location selection and bounded owner lookup; no per-line logo queries. Existing financial queries retain constraints/filters. | Writer: print-after-save and same-response consistency. |
| Statement/count sheet | Current top-bar metadata once per render; existing bounded financial dataset. | Writer for complete document response; current branding semantics. |
| Portal invoice/AH letterhead | Verified tenant/owner then one logo metadata/content lookup; stored approval copies are never rewritten. | Writer: cross-service request cannot rely on browser read pin. |
| Release baseline/backfill/reconciliation | Bounded keysets/short owner transactions; retain immutable derived references instead of live per-history computation. New issue hooks maintain it. Production estimates cover approximately 939358 historical rows; actual runtime remains a staging measurement. | Writer: subsequent locks/writes and completion certification. |
| Report PDFs | Retain existing report connection/mode, filters/date bounds/indexes; add matching branding-query variant. No new aggregate recomputation or global writer migration. | Same established report connection for added branding. Existing two-second pin applies to immediate own-browser reads; workers use explicit persisted context and their async ticket’s consistency contract. |

A render-scoped revision index can spool each unique private image once and keep only bounded decoded/content memory while rendering pages, then release temporary render data. This preserves O(distinct revisions) object-store GETs without retaining every base64 image in memory for a large merged job. Cache keys are immutable revision IDs; no global mutable cache or new Redis invalidation. Close streams deterministically. New metadata query count is bounded by document kinds/chunks, never member/line count.

### Existing PDF connection contract

Current report financial paths keep their established reader/writer connection and mode; new branding metadata uses that same scoped read connection. Shared issuance and mutation services stay writer. Do not globally annotate a shared logo port with ReadReplica, and do not move all report query graphs to writer as a prerequisite to location branding. Retain existing replica pinning tests and add assertions for the new matching service variants.

This PRD changes logo selection in existing render paths. Count sheets are included only as an existing output that must use the current top-bar location logo. Building PDF jobs/queues, changing Print/polling/progress UX, relocating the renderer and migrating documents to asynchronous generation remain outside this plan. Reusable immutable logo references and owner query ports let that separate work adopt the same branding rules later.

### Confirmed fallback policy — PRD v13–v14 / reply 1033076752

| Family | No organization upload today | Uploaded image unreadable today |
| --- | --- | --- |
| Invoice/estimate/snapshot, CM, legacy PSC, AH letterhead | No logo | No logo + warning |
| Imported invoice, PO, remittance, statement, count sheet | ShopView placeholder | ShopView placeholder |
| General reports and Technician Efficiency | No logo | ShopView placeholder |
| Inspection | ShopView placeholder when bundled path exists | Thrown failure placeholder; empty stream no logo; S3-N2 explicitly changes unreadable to no logo |
| Portal header | Portal ShopView placeholder | Portal ShopView placeholder |

Do not treat “absent,” “unreadable” and “unprocessed legacy” as the same state. Final imported invoices captured with no logo print the bundled ShopView logo through their type's no-logo policy (D15); no ShopView bytes are copied. Captured revision failure applies approved document fallback and retains the reference; it never substitutes today's current logo. Retain all live modern/legacy wrappers and fit dimensions. MastheadLogoSlotExtension is retired and its constants must not be treated as current geometry.

### Security

Derive organization from authenticated context, never request fields. Validate every revision purpose/claim/org and every supplied target/work-order ID; tenant-scope joined tables. Current settings grant preserves access to target B through validated runAs, not a bare client-ID lookup or narrowed top-bar rule. Restore context and WorkplaceFetcher memoization after scoped operation.

Revision endpoints reveal no storage key/temp path. A document-scoped logo route authorizes its owner even after source/location change; immutable image UUID alone is not authorization. Stored/served MIME matches validated bytes; data URIs are validated and never remote URLs. Existing 600000-byte server cap applies everywhere.

Portal service credentials/signed firewall and organization context are both required. No approval-branding endpoint or stored-copy rewrite exists (S7-E2), so stored approval HTML is never parsed or modified.

No new permission, feature flag, audit stream, email body, QuickBooks field, ledger event or AccountingHub freeze is introduced. All performance/security measures above implement NFR-001–010 and are included in each phase's validation.

## 10. Requirement Traceability

Every extracted functional and non-functional requirement appears below. Source IDs and story tags in Section 1 remain authoritative. Files marked new are proposed; implementation-phase tables provide the full per-owner file set. Status is planning, not completed implementation.

| Requirement / source / story | Phase | Layer | Files | Status |
| --- | --- | --- | --- | --- |
| FR-001 / S1-R1 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-002 / S1-R2 / SV-12956 | 1, 4, 6 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-003 / S1-R3 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-004 / S1-R4 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-005 / S1-R5 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-006 / S1-R6 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-007 / S1-R7 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-008 / S1-R8 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-009 / S1-R9 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-010 / S1-R10 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-011 / S1-N1 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-012 / S1-N2 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-013 / S1-N3 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-014 / S1-N4 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-015 / S1-E1 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-016 / S1-E2 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-017 / S1-E3 / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-018 / S2-R1 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-019 / S2-R2 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-020 / S2-R3 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-021 / S2-R4 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-022 / S2-R5 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-023 / S2-R6 / SV-12957 | 1, 2, 3, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-024 / S2-R7 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-025 / S2-R8 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-026 / S2-N1 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-027 / S2-N2 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-028 / S2-E1 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-029 / S2-E2 / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-030 / S3-R1 / SV-12958 | 3, 5 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-031 / S3-R2 / SV-12958 | 3, 5 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-032 / S3-R3 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-033 / S3-R4 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-034 / S3-R5 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-035 / S3-R6 / SV-12958 | 3, 5 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-036 / S3-R7 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-037 / S3-N1 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-038 / S3-N2 / SV-12958 | 3 | API; Portal where applicable | api/src/VehicleService/Inspections/Infrastructure/Persistence/Query/Dbal/Instance/DbalInspectionReportDataFetcher.php | Planned |
| FR-039 / S3-E1 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-040 / S3-E2 / SV-12958 | 3 | API; Portal where applicable | api/src/Shared/Application/Pdf/PdfContextResolver.php; api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php; full routing inventory in Phase 3 | Planned |
| FR-041 / S4-R1 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-042 / S4-R2 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-043 / S4-R3 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-044 / S4-R4 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-045 / S4-R5 / SV-12959 | 2, 3, 4, 5, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2; app/src/components/ts/work-orders/imported/ImportedInvoice.vue; api/src/External/CustomerPortal/Http/Controllers/InvoicesController.php | Planned |
| FR-046 / S4-N1 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-047 / S4-E1 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-048 / S4-E2 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-049 / S4-E3 / SV-12959 | 2, 3, 4, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2; app/src/components/ts/work-orders/imported/ImportedInvoice.vue | Planned |
| FR-050 / S4-E4 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-051 / S4-E5 / SV-12959 | 2, 3, 6 | API; App/Portal render consumers | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Domain/CreditMemo/CreditMemo.php; owner capture inventory in Phase 2 | Planned |
| FR-052 / S5-R1 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-053 / S5-R2 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-054 / S5-R3 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-055 / S5-R4 / SV-12960 | 1, 2, 4, 6 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-056 / S5-R5 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-057 / S5-N1 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-058 / S5-N2 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-059 / S5-N3 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-060 / S5-E1 / SV-12960 | 1, 4 | API + App | api/src/Organization/OrganizationDetails/Application/UploadLogo/CreateCommandHandler.php; app/src/components/ts/administration/Organization.vue | Planned |
| FR-061 / S6-R1 / SV-12961 | 1, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php services (new, Phase 6) | Planned |
| FR-062 / S6-R2 / SV-12961 | 1, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php services (new, Phase 6) | Planned |
| FR-063 / S6-R3 / SV-12961 | 2, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php services (new, Phase 6) | Planned |
| FR-064 / S6-R4 / SV-12961 | 2, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php services (new, Phase 6) | Planned |
| FR-065 / S6-N1 / SV-12961 | 2, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php services (new, Phase 6) | Planned |
| FR-066 / S6-E1 / SV-12961 | 2, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php services (new, Phase 6) | Planned |
| FR-067 / S7-R1 / SV-12962 | 3, 5 | API + Portal | api/src/External/CustomerPortal/Http/Controllers/OrganizationsController.php; shopview-portal: app/Services/LogoService.php (verify unchanged) | Planned |
| FR-068 / S7-R2 / SV-12962 | 3, 5 | API + Portal | api/src/External/CustomerPortal/Http/Controllers/InvoicesController.php | Planned |
| FR-069 / S7-N1 / SV-12962 | 3, 5 | API + Portal | shopview-portal: app/Services/LogoService.php; resources/js/components/TenantLogo.vue (verify unchanged placeholder) | Planned |
| FR-070 / S7-E1 / SV-12962 | 3, 5 | API + Portal | api/src/External/CustomerPortal/Http/Controllers/OrganizationsController.php (header stays organization-only) | Planned |
| FR-071 / S8-R1 / SV-12963 | 3 | API; AH consumer verified | api/src/External/Accounting/Application/Service/AccountingInvoiceLetterheadAssembler.php | Planned |
| FR-072 / S8-R2 / SV-12963 | 3 | API; AH consumer verified | api/src/External/Accounting/Application/Service/AccountingInvoiceLetterheadAssembler.php | Planned |
| FR-073 / S8-R3 / SV-12963 | 3 | API; AH consumer verified | api/src/External/Accounting/Application/Service/AccountingInvoiceLetterheadAssembler.php | Planned |
| FR-074 / S8-N1 / SV-12963 | 3 | API; AH consumer verified | api/src/External/Accounting/Application/Service/AccountingInvoiceLetterheadAssembler.php | Planned |
| FR-078 / S8-N2 / SV-12963 | 3 | API; AH consumer verified | api/src/External/Accounting/Application/Service/AccountingInvoiceLetterheadAssembler.php (no change for AH location=null; contract test only) | Planned |
| FR-079 / S7-E2 / SV-12962 | 3, 5 | API + Portal | api/src/VehicleService/WorkOrders/Application/Approvals/CreateApprovalRequest/CreateApprovalRequestCommandHandler.php (work order's workplace at send, D19; test); shopview-portal: app/Http/Controllers/ApprovalsController.php (verify unchanged) | Planned |
| FR-075 / Story 1 Error Handling / SV-12956 | 1, 4 | API + App | api/src/Organization/Workplaces/Domain/Workplace.php; app/src/components/ts/administration/WorkplaceDialog.vue | Planned |
| FR-076 / Story 2 Error Handling — refusal / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| FR-077 / Story 2 Error Handling — other failures / SV-12957 | 1, 4 | API + App | api/src/Organization/Logos/Application/Handler/UploadLocationLogo/UploadLocationLogoCommandHandler.php (new); app/src/components/ts/administration/composables/useLocationLogoDraft.ts (new) | Planned |
| NFR-001 | 1–6 | API + Portal | api/src/Organization/Logos/Infrastructure/Persistence/Query/Dbal/DbalEffectiveLogoQueryRepository.php (new) | Planned |
| NFR-002 | 2, 3, 6 | API | api/src/Invoicing/Invoice/Domain/Invoice.php; owner capture mappings; Organization/Logos baseline query port (new) | Planned |
| NFR-003 | 2, 3, 6 | API | api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php; api/src/Customer/Customers/Application/Service/CarryCredit/IssueCarryCreditService.php | Planned |
| NFR-004 | 1, 2, 3, 6 | API + Operations | api/migrations/Version*.php (new, generated); api/src/Organization/OrganizationDetails/Infrastructure/FileStorage/LogoStorage.php | Planned |
| NFR-005 | 3, 5, 6 | API + Portal | api/config/services.yaml; api/src/Invoicing/Invoice/Application/Handler/InvoicesPdf/InvoicesPdfQueryHandler.php; new batch query ports | Planned |
| NFR-006 | 2, 6 | API + Operations | api/src/Organization/Logos/Application/Service/LogoBaselineBackfill.php (new); owner KeptLogoBackfill.php (new) | Planned; staging benchmark required |
| NFR-007 | 1, 3, 4 | API + App | api/src/Organization/Logos/UI/HTTP/UploadLocationLogo/DTO/UploadLocationLogoRequestDto.php (new); app/src/components/ts/administration/logoUpload.ts (new) | Planned |
| NFR-008 | 1, 2, 6 | API + Storage | api/src/Organization/Logos/Domain/Model/LogoRevision.php (new); owner deletion/capture seams | Planned |
| NFR-009 | 1, 3, 4 | App + API + Portal | app/src/components/ts/administration/WorkplaceDialog.vue; app/src/components/ts/administration/Organization.vue; existing live Twig templates | Planned |
| NFR-010 | 3, 5 | API + Portal | api/src/VehicleService/WorkOrders/Application/Approvals/CreateApprovalRequest/CreateApprovalRequestCommandHandler.php (logo embedded at send); shopview-portal: app/Services/InvoiceStorageService.php; app/Http/Controllers/ApprovalsController.php (verify the stored copy is served unchanged) | Planned |

## 11. Verification Tickets

**Created 2026-11-24** after the user approved the exact drafts: six Tasks under SV-12801, Product Area Platform Features, unassigned (user choice), each linked Relates to every story listed. All six Done means the work is ready for QA.

Each actual ticket will include the PRD link, covered FR/NFRs, relevant phase's concrete routes/roles/expected output and applicable runtime gates. Jira text refers to “the tech plan held by Milan”; no machine-local filename/path is posted. All required fields were checked for SV Task: summary, reporter, project, issue type and Product Area. Copy Platform Features (customfield_10153 option 10139) from epic. Look up the chosen assignee, do not guess account ID.

| Ticket | Proposed title | Covers | Linked stories | Assignee |
| --- | --- | --- | --- | --- |
| [SV-13220](https://shopview.atlassian.net/browse/SV-13220) | Location Logos: verify logo uploads and saving a location's logo choice | Phase 1; FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-052, FR-053, FR-054, FR-055, FR-056, FR-057, FR-058, FR-059, FR-060, FR-061, FR-062, FR-075, FR-076, FR-077; applicable NFRs in phase | SV-12956, SV-12957, SV-12960, SV-12961 | Unassigned |
| [SV-13221](https://shopview.atlassian.net/browse/SV-13221) | Location Logos: verify final documents keep the logo they were issued with | Phase 2; FR-023, FR-041, FR-042, FR-043, FR-044, FR-045, FR-046, FR-047, FR-048, FR-049, FR-050, FR-051, FR-055, FR-063, FR-064, FR-065, FR-066; applicable NFRs in phase | SV-12957, SV-12959, SV-12960, SV-12961 | Unassigned |
| [SV-13222](https://shopview.atlassian.net/browse/SV-13222) | Location Logos: verify every document prints the right logo | Phase 3; FR-023, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040, FR-041, FR-042, FR-043, FR-044, FR-045, FR-046, FR-047, FR-048, FR-049, FR-050, FR-051, FR-067, FR-068, FR-069, FR-070, FR-071, FR-072, FR-073, FR-074, FR-078, FR-079; applicable NFRs in phase | SV-12957, SV-12958, SV-12959, SV-12962, SV-12963 | Unassigned |
| [SV-13223](https://shopview.atlassian.net/browse/SV-13223) | Location Logos: verify the location and organization logo settings and the imported invoice | Phase 4; FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-052, FR-053, FR-054, FR-055, FR-056, FR-057, FR-058, FR-059, FR-060, FR-075, FR-076, FR-077; applicable NFRs in phase; FR-045, FR-049 | SV-12956, SV-12957, SV-12960, SV-12959 | Unassigned |
| [SV-13224](https://shopview.atlassian.net/browse/SV-13224) | Location Logos: verify the customer portal shows the right logos | Phase 5; FR-030, FR-031, FR-035, FR-067, FR-068, FR-069, FR-070, FR-079; applicable NFRs in phase; FR-045 | SV-12958, SV-12962, SV-12959 | Unassigned |
| [SV-13225](https://shopview.atlassian.net/browse/SV-13225) | Location Logos: verify the release-day baseline, backfill and rollback | Phase 6; FR-002, FR-041, FR-042, FR-043, FR-044, FR-045, FR-046, FR-047, FR-048, FR-049, FR-050, FR-051, FR-055, FR-061, FR-062, FR-063, FR-064, FR-065, FR-066; applicable NFRs in phase | SV-12956, SV-12959, SV-12960, SV-12961 | Unassigned |

Create only after exact drafts are shown and approved, then relate each task to every listed story using the site's actual Relates link type. No missing story creation or G3 FYI is needed: all eight stories already exist. No destructive schema follow-up is required by current scope.

These tickets are the post-implementation verification checklist: all created tasks Done means ready for QA. Until they exist and are linked, the planning wizard is not complete.

## Appendix A. Exact posted PRD comment

Destination: Location Logos PRD, one footer comment. Approved by the user and posted as comment 1033175114 on 2026-11-21. Product answered both in reply 1033076752 and PRD v13; the following original question text is retained as history.

> Engineering cross-check for Location Logos (PRD page version 12)
> 
> Two no-logo rules conflict with the release-day promise that output stays unchanged. These are new code findings, not a request to revisit the settled radio options, upload limit, or AccountingHub exception.
> 
> Q1 — Core documents with no organization logo
> S1-E1 says a location using the organization logo ‘prints no logo’; S4-E3 and S6-N1 say final documents issued without a logo keep no logo. S3-N1 and S6-R4 require today’s output to be preserved. Today imported invoices, purchase orders, vendor remittance slips, statements and count sheets use a ShopView placeholder when the organization has no logo. Ordinary invoices and credit memos print no logo.
> Proposal: preserve each document type’s existing no-logo output, including its placeholder, and freeze that output for final documents. Please confirm and qualify the blanket ‘no logo’ wording accordingly, or state which document types should intentionally lose their placeholder. We will retain the explicit inspection unreadable-file change in S3-N2 as an exception to the unchanged-output promise.
> 
> Q2 — Customer portal header with no organization logo
> S7-N1 says the header ‘shows no logo, as today,’ but the separate portal app currently serves a ShopView placeholder when no organization logo is stored. S6-R4 promises unchanged output.
> Proposal: retain today’s portal placeholder and amend S7-N1 to say so. If the intended change is to remove it, please confirm that release-day exception; it requires a portal-repository change.
> 
> These questions block the affected fallback rules and final PRD-sync audit. Planning continues for the remaining scope.

## Appendix B. Evidence and freshness

- Main PRD page 1020198918 v12; descendants “Review Decisions and Open Questions: Location Logos” v3 and “Run log: Location Logos” v2; all page/child footer+inline comments and included replies read. Latest Product verdict comment 1025802271: READY against page v11; v12 adds story links/status, not a waiver of new code evidence.
- All numbered rules exist in SV-12956–SV-12963 under SV-12801. No extra Product behavior inferred from the older epic summary.
- Core storage/upload, actual invoice/CM/carry-credit/import issue paths, legacy credit HTTP410, surviving snapshots, all logo-bearing PDF producers, imported SPA and actual top-bar/issuing selection were checked. Important claims were spot-verified during mapping.
- Core accounting native UI/proxy plus shopview-accounting API/letterhead renderer were inspected. Existing supplied data URI is consumed fresh per print; no accounting changes planned.
- shopview-portal invoice proxy, stored approval HTML, header fallback and lack of dedicated inspection/statement renderer were checked. Portal parity cannot be asserted from core alone.
- Existing cross-location scope uses WorkplaceOwnershipQueryRepositoryInterface::belongsToCurrentOrganization and WorkplaceDecoratorInterface::runAs; external portal Get annotation constructs /api/external/customer-portal/, discovered by attributes.yaml.
- Report fetchers/DI and replica pinning tests were cross-checked: PDF handlers fetch financial data before rendering, including shared CSV paths and Aging upstream controllers. E4 is explicit.
- PRD v13 was read in full on 2026-11-22 and diffed against the exact v12 baseline. Only S1-E1, S3-N1, S4-E3, S6-N1, S7-N1 and the changelog changed; all were folded in. This is not the blocked independent Phase 8 audit.
- PRD v13 and all current replies were re-read on 2026-11-23 after reauthentication; no source change or new answer. Approved Q6 was posted once as comment 1035862017 and verified.
- 2026-11-23: PRD v14 read in full and diffed against v13: only S8-R2 (reworded), new S8-N2 and one change-log row changed; both folded in. Review child page re-read: OQ-1 still OPEN with engineering as decider (handled as Q7). Canvas opened through the Artifact tool; all four pages and the board screenshots inspected. A fresh-eyes audit against v14 checked scope, coverage, consistency and 10 code claims; its findings are applied in rev 8.
- 2026-11-24: Verification tickets SV-13220–SV-13225 created after exact-draft approval, verified (parent, Product Area, 24 Relates links) and recorded in Section 11.
- 2026-11-24: PRD v15 read in full and diffed against v14: only new S7-E2 and one change-log row changed; folded in as FR-079. Q7 answered in reply 1035206665. Code checked: core CreateApprovalRequestCommandHandler renders the approval copy through InvoiceEstimateDataProvider, which embeds the logo as a data: URI; shopview-portal (origin/develop c45ab6c2) ApprovalCreationService stores that HTML via InvoiceStorageService and ApprovalsController show/preview serve it unchanged.
- No application code changed, service started, production query run, or runtime gate claimed during this draft. Jira issues created: SV-13194, SV-13195 (related, 2026-11-23) and SV-13220–SV-13225 (verification, 2026-11-24). The exact approved Product questions were posted as Confluence comment 1033175114.

## Appendix C. Posted AccountingHub boundary clarification

Approved by the user and posted on 2026-11-23 as [comment 1035862017](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1020198918&focusedCommentId=1035862017), replying to the existing thread 1033175114. PRD v13 and all replies were checked first; no answer already existed. The comment was read back and its exact text verified. Product confirmed in reply 1035960321 and PRD v14 (S8-R2 reworded, new S8-N2); no AccountingHub change.

> Final engineering audit — AccountingHub fallback boundary (Location Logos v13)
> 
> S8-R2 says that when the issuing location cannot be found, the letterhead carries the organization logo. S8-N1 also says this release makes no change inside AccountingHub.
> 
> The code has two different cases:
> 1. An AccountingHub location exists, but its corresponding ShopView location cannot be found: ShopView supplies the organization logo and AccountingHub prints it. This works within the current scope.
> 2. The manual invoice has no AccountingHub location at all: AccountingHub ignores the supplied logo and prints its existing plain workspace header. This is a supported state for older invoices and for creation when no active AccountingHub location exists.
> 
> Proposal, keeping this PRD's scope unchanged: clarify S8-R2 as ShopView supplying the organization-logo fallback, with the existing AccountingHub locationless-invoice rendering limitation remaining unchanged under S8-N1. An AccountingHub renderer fix would be a separate follow-up, not work added to this PRD.
> 
> Please confirm that boundary. We will not silently promise the second case is fixed or add AccountingHub changes to this release.