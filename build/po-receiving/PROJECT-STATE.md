# PO and Receiving (Fast, Flexible Purchase Orders and Receiving): project state

- **Named:** the QA lead said "Tech Review" on 21 Dec 2026, then said to use the PRD's name instead; squad name **PO and Receiving** (ticket prefix), full name "Fast, Flexible Purchase Orders and Receiving".
- **Epic:** SV-13714. **PRD:** Confluence 943128585 v146 (Draft v1.3). **Design:** claude.ai artifact EGZySpWd8PyEb7DSxmiHsV v1797792174-b3a8.
- **PO:** Ammar Mughamis. **Design authority:** Fabian Bonjean, Mathieu Lachapelle.
- **Intake:** `INTAKE-2026-12-21.md`, 3 of 7 PRESENT (missing: tech plan, QA branch, TMS target).
- **Ticket ledger:** `TICKET-LEDGER.json`, 23 rows, all PENDING-INTAKE.

## Status (21 Dec 2026)
Intake done; Rule 153 answers recorded below. Next: read the PRD (v146) and the Review Decisions page (v84) in full, drive the design, build the V1 baseline, then draft. No case drafted and no TMS write.

## Case-creation answers (QA lead, 21 Dec 2026, Rule 153 set)
| # | Question | Answer |
|---|---|---|
| Q1 | Project type | **V2 / upgrade**: also derive the "must not change" set from today's PO/receiving behaviour and the PRD's "as today" lines (Rule 96, skill 17); risky silences become PO questions. Existing TMS sections for today's behaviour (baseline / retire candidates, not touched): Core app cases / Parts / Purchase Orders (31); Parts / Multi Bin / Receive Parts from Purchase Order (3002); Roles and Permissions / Parts Returns and Purchase Orders (310); Simple Flow (4061-4078); Simple Flow V2 Receiving / Purchase Order Pages / Receive Later (6670-6672) |
| Q2 | Inputs (tech plan missing) | **Go on, add it later**: cases from PRD + design + tickets now; when the tech plan comes, check it against every case, add its cases and the tech-plan vs PRD sheet |
| Q3 | Process (Rule 11) | **Full new suite**: read every source in full, drive the whole design, cases + design cases + PO questions + gates; stop before any TMS write and ask |
| Q4 | Live-build check (Rule 22) | **No, case writing only**: AUTOMATION line "Not available on Build to test Yet" |
| Q5 | Quotes and design references (Rule 117, 16th) | **No**: Expected Result then only the AUTOMATION line; pictures attached; References = ticket + PRD story/requirement ids |
| Q6 | State check (Rule 152) | **From the requirements only** |
| Q7 | PO question format (Rule 131) | **claude.ai question page** (as Ship To) |
| Q8 | PRD Validation sheet | **Not yet, continue without it**; edit or create cases when it comes |
| TMS | Folder | **New top-level folder** (not under Founder Mode), named like its neighbours, e.g. "Fast, Flexible Purchase Orders and Receiving (MM/DD/YYYY)"; created only after the TMS write permission |
| Name | Squad name | QA lead: use the PRD's name. **PO and Receiving** / "Fast, Flexible Purchase Orders and Receiving" |
