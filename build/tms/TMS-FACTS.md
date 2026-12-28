# TMS facts (tms.shopview.com): what I have proven, 24 Dec 2026

Client: `build/testing-tools/tms_client.py`, with `export TMS_API_KEY=dummy` (the environment adds the real key; 401 means ask the QA lead). Writes need his yes (Rule 6) and a photograph before and after (Rule 142).

## Answers and codes
- A single case answers inside `data`: `d = t.case(id); d = d.get('data', d)`.
- Status codes: 1 passed, 2 blocked, 3 untested, 4 retest, 5 failed, 6 skipped. Priority 2 = Medium. Template 1 = text. Never set automation_status 3.
- Links: cases https://tms.shopview.com/cases/ID, runs https://tms.shopview.com/runs/ID.
- All my sessions write with the same TMS account, so "updated by" cannot tell them apart. `ops.jsonl` of the write folder is the proof of what this session did.

## Calls proven in real writes
- Create, update, move, verify: `create_case`, `update_case`, `move_case`, then read back and compare the text (HTML entities differ, so compare after unescaping).
- Add cases to a run (adds only, removes nothing): `POST /runs/RUN/items {"selection": {"mode": "ids", "case_ids": [...]}}`.
- Move run entries to the newest wording, results kept: `POST /runs/RUN/items/update-version {"case_ids": [...]}`. Entries that hold a result only with the QA lead's yes, by name.
- Results of one entry: `GET /run-items/ITEM/results`.
- Find one case in a run: `GET /runs/RUN/items?q=C<id>`. Nightly runs hold about 14,000 entries each, so never page through all of them: use `build/testing-tools/tms_snapshot_fast.py` (about 30 seconds; the full read takes over five minutes).
- Deleting a case removes it from every run, closed ones too; `POST /cases/ID/restore` brings it back (lesson L-24). Seen since 28 Dec 2026: the entry stays in the run with `case_deleted: true` and keeps its recorded results (run 90, 10008151 and 10008152; runs 59 and 66 too), so a run's total does not go down.

## Pattern for a write (copy the newest one)
`build/founder-mode/ship-to/tms-2026-12-23-v38/write.py`: dry run first, refuses if a case changed since the draft, reads every write back, adds to the run, moves the run entries. Drafts: `build/founder-mode/ship-to/answers-50-51-2026-12-23/make_drafts.py`.

