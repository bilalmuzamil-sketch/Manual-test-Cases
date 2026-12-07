# Ship To — project state

Intake: `INTAKE-2026-12-07.md` (NEW feature; no quotes / design-reference blocks; PO questions on a claude.ai question page; tech plan
not shared yet).

## TMS
- Folder **10000170 "Ship To"** under Founder Mode (20434), created 7 Dec 2026, placed directly below "Bill To" (10000025)
  ("Shop- To should sit below Bill-to"). Done with `POST /sections/{id}/move {"parent_id":20434,"position":12}`: `position` is the
  0-based index among the siblings (12 = 13th place). The first move call renumbered the Founder Mode folders 1..15 in their existing
  order (they were 1236..1331); nothing else moved. Ops log `ops-tms-2026-12-07.jsonl`.
- No cases yet; no run yet.

## Work in progress (7 Dec 2026)
- Worker A: PRD v21 + tickets → `DRAFTS-LIBRARY-2026-12-07.json` (brief `WORKER-BRIEF-LIBRARY.md`).
- Worker B: design drive → `design-2026-12-07/`, `DRAFTS-DESIGN-2026-12-07.json` (brief `WORKER-BRIEF-DESIGN.md`).
