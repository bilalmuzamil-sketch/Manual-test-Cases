# Sales by Technician: source check after Chris's answers, 26 Dec 2026 (NOT yet in TMS)

| Source | Now | Before | Result |
|---|---|---|---|
| PRD 1042710552 | v38 | v37 | every changed line read (`sources/prd-diff-v37-to-v38-2026-12-26.txt`): S4-E5, E5a, E5b, S6-R2a, R2b, R18, R18a, R18b, S9-N3, messages of Stories 6, 8, 9 |
| Technical plan 1102970919 | v4 | v3 | brought to PRD v38; no difference with the PRD except the on/off switch (question 27) |
| Design 7XW1BTKe | 1798323017-5b4d | 1798207566-634d | 100 files compared by hash: only the captions of "Deleted technician" and "Expand all" changed, no picture; both agree with PRD v38; C10006442 and C10006458 stay |
| Version on QA | v26.52.3-c7d8395 | same | the two changes of PRD v38 (above 10,000 lines; deleted lead technician) are not in it |

A line's lead technician is the first technician put on it (code, LineDialog.vue: tech_assigned_id = first of the assigned technicians). So "the only technician" is always the lead.
Proposed (`CHANGE-LIST.json`): 3 changed (C10006320, C10008149, C10008150), 6 new (S4-37, S4-38 held, S4-39 held, S6-43, S6-44 held, S6-45 on staging). Readiness exit 0, timing check PASS.
Also proposed, no draft yet: S4-E5b (technician deleted BEFORE the release, line still open) needs a record made on staging before the feature gets there.
