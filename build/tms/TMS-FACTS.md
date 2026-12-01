# Shopview TMS — facts for doing what we used to do in TestRail

**Written 2026-10-26.** Host: **https://tms.shopview.com** · API base: **`/api/v1`** · API reference:
**`GET https://tms.shopview.com/api/v1/docs`** (OpenAPI 3.1, public, no login). Snapshot:
`build/tms/tms-openapi-2026-10-26.json` (sha256 `71257fb2…dc1cc29e`). Client:
`build/testing-tools/tms_client.py` · key resolver: `build/testing-tools/load_creds.py` → `tms_key()`.

## 0 · How sure each fact is — read this before relying on anything below

| Mark | Means | Where it came from |
|---|---|---|
| **[API-DOC]** | Written in TMS's own OpenAPI document | `tms-openapi-2026-10-26.json` |
| **[LIVE]** | Observed from tms.shopview.com on 2026-10-26, **without logging in** | curl, logged below |
| **[UI-CODE]** | Read from the TMS front-end JavaScript, **not** confirmed by a live write | assets served on 2026-10-26 (build `index-BLs1hNAZ.js`) |
| **UNVERIFIED** | Not yet observed. The first session with a key must confirm it and update this file | — |

**Keyed READS were made on 2026-10-26 — see §6, which overrides any UNVERIFIED below that it
covers. No WRITE has been made yet**, so request-body shapes are still UNVERIFIED.

**Live observations (2026-10-26, unauthenticated):**
- `GET /api/v1/me` with no token → **401** `"JWT Token not found"`.
- With `Authorization: Bearer svtm_<invalid>` → **401** `"Invalid API key."` The API-key path exists.
- `GET /api/v1/docs` → **200**, OpenAPI 3.1, title *"Shopview Test Management Tool API"*.
- Errors are RFC 7807 `application/problem+json`, e.g. `"No route found for "GET …""`.

## 1 · Access