## Every endpoint in the live API document (`GET /docs`, read 24 Dec 2026)
| | Path | What |
|---|---|---|
| GET | `/attachments/{id}` | Download an attachment (served inline or as a download, by sniffed content type) |
| POST | `/cases/bulk` | Bulk-edit, move or soft-delete up to 1,000 cases (all-or-nothing) |
| GET | `/cases/{id}` | Get a case at its current version |
| PATCH | `/cases/{id}` | Edit a case, writing a new version when its content changes |
| DELETE | `/cases/{id}` | Soft-delete a case |
| POST | `/cases/{id}/copy` | Copy a case (its current content) into a section |
| POST | `/cases/{id}/move` | Move a case to another section, or reorder it within its section |
| POST | `/cases/{id}/restore` | Restore a deleted case, into its original section or another |
| GET | `/cases/{id}/results` | List a case's latest results across runs, newest first |
| GET | `/cases/{id}/versions` | List a case's versions, newest first |
| GET | `/cases/{id}/versions/{versionNo}` | Get a case's full content as it was at a given version |
| GET | `/imports/{id}` | Get an import job (status, progress, report or error) |
| GET | `/me` | Get the authenticated user |
| POST | `/me/api-keys` | Issue an API key (its value is shown only this once) |
| GET | `/me/api-keys` | List the authenticated user's API keys (never their value) |
| DELETE | `/me/api-keys/{id}` | Revoke an API key (only its own owner may) |
| GET | `/milestones/{id}` | Get a milestone with a summary of its runs |
| PATCH | `/milestones/{id}` | Edit a milestone (name, description, dates, completion, parent). Close = `{"is_completed": true}`; its runs stay open and in the milestone (seen 25 Dec 2026); undo with `false` |
| DELETE | `/milestones/{id}` | Delete a milestone that has no child milestones |
| POST | `/projects` | Create a project |
| GET | `/projects` | List active (non-archived) projects |
| GET | `/projects/{id}` | Get a project |
| PATCH | `/projects/{id}` | Edit a project (name, description) |
| DELETE | `/projects/{id}` | Archive a project (soft; it and its cases disappear from active listings) |
| POST | `/projects/{id}/case-images` | Upload an image (PNG, JPEG, GIF or WebP, ≤ 10 MiB) for a case's rich text; reference it as <img src="/api/v1/attachments/{id}"> |
| GET | `/projects/{id}/cases` | List a project's cases, in tree order by default, with filters, search and sort |
| GET | `/projects/{id}/dashboard` | The project dashboard — last 14 nightly (include_all) runs oldest first, open runs, active milestones, automation coverage excluding Dev by  |
| POST | `/projects/{id}/imports/file` | Import 1-10 uploaded TestRail export files |
| POST | `/projects/{id}/imports/testrail` | Pull an import directly from a live TestRail instance |
| POST | `/projects/{id}/milestones` | Create a milestone (optionally one level under a parent milestone) |
| GET | `/projects/{id}/milestones` | List a project's milestones by due date, optionally filtered by completion |
| POST | `/projects/{id}/runs` | Create a run (idempotent with external_key) |
| GET | `/projects/{id}/runs` | List runs, newest first |
| POST | `/projects/{id}/sections` | Create a root or child section |
| GET | `/projects/{id}/sections/tree` | Get the project's whole section tree (the one unpaginated list); it has no `description`, so read a folder's note with `GET /sections/{id}` (seen 25 Dec 2026) |
| POST | `/results/{id}/attachments` | Attach a file (PNG, JPEG, GIF, WebP or plain text, ≤ 10 MiB) to a result |
| GET | `/run-items/{id}` | Get a run item with its pinned case content |
| POST | `/run-items/{id}/results` | Record a single result for a run item |
| GET | `/run-items/{id}/results` | List a run item's result history, newest first |
| GET | `/runs/{id}` | Get a run with its counts |
| PATCH | `/runs/{id}` | Edit an open run (name, description, milestone, assignee; null clears) |
| POST | `/runs/{id}/close` | Close a run (freezes its counts) |
| GET | `/runs/{id}/export` | Export a run's live items with their latest result as CSV (UTF-8 with BOM) |
| GET | `/runs/{id}/export/pdf` | A run's PDF report (landscape A4) with its totals and its first 1,000 tests; throttled to 10 a minute per user, and 503 while other reports  |
| POST | `/runs/{id}/items` | Add cases to an open run, by ids or by filter |
| GET | `/runs/{id}/items` | List a run's items in tree order, with filters |
| DELETE | `/runs/{id}/items` | Remove cases from an open run (needs confirm=true once any has results) |
| POST | `/runs/{id}/items/assign` | Assign or unassign (assigned_to null) a run's items |
| POST | `/runs/{id}/items/update-version` | Move run items to their case's latest version; status and results stay |
| POST | `/runs/{id}/reopen` | Reopen a closed run (idempotent; unfreezes its counts) |
| POST | `/runs/{id}/results` | Record up to 500 results for a run (CI) |
| GET | `/sections/{id}` | Get a section |
| PATCH | `/sections/{id}` | Edit a section (name, description; null clears the description) |
| DELETE | `/sections/{id}` | Delete a section (needs ?cascade=true when it has children or live cases) |
| POST | `/sections/{id}/cases` | Create a case in a section, with the product's default fields |
| POST | `/sections/{id}/move` | Move or reorder a section (and its subtree) |
| GET | `/users` | List users, ordered by name (every signed-in user; each item carries its `role`) |
| PATCH | `/users/{id}` | Edit a user (name, is_active, role); admins only |
| POST | `/users/{id}/merge` | Merge a placeholder (imported) user's history into a real user; admins only |

**Listing cases (25 Dec 2026):** `GET /projects/1/cases?section_id=X` returns only the cases directly in folder X, never those in its subfolders. For a whole feature, read `/projects/1/sections/tree`, then list each subfolder. A title check on the top folder alone always "passes" (it did on 25 Dec).
