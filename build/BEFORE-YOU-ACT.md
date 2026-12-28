# BEFORE YOU ACT — lessons already paid for (Rule 115)

**Scope: this session only** (the one working on `claude/keen-cerf-2by27q-tools`), by the QA lead's word,
2026-12-24. It is not an instruction to any other session.

Find the row for what you are about to do and follow it. Details: `build/LEARNINGS-LOG.md` (grep the id).
**Learned something new? Add it to the log AND here in the same pass, run
`python3 build/testing-tools/check_learnings.py`, commit, push.** A lesson not reachable from this card is lost.

| About to… | Do this first | Id |
|---|---|---|
| **Start, or wake in a new container** | The default clone is another branch. Work from `claude/keen-cerf-2by27q-tools`: `git fetch --depth=1 origin claude/keen-cerf-2by27q-tools`. `/tmp`, logins and installed libraries are gone. Run `check_learnings.py`. | L0052 |
| **File a defect** | (1) Read the LIVE spec for the exact behaviour. (2) Search Jira, all of the epic and its stories, for the same problem. (3) Spec says the build is right, or a ticket exists ⇒ do NOT file; show him the quote or the ticket. (4) Spec silent ⇒ file, quote the nearest rules, write "PO to confirm". | L0049 |
| **Create or edit any ticket** | Never without an annotated inline image. Story Defect under the owning STORY, Medium, linked "Relates". If a login is missing, get it before filing. | L0046 |
| **Get evidence for a ticket** | Ask at once for the cookie or his screenshots. Browser: `CHROME_BIN=/opt/pw-browsers/chromium`. If he wants an independent check, brief the reviewer without my opinion. | L0055 |
| **Commit anything here** | The repository is public: no drafts, specs or plans of unreleased features. | L0055 |
| **Make the image** | `build/testing-tools/make_evidence_image.py` (do not hand-write another one). Crop to the problem, wrap every line, leave out unrelated rows, open the finished PNG and look. | L0046 |
| **Capture a screen** | Retina: `QA_DSF=2` with `build/testing-tools/qa-branch-boot.mjs`. Never enlarge a small screenshot. | L0048 |
| **Put it in Jira** | Atlassian_MCP connector: `uploadAttachmentToJiraIssue` → run its curl at once (one link per file, 2 minutes) → `data.id` → `editJiraIssue` with `contentFormat: html` and a `figure` 1000 px wide, `align-start`. Never the wiki `!file!` form. Recordings embed the same way. | L0047 |
| **Sign in to Staging / QA** | One `sv_sso_session` opens all: `build/QUICKBOOKS-AND-SIGN-IN-GUIDE-2026-12-09.md`, then `build/testing-tools/signin_check.mjs`. Bridge first: `build/testing-tools/ensure_bridge.sh`. | L0048 |
| **Touch QuickBooks** | Same guide, §2–3: which company each location uses. Never disconnect, reconnect or export just to identify one. | L0052 |
| **Drive the Work Orders page** | Buttons `display_option_list` / `_tech_view` / `_board_view`; the List has no `tbody` rows; his chosen view is saved, so put it back. | L0051 |
| **Record a TestRail result** | Only with his go-ahead. A result cannot be edited: add a new one, then read it back. | L0050 |
| **Say "pushed"** | Compare `git ls-remote` with `git rev-parse HEAD`. Never force-push; never push to another session's branch. | L0052 |
| **Record an instruction he gives** | It binds this session only, unless he says it is for others. Never suggest or make a change that reaches his other sessions. | L0054 |
| **Report something missing or broken** | Prove the tool worked first; say what was not checked. | L0049 |