- **[API-DOC]** People sign in to the website with **Google Workspace only**; there is **no password login**.
- **[API-DOC]** Scripts use an **API key `svtm_…`**: `Authorization: Bearer svtm_…`, or Basic `email:svtm_…`.
  Keys are issued in the UI at **Settings → API keys** ([UI-CODE] labels: *"New API key"*, *"Copy your key
  now"*, *"It is shown only once. Store it in your CI secrets."*). A key belongs to the person who made it,
  and its actions are recorded under that person.
- **[API-DOC]** *"API keys never manage users or API keys."*
- **Secrets rule (82) applies unchanged:** the key lives in `TMS_API_KEY` (env var), or in
  `/tmp/shopview-creds.env` as `TMS_API_KEY=…`, or in `/tmp/tms/creds.json` as `{"api_key": "…"}`.
  Use `chmod 600`. **Never commit it.** Run `scan_secrets.py --staged` before every commit.
- **[API-DOC] Rate limit:** 1,200-token bucket per key, refilled at 20/second. A **429** carries
  `Retry-After` (usually 1 s). A **503** with `Retry-After` means the database was busy; retry. The client
  handles both.

## 2 · TestRail operation → TMS operation

| We used to (TestRail API v2) | In TMS (`/api/v1`) | Notes |
|---|---|---|
| `get_projects` | `GET /projects` | [API-DOC] Lists active (non-archived) projects only |
| `get_sections` + **manual paging (250 trap)** | `GET /projects/{id}/sections/tree` | [API-DOC] *"the one unpaginated list"*, nested `children`. **The 250-row silent truncation trap does not exist here.** |
| `add_section` | `POST /projects/{id}/sections` | [API-DOC] *"Create a root or child section"*. Body fields `name`, `description`, `parent_id` are **[UI-CODE], UNVERIFIED** |
| `update_section` | `PATCH /sections/{id}` | [API-DOC] name, description (`null` clears description) |
| `move_section` | `POST /sections/{id}/move` | [API-DOC] moves the subtree too. **Body UNVERIFIED** |
| `delete_section` | `DELETE /sections/{id}?cascade=true` | [API-DOC] cascade needed when it has children or live cases. ([UI-CODE] sends `cascade=1`) |
| `get_case` | `GET /cases/{id}` | [API-DOC] current version |
| `get_cases` (paged `&limit&offset`) | `GET /projects/{id}/cases?page=N&per_page=250` | [API-DOC] returns `{data, meta:{page,per_page,total}}`. Filter/search/sort parameter names are **not in the doc — UNVERIFIED** |
| `add_case/{section_id}` | `POST /sections/{id}/cases` | [API-DOC] 201. **Body fields are [UI-CODE]** — see §3 |
| `update_case` | `PATCH /cases/{id}` | [API-DOC] *"writing a new version when its content changes"*; can return **409** (cause not documented — UNVERIFIED) |
| `delete_case` | `DELETE /cases/{id}` | [API-DOC] **soft delete**; `POST /cases/{id}/restore` brings it back (optionally into another section) |
| `move_cases_to_section` | `POST /cases/{id}/move` `{section_id, position?}` | [API-DOC] + [UI-CODE] body |
| `copy_cases_to_section` | `POST /cases/{id}/copy` `{section_id}` | [API-DOC] + [UI-CODE] body |
| bulk updates | `POST /cases/bulk` | [API-DOC] edit / move / soft-delete **up to 1,000 cases, all-or-nothing**. **Body UNVERIFIED** |
| `get_history_for_case` | `GET /cases/{id}/versions` · `GET /cases/{id}/versions/{n}` | [API-DOC] **full content at every version.** This gives Rule 87 (snapshot and diff) a server-side record |
| `get_case_fields` | — | No such endpoint. The case fields are fixed (§3) |
| `add_run` | `POST /projects/{id}/runs` | [API-DOC] `name`* · `selection`* · `milestone_id` · `assigned_to` · `external_key` (idempotency) |
| `update_run` with `case_ids` | `POST /runs/{id}/items` (add) · `DELETE /runs/{id}/items` (remove) | [API-DOC] **Adding is additive.** TestRail's "a partial `case_ids` list deletes tests" trap does not apply. Removing needs `confirm=true` once any item has results |
| `add_result_for_case` | `POST /run-items/{id}/results` · batch `POST /runs/{id}/results` (≤ 500) | [API-DOC] |
| `close_run` | `POST /runs/{id}/close` · `/reopen` | [API-DOC] |
| milestones | `/projects/{id}/milestones`, `/milestones/{id}` | [API-DOC] |
| — | `POST /projects/{id}/imports/testrail` · `/imports/file` · `GET /imports/{id}` | [API-DOC] Pulls from a live TestRail or from export files |

**Run `selection` ([API-DOC] `Selection` schema):** `{"mode":"all"}` · `{"mode":"ids","case_ids":[…≤10,000]}` ·
`{"mode":"filter","section_ids":[…],"priority":[…],"type":[…],"automation_status":[…],"test_layer":[…],"ref":"…"}`.

**Result status ids ([API-DOC], same as TestRail's):** 1 Passed · 2 Blocked · 3 Untested (*"never
recordable"*) · 4 Retest · 5 Failed · 6 Skipped.

## 3 · Case fields — TestRail field → TMS field

Field names: **[UI-CODE]** (the `CaseEditor` payload). Numeric ranges: **[API-DOC]**. Labels: **[UI-CODE]**.
**UNVERIFIED until the first live create is read back.**

| TestRail | TMS | Values |
|---|---|---|
| `title` | `title` (required) | text |
| `template_id` | `template` | 1 Text · 2 Steps |
| `custom_preconds` | `preconditions` | text / null |
| `custom_steps` | `steps` | text / null (Text template) |
| `custom_steps_separated` | `steps_separated` | `[{"content": "…", "expected": "…"}]` / null (Steps template) |
| `custom_expected` | `expected` | text / null |
| `priority_id` | `priority` | 1 Low · 2 Medium · 3 High · 4 Critical |
| `type_id` | `type` | 1 Acceptance · 2 Accessibility · 3 Automated · 4 Compatibility · 5 Destructive · 6 Functional · 7 Other · 8 Performance · 9 Regression · 10 Security · 11 Smoke & Sanity · 12 Usability |
| `refs` | `refs` | text |
| `custom_atmstatus` | `automation_status` | 1 Not Automated · 2 Cannot be automated · **3 Automated** · 4 Pending (**the same values as TestRail**) |
| `custom_automation_type` | `automation_type` | 0 None · 1 E2E · 2 Functional · 3 Unit |
| *(none)* | `test_layer` | 1 Unclassified · 2 E2E · 3 Dev · 4 Manual — **new; which value our manual cases carry is a QA-lead question** |
| *(none)* | `is_deferred` | true/false (UI label *"Deferred"*) — **new; meaning not documented — QA-lead question** |
| `custom_status`, `custom_mission`, `custom_goals`, `custom_ai_type`, `custom_ai_model`, `custom_testrail_bdd_scenario`, … | **no TMS field** | The import screen reports *"Unknown: …"* and *"Discarded: …"* ([UI-CODE]). **Whether any of our data was dropped on import is UNVERIFIED** |

**🛑 Carried-over guard:** `automation_status` **3 = Automated** is the automation owner's own flag
(Rules 65/71). We send **1**. `tms_client.case_payload()` refuses 3, the same way `testrail_add_case.py` did.

**Case editor defaults ([UI-CODE]):** template 1 · priority 2 · type 7 · automation_status 1 ·
automation_type 0 · test_layer 1 · is_deferred false.

## 4 · IDs and links (Rule 8)

- **[API-DOC]** *"ids are TestRail's where they came from (cases, sections, milestones)."* An imported
  case keeps its TestRail number, so **C12345 in TestRail = case 12345 in TMS**. Whether our estate has
  actually been imported, and into which TMS project, is **UNVERIFIED**.
- **[UI-CODE]** The case-id box accepts *"C1943, 1944 C2001"*, so the C-prefix is still the display form.
- **Case link: `https://tms.shopview.com/cases/<id>`** ([UI-CODE] route `cases/:caseId`). Run link:
  `https://tms.shopview.com/runs/<id>`. **UNVERIFIED** that these open directly after Google sign-in.
- How TMS numbers a **new** case (above the highest imported TestRail id, or otherwise) is **UNVERIFIED**.

## 5 · Open questions — first live session, or the QA lead

1. **The key.** Someone signed in with Google issues a key (Settings → API keys) and puts it in `/tmp`.
   Whose name should our writes carry?
2. **Has the TestRail estate been imported?** Which TMS project is ours (the URL used was
   `/projects/1/dashboard`), and does the group/section tree match TestRail's?
3. **Is TestRail now read-only, or retired?** Are we writing to TMS only, or to both during a changeover?
4. **Do the active runs 352 / 357 / 359 move**, and do they keep the same numbers?
5. **Values for the two new fields:** `test_layer` (Manual = 4?) and `is_deferred`.
6. **Dropped custom fields** — `custom_status`, `custom_mission`, `custom_goals`, AI fields: needed or not?
7. **"Foreign" cases (Rule 38)** were identified by TestRail's `created_by = 3`. What is the TMS
   equivalent — the creator on case version 1?

## 6 · [LIVE] Confirmed with a key — 2026-10-26, READ-ONLY (no writes made)

Key holder: the QA lead's own key (TMS user **id 4**, role `user`). Stored only at `/tmp/tms/creds.json`.

- **Project:** `GET /projects` returns one project — **id 1 "ShopView"**, with **7,324 cases** (`meta.total`).
- **The TestRail estate IS imported, and ids ARE preserved.** The section tree (871 sections) carries
  TestRail's section numbers: **4110 = "Filters - (2026)"**, **3527 = "Custom Roles - (Revised)"**,
  **6769 / 6721** = the Global Search V2 sections. Group **4094** (Global Search) was **not** found as an id.
- **Case fields read back (C43841)** — exactly the §3 names: `title, template, preconditions, steps,
  steps_separated, expected, priority, type, refs, automation_status, automation_type, test_layer,
  is_deferred`, plus server fields `id, project_id, section_id, display_order, version_no, created_by,
  updated_by, created_at, updated_at, deleted_at`. **§3 field names are therefore [LIVE] for reads**;
  that the same names are accepted on create/patch is still to be confirmed by the first write.
- **Text is stored as HTML** (`<p>…<br />`, `&#039;`) — the same rendered-text comparison rule as
  TestRail applies (compare tags-stripped, entities-decoded, whitespace-collapsed).
- **`refs` came through the import re-split on spaces** (C43841: map `SV-9271 (S6a-R1; S6a-R2; S1-R6) [spec v21 2026-08-14]`
  → TMS `SV-9271, (S6a-R1;, S6a-R2;, S1-R6), [spec, v21, 2026-08-14]`). **Finding — ask before "fixing" (Rule 41/113 scope).**
- **Ours vs foreign:** imported cases written by us carry **`created_by: 4`** (our user). Candidate answer to §5 Q7 — confirm with the QA lead.
- **Cases created natively in TMS get high ids** — `sort=-id` (works; `sort=id` ascending) shows **724220** etc.,
  created **2026-10-23** by user 4 in section **84270**. **Some session is already writing to TMS** — find out which before writing (Rule 83 lane ownership).
- **Spot-check of our id-maps (3 cases per map: first, middle, last — a gate check, NOT a full reconciliation):**

| id-map | Result |
|---|---|
| filters · inline-add-edit-parts · printer-friendly-wo · report-suite · schedule | 3/3 present, title identical |
| invoice-ui-refresh | 2/3 identical; C53480 title differs |
| global-search | 3/3 present, **all 3 titles differ** from our id-map (e.g. C45140 now starts "SV-9167 Obsoleted - …") |
| simple-flow-v2 | C44549 / C44609 present but titles differ; **C44579 → 404** |
| digital-inspections-v2 | **all 3 → 404** (C44506, C44527, C44548) |
| fees-discounts · invoice-design-selection · simple-flow | id-map has no C-ids to check |

  **Not yet explained:** whether the 404s / title differences come from the import, from later TestRail edits
  our id-maps never picked up, or from deletions. **TestRail could not be read this session (no TestRail
  credentials present), so the cause is UNVERIFIED** — a full scripted reconciliation per project is the next step.

## 7 · [LIVE] TestRail group 91454 "Credit Terms" vs TMS — compared 2026-10-27 (read-only, every case)

- **Same folder, same ids.** TestRail 91454 = TMS 91454 (*Founder Mode (September 2026) > Credit Terms*), 15 sections both sides.
- **All 332 TestRail cases exist in TMS** (same ids C723865–C724209). **TMS also holds 12 cases TestRail does not**
  (C723891, C723892, C723935, C723963, C723964, C723994, C723998, C724023, C724025, C724125, C724126, C724185) —
  TestRail answers `400 "not a valid test case"` for each, i.e. they no longer exist there.
- **🔴 TMS holds STALE text for all 332.** Every case in TMS is still version 1, timestamped
  2026-10-23 03:34–06:39 UTC (TestRail's creation times). **All 332 were then edited in TestRail on
  2026-10-26 17:07–17:35 UTC** (by our TestRail user, id 3), and **none of those edits reached TMS**:
  preconditions differ on 332, expected on 332, steps on 224. Example: TMS still has the
  *"Setup file (for Claude sessions…)"* block and `{Location-A}` / `{Term-A}` placeholders in all 332;
  TestRail has neither.
- **⇒ The import is a ONE-TIME SNAPSHOT, not a sync.** Any TestRail write after the import date is
  missing from TMS until it is re-imported or re-written there.
- **🛑 TRAP — `GET /projects/{id}/cases` (the list) does NOT return case text:** `preconditions`,
  `steps` and `expected` come back `null` in the list. Read text only with `GET /cases/{id}`. A compare
  built on the list reports every case as blank (this one did, and was caught on re-check — Rule 110).
- **`GET /projects/{id}/cases?section_id=N` works** as a filter (one section, no subsections).
- `refs` differ only by spaces after commas (`SV-11670,SV-11680` vs `SV-11670, SV-11680`).

## 8 · [LIVE] Milestone 5 and its runs — synced TestRail → TMS 2026-10-27

- **Milestone ids are preserved by the import**: TestRail milestone 5 = TMS milestone 5 (*"Next Release -
  More Test Runs To Be Added (Oct 2026)"*). TMS description was missing *"on the QA lead's order: the next
  milestone;"* — the only phrase containing an apostrophe (possible import defect, seen once). Synced from TestRail.
- **Run ids are NOT preserved** — TMS numbers runs 1, 2, 3… **Run map (TestRail → TMS):**

| TestRail run | TMS run | Cases | Note |
|---|---|---|---|
| 547 Splitting Sales Representatives - Execution | **6** | 176/176 | created 2026-10-27, `external_key` `testrail-run-547` |
| 549 A/R and A/P Report Sorting, Export and Location Filter - Execution | **7** | 349/356 | **7 cases not in TMS** (C797940–C797946) — add once those cases exist |
| 551 Credit terms - Execution | **8** | 323/323 | created 2026-10-27 |
| 552 Maintenance reminder (Chunk1 and 2) | **4** "Mantenence Reminders" | 299/299 same set | pre-existing TMS-native run; **TMS holds results (38 P / 34 F / 2 B) that TestRail does not** |

- Runs are created with `external_key = testrail-run-<id>` so a re-run returns the existing run (idempotent, [API-DOC]).
- TestRail user 3 = TMS user 4 (same email).
- Text the API stores is HTML-entity-encoded (`'` → `&#039;`); compare rendered text.

## 9 · Decisions executed 2026-10-27 (QA lead: "1. Delete · 2. Option A · 3. Yes")

- **Deleted (soft) 23 TMS-only cases** in Splitting Sales Representatives (5), A/R and A/P (6), Credit Terms (12).
  Each was only in the nightly runs 1/2/3/5, Untested, no results. Restorable with `POST /cases/{id}/restore`.
- **Created 7 TestRail-only A/R and A/P cases in TMS** (C797940–C797946 → **TMS C10000000–C10000006**),
  read back identical, and added to TMS run 7 (now 356 = TestRail run 549).
  **TMS-native case numbers start at 10,000,000.** Mapping kept in `build/tms/tr-tms-case-map.csv`; `tms_sync.py` reads it.
- **First TMS → TestRail sync: 74 results** from TMS run 4 (recorded by **Nebojsa Glavinic**, TMS user 3)
  copied to TestRail run 552 with `add_results_for_cases`. Run 552 now reads 38 Passed · 34 Failed · 2 Blocked ·
  225 Untested — identical to TMS run 4, every case checked. TestRail shows the API-key owner (Bilal) as author,
  so each comment names the real tester and TMS timestamp. **This overrides, by the QA lead's explicit
  instruction, the older playbook §J line "Log ONLY Passed cases to a run"** — that line is TestRail-era
  guidance and should be reviewed under the TMS changeover (Rule 72 proposal pending).

## 10 · 2026-10-28 — What/Why (20437), Part Lifecycle (20439), and the What/Why run

- **What/Why:** 37 cases updated TestRail → TMS, re-check 37/37 SAME. **Waiting on the QA lead:** 31 TestRail-only
  cases, 17 of them in the TestRail-only folder **105855 "Design — how it looks"**.
- **Part Lifecycle:** 267 updates (running at time of writing). **Waiting:** 96 TestRail-only cases, 49 in the
  TestRail-only folder **105854 "Design — how it looks"**; **19 TMS-only cases** (each checked with `get_case`:
  none exists anywhere in TestRail) and the **TMS-only folder 54275 "Retire OR retest"** (12 of the 19).
- **Run: TMS run 10 "What/Why - Execution"** in milestone 5, 37 items (the 31 TestRail-only cases join once created).
  **Not yet assigned:** TMS answered `422 "User 6 can't be assigned: only active, real users can."`
- **🛑 TRAP — imported people are PLACEHOLDERS until they sign in.** TMS created users from TestRail history
  (`is_placeholder: true`, `is_active: false`) — e.g. **Mudassir Qamar = TMS user 6** (TestRail user 6).
  A placeholder **cannot be assigned** a run or run item. Fix: the person signs in to TMS once with Google,
  then a TMS **admin** merges the placeholder into the real account (`POST /users/{id}/merge`, admins only —
  our key's user is role `user`). Only then assign.
- **No What/Why run exists in TestRail.** Creating one there was NOT done — it was outside the instruction
  (TMS), and the write was stopped by the session's permission guard. Asked the QA lead.
- **tms_sync.py** now walks **both** folder trees (a folder missing on either side is reported, never skipped).

## 11 · 2026-10-28 decisions executed (QA lead: "1. Ok · 2. Yes · 3. Yes")

- **TestRail run 553 "What/Why - Execution"** created in milestone 5 — 68 cases, run and all 68 tests assigned to
  Mudassir Qamar (TestRail user 6). TMS run 10 assignment still waits for Mudassir's first TMS sign-in + an admin merge.
- **Folders created in TMS:** TestRail 105855 → **TMS 10000000** (What/Why > Design — how it looks); TestRail 105854 →
  **TMS 10000001** (Part Lifecycle > Design — how it looks). **TMS-created folders are numbered from 10,000,000, like
  cases.** Map: `build/tms/tr-tms-section-map.csv`, read by `tms_sync.py` (`section_map()`).
- **127 TestRail-only cases created in TMS** (31 What/Why + 96 Part Lifecycle), every one read back identical; numbers in
  `build/tms/tr-tms-case-map.csv` (now 134 rows). The 31 What/Why cases were added to TMS run 10 → **68 items = TestRail run 553**.
- **Re-check after:** What/Why 68/68 SAME, 0 folder gaps. Part Lifecycle 363/363 SAME; left open on purpose: the TMS-only
  folder **54275 "Retire OR retest"** and the 19 TMS-only cases (question to the QA lead).
- **About folder 54275**, from its own TMS description (written by Vladimir Tomovic, 2026-10-21): *"QA lead 2026-10-08:
  cases a manual tester cannot fully run (server error, public API, requests the screen never sends). Kept, not deleted;
  left out of manual runs. The 6 PRD requirements they cover (S4-N1, S4-N2, S5-N1, S9-E9, S13-R19d, S10-R25a) rely on the
  developers' automated tests."*

## 12 · The 19 Part Lifecycle TMS-only cases — checked 2026-10-28 (read only)

- **None exists in TestRail** — not by number (`get_case`) and **not by title** (all 7,414 TestRail cases compared).
  TestRail has **no folder named like "Retire OR retest"**.
- **All 19 came from TestRail originally**: their numbers (154761–573677) are below 10,000,000, i.e. TMS imported
  them with their TestRail numbers. So they existed in TestRail and have since been **removed from TestRail**.
- 12 sit in TMS folder *Founder Mode (September 2026) > Part Lifecycle > Retire OR retest*; 7 in
  *… > Part Lifecycle > S2 Deactivate parts* (1), *S5 Edit tracking state* (4), *S10 Confirming & recording a status change* (2).
- Mudassir Qamar is offline (QA lead, 2026-10-28); the TMS run 10 assignment waits for his sign-in.

## 13 · 2026-10-28 — Part Lifecycle TMS-only cases and folder deleted (Action in TMS)

QA lead, verbatim: *"1. Is that folder deleted in testrail too then yes. 2. If they are deleted in testrail too then yes."*
Conditions checked first: TestRail `get_section/54275` → 400 *"not a valid section"*; `get_case` → 400 for all 19.
- **19 cases soft-deleted in TMS** (restorable with `POST /cases/{id}/restore`), each read back as deleted. They were
  only in the nightly runs 1/2/3/5/9, with no recorded results.
- **Folder 54275 "Retire OR retest" deleted in TMS** once empty (204; now 404).
- **Re-check:** Part Lifecycle 363/363 SAME, 0 folder gaps on either side. What/Why 68/68 SAME (earlier today).

## 14 · 2026-10-28 — WO Board and Tech View (13204) synced (Action in TMS)

- 6 cases updated (allowed); **12 Automated cases updated on the QA lead's "Yes"** (Rules 65/71) — change list for Vlad:
  `build/tms/sync-2026-10-28/VLAD-automated-changes-wo-board-tech-view.md`; **2 TMS-only cases deleted** on his "Yes"
  (C96918, C154887 — both deleted from TestRail: 400 by number, no title match).
- **Re-check:** 340/343 SAME, 0 folder gaps. The 3 left: C682419, C682420, C682421.
- **🛑 TMS BEHAVIOUR — `automation_type` 0 (None) is silently ignored on an Automated case:** PATCH answers 200, the
  value stays 1 (E2E), no new version. Seen on all 3 above (twice on C682419). Undocumented in the OpenAPI. These 3
  will show as `HOLD_AUTO` with `automation_type` on every sync until TMS changes or TestRail sets a type.
- **Decided 2026-10-28 (QA lead: "A" — leave as is):** the 3 cases' Automation type difference is recorded in
  `build/tms/accepted-differences.csv`; `tms_sync.py` reports them as `ACCEPTED` (per field only — any other change
  on them is still caught). No change list sent to Vlad for this suite (QA lead: *"No need to send list for this."*).

## 15 · 2026-11-04 — Whole Founder Mode (20434) synced TestRail → TMS (QA lead: "All the test cases appearing under founder mode should be synced to TMS")

- **11 folders created in TMS** (TMS 10000002–10000012): the new **Technician Toggle** suite + 8 sub-folders,
  *Part Lifecycle > Setup needed before testing*, *Parts Lifecycle – not runnable by a manual tester*. In the section map.
- **450 updates** (440 + 10 in a second pass), **70 of them folder moves**; **456 cases created** (453 + 3), each read back
  identical; numbers in `tr-tms-case-map.csv`.
- **Result: 1,961 SAME, 0 folder gaps.** Open: **C682441** (Automated in both, steps differ — held, Rules 65/71) and
  **C154719** (What/Why > S3 What Reaches QuickBooks — deleted from TestRail during the run: 400 by number, no title match).
- **🛑 TestRail was being edited WHILE the sync ran** (10 edits + 3 new cases at 04:16–04:21 UTC, our TestRail user,
  likely another session). **A sync is a snapshot: always finish with a fresh dry run and report what moved meanwhile.**
- **Closed the same day (QA lead: "1. Yes 2. Yes"):** C682441 (Automated) synced from TestRail; **C154719 deleted in TMS**
  (no results in any run, incl. run 10). Two later TestRail edits (04:33 UTC) also synced. **Final: 1,962 SAME, nothing open.**
- **🛑 TMS DESTROYS ANGLE-BRACKET PLACEHOLDERS — AND EVERYTHING AFTER THEM.** TestRail's step text
  `"Removed: VIN: <seeded VIN>"` reached TMS as `"Removed: VIN:"` with the rest of the field gone (C682441, 510 → 411
  chars), while the API answered 200. Same rule the repo already applies to TestRail imports
  (`check_angle_brackets.py`: write `[placeholder]`, not `<placeholder>`). **Fix in `tms_sync.py`:** placeholders are
  sent entity-escaped (`&lt;seeded VIN&gt;`), so TMS shows the exact TestRail text; and `norm()` now KEEPS placeholders
  when comparing, because the old tag-stripping compare hid the loss. Founder Mode scan: 2 affected (C682441, C855990
  → TMS C10000204), both repaired and read back. Evidence: `build/tms/sync-2026-11-04/angle-bracket-scan-20434.json`.
- **Sync writes can look like "conflicts":** C855990's only TMS version was written by this sync at 04:19 (the op log
  proves it), so its "edited in TMS after TestRail" flag was our own write, not a person's. Check the op log before
  treating a CONFLICT as a human edit.
- **Out of scope, reported only:** WO Board and Tech View (13204) re-check on 2026-11-04 shows drift since 28 Oct —
  48 updates, 14 Automated, 5 TestRail-only, 2 accepted. Not synced (not part of the request).

## 16 · 2026-11-04 — WO Board and Tech View resynced; resync scheduled

- QA lead "Yes": **48 updated, 5 TestRail-only created** (read back OK). Re-check: **332 SAME, 2 ACCEPTED, 14 HOLD_AUTO**
  (all Automated in both systems; only text differs; edited in TestRail 28 Oct – 2 Nov) — waiting on the QA lead.
- One of the 3 accepted cases (C682419) now also differs in title/text, so it shows as HOLD_AUTO; its Automation-type
  acceptance still stands.
- **Resync of Founder Mode + WO Board scheduled for 2026-11-04 08:25 UTC** (QA lead: cases are being updated again;
  start the resync in 3 hours). Trigger `trig_017XRd8E8v8n7JoUJEnw1JCp` (a one-off message to this session).
- **Scheduled resync ran 2026-11-04 08:25 UTC.** Founder Mode: 11 updated + 6 created (read back OK) → **1,968 SAME, nothing
  open**. WO Board and Tech View: no TestRail changes since 05:23 → 332 SAME, 2 ACCEPTED, **14 Automated still held**.

## 17 · 2026-11-04 (later) — WO Board closed; milestone 5 and Maintenance Reminder

- **WO Board and Tech View:** 14 Automated cases synced on the QA lead's "Yes do for all" → **345 SAME + 3 ACCEPTED, nothing open.**
- **TestRail milestone 5 changed:** TestRail **deleted runs 547, 549, 551, 553**; it now holds **552** Maintenance reminder
  (assigned Bilal), **555** Technician Toggle, **556** Part Lifecycle, **557** A/R and A/P (all three assigned Mudassir).
  TestRail 557 has the same 356 cases as **TMS run 7** (it is the old 549 mirror); 552 = **TMS run 4** (same 299 cases).
  TMS runs **6, 8, 10** (Splitting Sales Reps, Credit Terms, What/Why) no longer have a TestRail counterpart → QA lead asked.
- **Maintenance Reminder (TestRail 19397, incl. Chunk 2 = 26635):** dry run 222 SAME, **77 CONFLICT** — edited in TMS after
  TestRail by **Nebojsa Glavinic (74) and Vladimir Tomovic (3)**, 14 Oct → 4 Nov 07:03 UTC, up to 8 versions; 64 of them
  are "Pending" automation in TMS vs "Not Automated" in TestRail. **Not overwritten** — QA lead asked which side wins.
- **Results protection tool:** `build/testing-tools/tms_results_snapshot.py` (snap before / snap after / compare; exit 1 on
  any changed or lost result, status, comment, assignee or run total).
- **`tms_client.py` retries dropped connections for READS only** (proxy reset seen 2026-11-04); writes are never retried
  after a dropped connection, because they may already have landed.
- **Milestone 5 synced (Action in TMS):** TestRail 555 → **TMS run 16** (203 cases), TestRail 556 → **TMS run 17** (580),
  both in milestone 5, **unassigned until Mudassir's TMS account is real**. **TMS run 4 + its 299 cases assigned to Bilal**
  (as TestRail 552). Run map now: 552↔4 · 555↔16 · 556↔17 · 557↔7.
- **Results proof:** snapshot before/after over 3,289 run items in 11 runs: the ONLY change is the 299 intended assignee
  changes on run 4; **281 results, every status, comment and run total unchanged**.
- **QA lead decisions (2026-11-04): "1. C 2. B".**
  - **Maintenance Reminder — the 77 TMS-edited cases are LEFT AS THEY ARE** (option C). Future syncs will keep showing them
    as CONFLICT; report them as *"left as is per the QA lead, 2026-11-04"* and **never overwrite** them. A case among the 77
    that changes in TestRail AFTER 2026-11-04 is a new question, not covered by this decision.
  - **TMS runs 6, 8, 10 removed from milestone 5** (option B) — `milestone_id` → null, run totals unchanged, runs kept.
    **TMS milestone 5 now = TestRail milestone 5:** 4↔552 · 7↔557 · 16↔555 · 17↔556.
  - **Waiting on Mudassir's TMS sign-in + admin merge:** assign TMS runs **7, 16, 17** and their cases to Mudassir (as in
    TestRail). Run 10 no longer needs assigning — its TestRail run (553) was deleted and it left the milestone.

## 18 · 2026-11-04 (evening) — Technician Toggle; run assignments; a mistake of mine, fixed

- **QA lead: "All of the runs should be assigned to Mudassir and the maintenance reminder should be assigned to Nebojsa"** (TMS).
  **TMS run 4 + its 299 cases → Nebojsa Glavinic (TMS user 3)**; results/statuses/totals verified unchanged.
  Runs **7, 16, 17 → Mudassir** wait: still a placeholder (user 6). **Nebojsa is a TMS admin** — can do the placeholder merge.
- **🛑 MY MISTAKE (fixed the same minute):** `tms_sync.py` looked up the ROOT folder in TMS by its TestRail number, so a root
  that had been CREATED in TMS (Technician Toggle = TMS 10000002) looked missing, and the resync job created **10 duplicate
  empty folders (TMS 10000013–10000022)**. No case was created or changed. All 10 verified empty, deleted (404), their 10
  rows removed from `tr-tms-section-map.csv`, and `plan()` now uses `tsec(section)` for the TMS subtree.
- **Technician Toggle (113017):** 220 updated → 220 SAME; new folder *Setup needed before testing* (TestRail 115075 → TMS 10000023,
  parent 10000002). TMS run 16 totals unchanged.
- **15 cases TestRail MOVED out of Technician Toggle** (2026-11-04 13:03 UTC) into a new sibling folder *Founder Mode (September 2026)
  > Technician Toggle – not runnable by a manual tester* (TestRail 115074) — they are NOT extras; a folder-scoped sync shows a
  moved-out case as TMS_EXTRA. **Before calling anything an extra, look it up in all of TestRail by number and title.**
- **Resolved:** Founder Mode resync created TMS folder **10000024** (= TestRail 115074 *Technician Toggle – not runnable by a
  manual tester*) and **moved + updated the 15** into it (20 updates in all). **Founder Mode: 1,968 SAME, 0 folder gaps.**
  TMS run 16 totals unchanged.

## 19 · 2026-11-04 (late) — run progress copied TestRail → TMS; run 552 to Nebojsa

- **QA lead: "the progress of the Test run excluding the test runs of nebojsa, should be recorded in TMS test run too".**
  Tool: `build/testing-tools/tr_results_to_tms.py` (dry run default; ledger `build/tms/results-copied-tr-to-tms.csv`,
  so a result is never copied twice; skips status-less/Untested TestRail entries; oldest first; comment names the
  TestRail tester + time). **TestRail 556 → TMS run 17: 491 results copied; all 580 statuses equal** (461 P · 19 F ·
  11 B · 89 U). 555 had only 5 status-less records; 557 none; 552 (Nebojsa's) excluded by instruction.
- **Run membership:** TestRail removed 11 of the moved "not runnable" Technician Toggle cases from run 555, so they were
  removed from **TMS run 16** too (no results) → **all four milestone 5 runs now hold exactly the same cases as TestRail.**
- **QA lead "Yes" — TestRail run 552 → Nebojsa:** the RUN's assignee was changed (TestRail user 2). Reassigning its 299
  TESTS was **blocked by the session's permission guard**: TestRail's API can only reassign a test by adding an
  assignment-only result entry to its history (299 entries). Asked the QA lead.
- **TestRail run 552 "Maintenance reminder (Chunk1 and 2)" — tests to Nebojsa (QA lead, 2026-11-04):** checked before writing:
  **all 299 tests were already assigned to Nebojsa (TestRail user 2)** — changing the RUN's assignee with `update_run`
  evidently reassigned its tests too. **No write was needed or made**; all statuses unchanged.
- FYI recorded: TestRail run 552 shows 38 P · 34 F · 2 B · 225 U, while **TMS run 4 "Mantenence Reminders"** shows
  237 P · 1 B · 61 U (Nebojsa is testing in TMS). TMS → TestRail results are copied **only when the QA lead asks**.
- **QA lead (2026-11-04): "Mudassir is testing in testrail so everything mudassir is testing in testrail should go to TMS"**
  → copy TestRail results of Mudassir's runs (555 Technician Toggle, 556 Part Lifecycle, 557 A/R and A/P) into TMS runs
  16 / 17 / 7 with `tr_results_to_tms.py` (ledger-protected). Checked the same day: nothing new since the 491 already copied.
- **TMS run 7 "A/R and A/P Report Sorting, Export and Location Filter - Execution" unassigned from Bilal** (QA lead: it
  will later go to Mudassir); totals unchanged. TMS runs 6 and 8 (outside milestone 5) are still assigned to Bilal.
- **QA lead (2026-11-04): "1. (a) 2. yes".** Mudassir's TestRail → TMS result copies run **only when he asks** (no schedule).
  **TMS runs 6 "Splitting Sales Representatives - Execution" and 8 "Credit terms - Execution" unassigned from Bilal**;
  no TMS run is assigned to Bilal now. Mudassir may sign in within the hour; on the QA lead's word, assign TMS runs 7, 16, 17.
- **Mudassir signed in (QA lead, 2026-11-04).** TMS **converted the placeholder itself** — user 6 is now active,
  `is_placeholder: false` — so **no admin merge was needed** (fact: first Google sign-in by an imported person upgrades
  their placeholder in place). **TMS runs 7 "A/R and A/P Report Sorting, Export and Location Filter - Execution",
  16 "Technician Toggle - Execution", 17 "Part Lifecycle - Execution" + all their cases (356 / 192 / 580) → Mudassir**;
  every status, result and total verified unchanged. **TMS milestone 5 now matches TestRail milestone 5 in runs, cases
  and assignees.**

## 20 · 2026-11-10 — Bill To (TestRail 132467) synced into TMS under Founder Mode

- **Created in TMS:** folder **10000025 "Bill To"** under **20434 Founder Mode (September 2026)**, 26 sub-folders, **334 cases**
  (each read back identical). Three resumable restarts: TestRail read timeout and a 504 — `TestRail.get` now retries reads
  on timeouts, dropped connections and 429/5xx.
- **Proof nothing else changed** (before/after photo, `/tmp/tms/billto-before.json`): **all 7,905 existing cases unchanged**
  (version, folder, last-updated); **all 21 runs unchanged** except TMS run 17 "Part Lifecycle - Execution", where
  **Mudassir recorded 22 results in TMS during the sync** (08:00 UTC hour) — his testing, not a sync write. **No Bill To case
  is in any nightly run.** My writes: 27 folder creations + 334 case creations, nothing else.
- **Risk reported:** nightly runs are created by **Vladimir Tomovic** ~22:10 UTC with "include all cases" — the next one will
  include Bill To unless his process excludes it. Not ours to change without the QA lead's go-ahead (Rule 115 point 8).
- **QA lead decision (2026-11-10): "c" — leave the nightly runs as they are.** No session removes synced cases from Vlad's
  nightly runs or asks Vlad to change them on its own. A nightly run that picks up synced cases through its own
  "include all cases" setting is NOT a breach of Rule 115 point 8 (we added nothing) — report it only if asked.

## 21 · 2026-11-10 — TestRail case PICTURES are not in TMS, and TMS cannot hold them today

- **The gap (QA lead):** TestRail cases carry their pictures as **case attachments** (e.g. Bill To C1062496:
  `bt-p1-01-before-new-customer.png`, `bt-p1-02-after-bill-invoices-to-empty.png`, each listed twice), and the steps say
  *"Open the attached pictures … at 100% zoom"*. ~1,185 Founder Mode cases mention attached pictures; 112 of the first 200
  checked have attachments. **The sync copied text only — attachments were never read.**
- **What TMS supports (read from its API doc AND its website code, 2026-11-10):** **no case attachments** — files can only be
  attached to RESULTS (`POST /results/{id}/attachments`), which is off-limits (QA lead: test run results must never be affected).
  The case page renders case HTML (`SanitizedHtml`, innerHTML) and the editor keeps `<img>`, and the CSP allows `img-src 'self' data: blob:`, BUT:
  - **the server strips `data:` image sources** (1×1 probe: `<img>` kept, `src` removed);
  - a full-size embedded picture (~150 KB) was **refused 422**.
  Probe on TMS C10000890 (= TestRail C1062496): two edits, **fully reverted** (preconditions byte-identical, now version 3);
  the case is in **no run**, so no result could be touched.
- **⇒ Not fixable from the API today without touching results.** Needs either a TMS change (case attachments, or allowing
  a picture source) by whoever owns TMS, or an interim link to the TestRail attachment. QA lead asked.
- **QA lead (2026-11-10): "add the screenshots/pictures to all the test cases in founder mode who do not have a result
  recorded against them."** TMS cannot show the pictures themselves, so each TestRail attachment was added as a **link**
  in a block at the end of the TMS case's **preconditions** (heading *"Attached pictures (stored in TestRail — sign in to
  TestRail to open them)"*). Expected results untouched. Tool: `build/testing-tools/tms_picture_links.py`.
  - Founder Mode cases with TestRail pictures: **1,182** → **764 updated** (each read back), **417 skipped (a result is recorded
    against them in a TMS run)**, 1 already done (pilot C10000890).
  - **Results:** the before/after check flagged 6 run items + run totals — all **Mudassir's own results in TMS run 16
    "Technician Toggle - Execution" (10:36–10:53 UTC)**, on cases I did not edit; my edits ran 11:00–11:02 and were case
    edits only. **No case I edited has any result in any run.**
  - **`tms_sync.py` ignores and preserves the block** (`PICTURES_HEAD` / `split_pictures`), so later syncs keep the links.
  - Duplicate TestRail attachment entries (each picture listed twice) are de-duplicated by attachment id.
- **QA lead (2026-11-10): "No"** — the 417 Founder Mode cases WITH results get no picture links.

## 22 · 2026-11-12 — TestRail run 557 results → TMS run 7 (never overwrite)

- **QA lead: post the TestRail run 557 "A/R and A/P Report Sorting, Export and Location Filter - Execution" results that
  are not in TMS run 7, "make sure that you do not overwrite anything or any result."**
  `tr_results_to_tms.py` gained **`--only-untested`**: a TMS run item that already has ANY result is never touched.
- **Done:** 114 results posted for **97 cases that had no result in TMS run 7**. **All 256 entries that already had a result
  are unchanged** (before/after photo of every run item). Run 7 now: 340 passed · 13 blocked · 3 untested of 356.
- **Left alone, for the QA lead:** 6 cases where TMS says **Blocked** (Mudassir, in TMS, 11 Nov) but TestRail's latest says
  **Passed** — C715287, C715343, C715383, C715384, C715385, C715449.
- **Not possible yet:** TestRail run 557 now has **470 tests**; **117 of them are cases that do not exist in TMS** (92 in
  *… > Regression Tests*, 17 in *… > Setup needed before testing*, 8 elsewhere) — their results (111 P · 4 B · 2 F) need the
  cases synced into TMS and added to TMS run 7 first. QA lead asked.
- **Bill To (2026-11-12):** already in TMS (synced 10 Nov). Dry run: 318 SAME; TestRail had created *Bill To > Waiting on
  Chris Ward's answers* (TestRail 133626 → **TMS 10000052**) and moved **16 cases** into it — mirrored in TMS (folder + 16 moves).
  Case text incl. picture links unchanged; their 32 run entries (no results) unchanged. Now **334/334 SAME**.
  QA lead (same day): *"If Bill to folder and its test cases are already there in TMS then no need to sync them to TMS again"*
  — it arrived after the moves were applied; no full re-sync was done (only the new folder + moves).
- **QA lead (2026-11-12): "Push the results from Testrail to TMS for A/R and A/P".** Done, never overwriting:
  A/R and A/P cases synced (**355 updated**, **117 created**, picture links kept on all 310 that had them); the 117 added to
  **TMS run 7** (adding only, = TestRail run 557 membership); **232 results posted** to entries with no result; **all 353 entries
  that already had a result unchanged**. TMS run 7: 454 P · 14 B · 2 F · 3 U of 473.
- **Checker bug fixed:** `apply()` read-back compared TestRail text against TMS text with the picture-links list on one side
  only → 310 false "MISMATCH preconditions". Re-checked: 0 real differences, 0 lists lost.
- **Held for the QA lead:** 5 TMS Blocked vs TestRail Passed (C715384, C715385, C715449, C715468, TMS C10000003 = TestRail
  C797943); TMS-only case **C715478** (deleted in TestRail, in run 7, no result); **C715277, C715279** are in TMS run 7 with
  TMS results but were removed from TestRail run 557 (cases still exist).
- **QA lead (2026-11-12): "The test cases which have been taken out of the test run on testrail needs to be taken out of TMS
  test run too and update the results in those test cases too for A/R and A/P Report".** Done in TMS run 7:
  - **Removed** C715277, C715279, C715478 (not in TestRail run 557), and then **C10001009, C10001010, C10001011, C10001059**,
    which TestRail took out of run 557 *during* this work (470 → 466). Cases kept; only their run entries removed (with
    `confirm: true`, as some had TMS results).
  - **Results aligned to TestRail's latest** for C715384, C715385, C715449, C715468, C10000003 (Blocked → Passed; old result
    kept in history; each comment names the TestRail tester and time).
  - **Proof:** no other run 7 entry changed. **TMS run 7 now = TestRail run 557: same 466 cases, same status on every one**
    (459 P · 3 B · 2 F · 2 U).
  - Still open: TMS-only case **C715478** (deleted in TestRail) — keep / edit / delete.

## 23 · 2026-11-12 — Internal Work order synced; new milestone with Bill To + Internal Work Orders runs

- **QA lead: "All the test cases need to be synchronized to TMS in its OWN folder"** (TestRail 136701). Created **TMS folder
  10000058 *Founder Mode (September 2026) > Internal Work order (11/12/2026)***, 22 sub-folders, **641 cases** (all read back).
  Proof: all **8,356 existing cases unchanged**, **no run changed**, nothing added to any run.
- **QA lead: new milestone named after the runs, saying more runs will be added, holding the Bill To and Internal Work Order
  runs.** Created **TMS milestone 10000000 "Bill To | Internal Work Orders - More Test Runs To Be Added (Nov 2026)"**
  (TMS-created milestones are numbered from 10,000,000 too). Runs copy TestRail's (which are in NO TestRail milestone):
  - TestRail run 558 "Bill To - Execution" → **TMS run 27 "Bill To - Execution"** — 286 cases, run + cases → Mudassir.
  - TestRail run 559 "Internal Work Orders - Execution" → **TMS run 28 "Internal Work Orders - Execution"** — 596 cases → Mudassir.
  No existing run changed. `external_key` = `testrail-run-558` / `-559`.

## 24 · 2026-11-12 — Pictures INSIDE TMS cases (new TMS feature), TestRail milestone 6, C715478

- **TMS now supports case pictures:** `POST /projects/{id}/case-images` (multipart `file`, PNG/JPEG/GIF/WebP ≤ 10 MB) returns an
  Attachment (`owner_type: case_content`); reference it in case text as `<img src="/api/v1/attachments/{id}">`. API snapshot:
  `build/tms/tms-openapi-2026-11-12.json` (also new: `GET /runs/{id}/export/pdf`).
- **Internal Work order (11/12/2026):** **398 cases now show their TestRail pictures inside TMS** (1,072 pictures; TestRail lists
  each twice — de-duplicated). Block appended to preconditions: `<p><strong>Attached pictures</strong></p>…`; expected untouched;
  no results involved. Tool `build/testing-tools/tms_case_images.py` (map `build/tms/case-images-map.csv`; retries TestRail 429).
  `tms_sync.py` PICTURES_HEAD widened to `<p><strong>Attached pictures` so syncs keep both the old link lists and embedded pictures.
- **🛑 TMS RUNS PIN CASE VERSIONS (by design):** run screen text *"Each case is pinned to its current version; later edits to the
  case don't change this run."* TMS run 28 "Internal Work Orders - Execution" shows version 1 (no pictures) for 384 of 596 cases.
  Removing + re-adding entries does NOT re-pin (TMS restores the same entry). No API/UI refresh exists. A NEW run pins the latest.
- **TestRail milestone 6 "Bill To | Internal Work Orders - More Test Runs To Be Added (Nov 2026)"** created; TestRail runs 558, 559
  moved into it (tests, statuses, assignees unchanged). QA lead "1. Yes".
- **C715478 deleted in TMS** (QA lead: "DO what makes sense") — deleted in TestRail, no result in any TMS run, not Automated; restorable.

## 25 · 2026-11-13 — Internal Work order update; run 28 to Ahtasham; then network blocked

- **QA lead: update Internal Work order from TestRail if needed.** Dry run: 635 UPDATE (mostly expected results), 7 new in
  TestRail, 1 TMS-only. **Applied: 635 updated (picture blocks preserved by tms_sync), 7 created.** Final re-check showed
  **7 TMS_EXTRA** — not yet investigated (likely the 7 new cases or cases TestRail moved; e.g. TMS C10001543 = TestRail
  C1112299 is now in TestRail folder "Test Cases" with a changed title, outside Internal Work order).
- **TMS run 28 "Internal Work Orders - Execution": owner → Ahtasham Amjad (TMS user 7) and all 596 cases → Ahtasham**
  (QA lead); statuses unchanged, 0 results.
- **QA lead: the run must include the updated cases and the pictures** → plan: new run "Internal Work Orders - Execution" in
  milestone 10000000 (latest versions + pictures, TestRail run 559 membership, Ahtasham), then remove old run 28 from the
  milestone and close it (0 results). **NOT DONE YET.**
- **🛑 BLOCKED 2026-11-13 ~10:15 UTC:** the session's network gateway now refuses `tms.shopview.com` and `shopview.testrail.io`
  (`gateway answered 403 to CONNECT (policy denial or other refusal)`), so pictures for the 7 new cases, the TMS_EXTRA check
  and the new run are pending. Not a key problem.

## 26 · 2026-11-13 — "Exact quotes from the source (for reproducibility)" removed from TMS cases (TMS only)

- **QA lead (verbatim):** *"All the test cases which you have updated in TMS since last 15 days … Keep the screenshots attached …
  But remove this line "Exact quotes from the source (for reproducibility)" And everything below that line. … start from the
  Internal Work orders. … do not change anything in testrail … editing those test cases should not change the test run results."*
- The section sits at the end of the **expected result**; the pictures sit in the **preconditions** — unaffected.
- **Internal Work order: 648/648 cut**; title/preconditions/steps verified unchanged; **1,237 run entries photographed before
  and after — 0 changed** (0 had results).
- **Rest:** 1,702 other cases updated since 2026-10-29 carry the section; **1,669 were updated by our key in that window → cut
  (running)**; 33 had no edit by us in the window → left alone, listed for the QA lead.
- **`tms_sync.py` now cuts the section from TestRail's expected result** (`QUOTES_HEAD` / `cut_quotes`) for both the comparison
  and the update body, so syncs never put it back. TestRail keeps it (nothing written to TestRail).
- **Rule note:** Rule 113 makes the expected result the source's verbatim quote. TestRail keeps those quotes unchanged; this
  removal is TMS-only, on the QA lead's explicit order of 2026-11-13.
- **Rest done:** 1,657 cut + 12 already clean = all 1,669 of ours. **20,139 run entries photographed (1,312 with results) —
  0 changed.** 33 cases not edited by our key in the window were left alone (`quotes-section-left-alone-33.json`).

## 27 · 2026-11-13 — TMS run 26 "A/R and A/P Report Sorting - Staging Smoke" scores from TestRail

- TMS run 26 was created in TMS by Mudassir (12 Nov) — 78 cases from TMS run 7, staging smoke; its TestRail source is
  **TestRail run 557** (all 78 cases). No TestRail "smoke" run exists.
- **Bug fixed in `tr_results_to_tms.py`:** the ledger was keyed by TestRail result id only, so results copied to run 7 were
  skipped as "already copied" for run 26. Now keyed by **(TestRail result, TMS run)**.
- Posted (never overwrite): **run 26: 6 results / 3 untested cases** → 71 P · 7 B · 0 U; 75 existing results unchanged.
  **run 7: 10 results / 2 untested cases** → 459 P · 3 B · 4 F · 0 U; 464 existing unchanged.
- Held: in run 26, **7 cases TMS Blocked vs TestRail Passed**: C10000961, C715300, C715304, C10000960, C10000995, C10001006, C10000984.
- `tms_client.py`: reads now also retry on timeouts.

## 28 · 2026-11-13 — New TMS run 30 "Internal Work Orders - Execution" replaces run 28

- 7 new Internal Work order cases got their pictures (21) → 402 cases show TMS pictures.
- **TMS run 30 "Internal Work Orders - Execution"** created in milestone 10000000: **615 cases = TestRail run 559** (it grew
  from 596), **all at the latest version** (pictures shown, quotes section gone — checked on C10001077), **owner + all cases →
  Ahtasham Amjad**. `external_key` `testrail-run-559-v2` (the old key would have returned run 28).
- **Old TMS run 28** (0 results) removed from the milestone and **closed**. Milestone 10000000 now: run 30 + run 27 "Bill To - Execution".
- Reminder: TMS run 27 "Bill To - Execution" also pins versions from its creation (12 Nov) — it predates today's quotes removal.

## 29 · 2026-11-13 — Duplicate "Expected Result" heading removed (TMS only)

- QA lead: *"expected results is appearing twice, please make it to appear once only in TMS, do not change anything in testrail"*.
  TMS labels the field "Expected result"; the text began with `<p><strong>Expected Result</strong></p>`. Removed from the text.
- **Internal Work order: 648/648. Rest of our recently-updated cases: 1,605 + 64 that did not start with the heading = 1,669.**
  Title, preconditions (pictures), steps verified unchanged. **21,991 run entries photographed (1,317 with results) — 0 changed.**
- `tms_sync.py` `cut_quotes()` now also drops that leading heading from TestRail's expected result, so syncs never restore it.
- The preconditions text likewise begins with its own "Preconditions" heading under TMS's "Preconditions" label — asked, not changed.

## 30 · 2026-11-14 — Bill To pictures, duplicate Preconditions heading, run rebuilds (in progress)

- QA lead answers: remove the doubled **"Preconditions"** heading (cases AND runs) — YES; rebuild TMS run 30 (Ahtasham) and
  TMS run 27 (Mudassir) — YES; **TMS run 26: Mudassir's 7 Blocked results stay** (*"If mudassir blocked them then leave them as it is"*).
- `tms_sync.py`: `cut_precond_head()` drops the leading `<p><strong>Preconditions</strong></p>` from TestRail's text on compare and
  update (the pictures block stays ignored and preserved).
- **Bill To pictures:** 203 cases (409 pictures) — TestRail links replaced by embedded TMS pictures. **28 Bill To cases with
  pictures are not in TMS** (new in TestRail since the 10 Nov sync) — reported, not synced.
- **Done:** Bill To pictures 203/203. **Preconditions heading removed:** Internal Work order 628 (+20 already clean), rest 1,607
  (+62 already clean). **24,308 run entries photographed (1,349 with results) — 0 changed.**
- QA lead: *"Sync the missing ~28 bill to cases too"* → Bill To sync + pictures + run rebuilds running.
- **Bill To synced:** 39 TestRail-only cases created (more than ~28 — TestRail kept growing), 35 got pictures (55). 31 cases held
  as CONFLICT were proven to have only MY later TMS edits (every later version matched a logged write within 5 s) → TestRail's
  newer text applied, pictures kept. **Bill To: 372/372 SAME**; 1 TMS-only case C10000761 open.
- **Runs rebuilt (no results lost — each old run had 0):** **TMS run 34 "Bill To - Execution"** (322 = TestRail run 558, Mudassir)
  and **TMS run 33 "Internal Work Orders - Execution"** (615 = TestRail run 559, Ahtasham), both all-latest, no doubled headings,
  no quotes section, pictures shown. Old runs 27, 30 and 32 closed and out of milestone 10000000.
- **Lesson:** a CONFLICT can be our own formatting/picture edit — prove it from the op logs before resolving.
- **QA lead: "If that has been deleted from testrail then delete from TMS too" / "leave them as they are".** C10000761 (= TestRail
  C1062367) is gone from TestRail (400, no title match), no results → **deleted in TMS (restorable)**. Runs with results (e.g.
  7, 16, 17, 26) are NOT rebuilt — they keep the older case versions by decision.

## 31 · 2026-11-16 — Tiered Pricing + Founder Mode resync; results protected; Vladimir's TMS edits found

- QA lead order (16 Nov): sync Tiered Pricing and Founder Mode > What/Why, Splitting-Sales-Representatives, Part Sales,
  Credit Terms, Part Lifecycle (+ not runnable), Technician Toggle (+ not runnable), Bill To, Internal Work order; *"no resync
  should destroy the test results ... not over write the existing results of those results were added by someone else"*;
  changed cases must also change in the test run — *"ALways do this"*.
- `tr_results_to_tms.py --protect-others`: writes only to entries with no result or whose current result is our own TestRail copy.
- **Done:** Tiered Pricing 818 created (818/818 SAME); Internal Work order 54 created; 432 held cases proven only-mine updated;
  pictures 780 + 58 cases. **TMS run 36 "Bill To - Execution"** (322, Mudassir) and **TMS run 38 "Internal Work Orders -
  Execution"** (663, Ahtasham) in milestone 10000000, all latest versions; old TMS runs 33, 34, 37 closed (0 results each).
- **Results:** TMS runs 16 and 17: 772 entries with results before and after, **0 changed** (305 are people's). Nothing new to copy
  (TestRail runs 555/558/559 have no statuses yet; 556's 43 are left alone because TMS already holds a person's result).
- **Vladimir Tomovic (TMS user 2) edited Internal Work order cases by hand in TMS from 16 Nov 08:31 UTC:** 270 of the 275
  CONFLICTs and 65 of the 69 TMS-only cases (those 69 are gone from TestRail). Example: adds "If no such organization is
  available, mark the test Blocked." and removes an expected line. **Left alone — QA lead to decide.**
- **Our mistake, fixed:** the only-mine list was built before Vladimir's edit, so at 08:54 it overwrote his expected result and
  title on **C10001543**. Restored from his version 6 (read back OK); run 37 rebuilt as run 38 so the run shows it. 5 other cases
  got pictures after his edit — his text kept exactly. **Lesson: re-prove "only mine" immediately before each write.**
- Still not SAME: Part Sales 39, Part Lifecycle 190, Technician Toggle 98 Automated (held); Part Lifecycle 3 and Technician
  Toggle 2 CONFLICT; C10001543 sits in a different folder than TestRail (move not made — may be Vladimir's).

## 32 · 2026-11-16 (pm) — QA lead's answers applied; Tiered Pricing resync

- **Tiered Pricing (TestRail 138770):** 49 updated, 9 created (+20 pictures) → **802 SAME**. **25 "Design:" cases deleted from
  TestRail** (TMS C10001782–C10001982, no person edits, in no run) → asked. TestRail still being edited (58 edits in the hour to
  13:34 UTC) → TMS run for **TestRail run 560 "Tiered Pricing - Execution"** (787 tests, Mudassir, no milestone) waits.
- **Rule applied (SYNC-POLICY "A person's edit in TMS wins"):** Internal Work order 276 TMS_KEPT (Vladimir), 65 TMS-only kept
  (`kept-tms-only.csv`); Part Lifecycle 4 + Technician Toggle 5 TMS_KEPT (Nemanja Djuric, 12 Nov); Part Sales 6 (Vladimir, Oct).
- **Vladimir deleted C10001288** (TestRail C1112044) in TMS at 10:29 UTC → not re-created.
- **C10001543 moved** to TestRail's folder (QA lead "Yes"); text unchanged, TMS run 38 entry still latest.
- **Part Sales: 33 Automated cases updated from TestRail (expected text only; automation flag stays Automated).** Their 594
  entries in Vlad's nightly runs (561 with results): **0 changed**. → tell Vlad. Part Lifecycle 189 / Technician Toggle 95
  Automated differ only in automation flags → held.
- 4 Internal Work order TMS-only cases not edited by Vladimir: C10001248, C10001397, C10001648, C10001652 → asked.
- **QA lead 16 Nov: "Yes IF the other session deleted it in testrail" / "Delete".** The 25 Tiered "Design:" cases are all named
  in the Tiered session's commit `393523bc` (deleted in TestRail 13:36 UTC, PO ruled the design's version out) → **25 deleted
  in TMS** (soft, restorable; no person edits, no results). Tiered Pricing now **802/802 SAME**.
- Internal Work order: **C10001248, C10001397, C10001648 deleted in TMS** (restorable). They remain listed in Vlad's nightly TMS
  runs 29 and 31 (no results there). **C10001652 NOT deleted** — Vladimir edited it at 10:28 UTC → kept (`kept-tms-only.csv`).
- **15:1x UTC — TMS run 39 "Tiered Pricing - Execution" created** = TestRail run 560 (787 cases, all latest versions, run and
  every case assigned to Mudassir, no milestone as in TestRail, external_key testrail-run-560). TestRail Tiered cases had no
  edits for 96 min (last 13:34 UTC); final dry run 802/802 SAME, pictures complete (764). TestRail run 560 has no statuses
  yet (25 assignment-only entries) → nothing to copy. Not added to any nightly run.

## 33 · 2026-12-01 — Who else changed the Bill To cases in TMS (read only)

- Folder **Founder Mode (September 2026) > Bill To** (TMS 10000025, 24 folders): **231 live cases** — 206 created by us
  (Bilal), **25 created by Vladimir Tomovic** (C10005171–C10005195, 27 Nov). **229 of 231 have a Vladimir version, all dated
  2026-11-27** (190 changed title + preconditions + steps + expected; 13 without the title; 1 title + preconditions + expected).
  Only 2 cases are untouched by anyone else. No other person appears.
- **Pictures:** 98 of his edited cases had embedded pictures (208) before his edit; **all 98 lost them** in his version.
- **Deleted in TMS:** 73 Bill To cases by Vladimir on 27 Nov (soft, restorable) + 1 by us on 14 Nov (C10000761, approved).
- Full list: `build/tms/billto-changed-by-others-2026-12-01.csv`. **TestRail could not be checked: it answers 503
  "TestRail Instance Locked"** (1 Dec). TMS key is now a network secret on this environment (no `/tmp` copy).
