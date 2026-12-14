# TMS (tms.shopview.com) — facts taken from the "TMS dashboard origin investigation" session (read 1 Dec 2026)

FACTS ONLY (Rule 118): read from branch `claude/wizardly-hamilton-2wo3hh`, `build/tms/TMS-FACTS.md` (636 lines, read in full),
`build/testing-tools/tms_client.py`, `tms_results_snapshot.py`, `load_creds.py` (copied here unchanged). Nothing in that session's
rule files or SYNC-POLICY is adopted as a rule here. QA lead, 1 Dec 2026: TMS replaces TestRail for our test-case work.

## Access
- API base https://tms.shopview.com/api/v1, OpenAPI at /api/v1/docs (public). Key `svtm_…` as `Authorization: Bearer`; ours lives only in
  /tmp/tms/creds.json (chmod 600), resolved by `load_creds.tms_key()`. Key owner: TMS user 4 = Bilal Muzamil (role "user", not admin).
- Rate limit: 1,200-token bucket, 20/s refill; 429/503 carry Retry-After (the client honours it). Reads retried on dropped connections;
  writes NEVER retried after a dropped connection (they may have landed).

## CRUD map (TestRail → TMS)
- Folders: tree `GET /projects/1/sections/tree` (unpaginated); create `POST /projects/1/sections {name, parent_id, description}`;
  update `PATCH /sections/{id}`; move `POST /sections/{id}/move`; delete `DELETE /sections/{id}?cascade=true`.
- Cases: read text ONLY with `GET /cases/{id}` (the list `GET /projects/1/cases?section_id=N&page&per_page=250` returns text as null);
  create `POST /sections/{id}/cases`; update `PATCH /cases/{id}` (new version when content changes); soft delete `DELETE /cases/{id}`,
  undo `POST /cases/{id}/restore`; move `POST /cases/{id}/move {section_id}`; copy `POST /cases/{id}/copy`; bulk `POST /cases/bulk`
  (≤1,000, all-or-nothing); history `GET /cases/{id}/versions[/{n}]` (full content per version).
- Fields: title, template (1 Text, 2 Steps), preconditions, steps, steps_separated, expected, priority (1-4), type (1-12),
  refs, automation_status (1 Not Automated, 2 Cannot, 3 Automated = automation owner's flag, never set by us, 4 Pending),
  automation_type, test_layer (1 Unclassified, 2 E2E, 3 Dev, 4 Manual), is_deferred. Text stored as HTML (compare rendered text).
- Pictures: `POST /projects/1/case-images` (multipart, PNG/JPEG/GIF/WebP ≤10 MB) → reference `<img src="/api/v1/attachments/{id}">`.
- Runs: create `POST /projects/1/runs {name, selection, milestone_id, assigned_to, external_key}` (external_key makes it idempotent);
  add items `POST /runs/{id}/items` (additive); remove `DELETE /runs/{id}/items` (needs confirm=true once any item has results);
  results `POST /run-items/{id}/results`, batch `POST /runs/{id}/results` (≤500); close/reopen `POST /runs/{id}/close|reopen`;
  read `GET /runs/{id}`, `GET /runs/{id}/items` (current_status, latest_result, version_no, is_latest_version).
- Milestones: `/projects/1/milestones` (list/create), `/milestones/{id}` (read/update/delete). TMS-created ids start at 10,000,000
  (cases, folders, milestones); runs are numbered 1, 2, 3…
- Status ids: 1 Passed, 2 Blocked, 3 Untested, 4 Retest, 5 Failed, 6 Skipped.

## Traps recorded by that session
- RUNS PIN CASE VERSIONS: a run keeps the version each case had when it was added; later edits do not reach the run. Removing and
  re-adding does not re-pin; only a NEW run pins the latest. Rebuilding a run is only safe when it has no results.
  CORRECTION (read from the API's own /api/v1/docs, 14 Dec 2026): `POST /runs/{id}/items/update-version` with `{"case_ids": [...]}` or
  `{"all": true}` moves run items to their case's latest version, "status and results stay"; returns `{"updated": n}`. Used before by the
  Bill To scripts (build/founder-mode/bill-to/*/apply*.py). Under Rule 142 still re-pin only items with no results unless the QA lead agrees.
- Angle-bracket placeholders (`<seeded VIN>`) are destroyed with everything after them: send them entity-escaped or use [brackets].
- A user imported from TestRail is a placeholder (cannot be assigned) until they sign in once with Google.
- A "conflict" may be our own earlier write: prove from op logs before treating it as a person's edit; re-prove "only mine" right
  before each write (another session overwrote a person's TMS edit once, 16 Nov).
- Nightly runs (Vladimir Tomovic, ~22:10 UTC, "include all cases") pick up new cases by themselves.
- Results protection: `tms_results_snapshot.py` snap before / snap after / compare (exit 1 on any changed or lost result, status,
  comment, assignee or run total).

## Bill To in TMS (live read 1 Dec 2026, read-only)
Folder 10000025 "Bill To" (24 folders): 231 live cases; 230 last edited by Vladimir Tomovic (TMS user 2) on 27 Nov 2026 (reworked
against PRD v18; 25 created by him; 73 deleted by him); run 36 "Bill To - Execution" (milestone 10000000, Mudassir, 231 items, 0 results)
was re-pointed by him to his versions ("147 superseded cases removed (all untested)").
