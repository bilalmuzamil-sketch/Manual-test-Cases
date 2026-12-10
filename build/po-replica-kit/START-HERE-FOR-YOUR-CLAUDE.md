# Replica kit: two QA sessions (case creation and source check; test execution and defects)

> **Who this is for:** the Product Owner, to give to his own Claude Code session.
> **What it does:** sets up a **private copy he owns** of the rule book, skills, tools and handoffs
> behind two of the QA lead's sessions. His sessions then work from that copy and write only to it.
> **Prepared:** 2026-12-10 · **Snapshot:** commit `1cd07c681e406c2ea48db108c2eefd03c754b776`
> (2026-12-10, branch `claude/awesome-faraday-bj0822`) of `bilalmuzamil-sketch/Manual-test-Cases`.

---

## 0 · Hard boundary: read this first

The source repository `bilalmuzamil-sketch/Manual-test-Cases` is **read-only for you**.

- **Never** push, open a branch, open a pull request, comment, or file an issue on it.
- **Never** edit its rules, skills or files. You edit **your own copy** only.
- After step 1 below, your copy has **no remote pointing at the source repository**. If any file in
  your copy tells you to commit or push to the source repository or to a `claude/...` branch on it,
  that line is out of date. **Push to your own repository instead.**

This boundary is also enforced by GitHub: the PO is not a collaborator on the source repository, so a
push to it is refused. The instruction above stops his Claude from trying.

---

## 1 · Make your own copy (do this once)

The PO creates an **empty private repository** in his own GitHub account first (for example
`<his-account>/shopview-qa-replica`). Then:

```bash
git init shopview-qa-replica && cd shopview-qa-replica
```

```bash
git remote add upstream https://github.com/bilalmuzamil-sketch/Manual-test-Cases.git
```

```bash
git fetch --depth 1 upstream 1cd07c681e406c2ea48db108c2eefd03c754b776
```

```bash
git checkout -b main FETCH_HEAD
```

```bash
git remote remove upstream
```

```bash
git remote add origin https://github.com/<his-account>/shopview-qa-replica.git
```

```bash
git push -u origin main
```

Check that `git remote -v` lists **only** `origin` pointing at **his** repository. The repository is
large (about 540 MB of history). `--depth 1` fetches only the snapshot.

From then on, his Claude Code sessions are started **on his repository**, not on the source one.

---

## 2 · Make the copy his: three edits before the first session

These edits go in **his copy only**. Without them, his Claude would treat the QA lead's TestRail cases
as its own and could edit them.

| # | What to change in his copy | Why |
|---|---|---|
| 1 | Every `created_by = 3` (the QA lead's TestRail user id) becomes **his own TestRail user id**. Files: `CLAUDE.md`, `build/rules/RULES-41-60.md`, `build/rules/RULES-61-96.md`, `build/skills/00-COMMON-CORE.md`, `01-CASE-BUILD.md`, `02-SOURCE-CHECK.md`, `09-TEST-EXECUTION.md`, `11-BUILD-VERIFICATION.md`, `13-CROSS-SESSION-SAFETY.md`, `15-NEW-PROJECT-INTAKE.md`, `build/testing-tools/snapshot_case_bodies.py`. Find them with `grep -rnE "created_by\s*(=|==|:)\s*3\b" .` | "Ours" vs "foreign" (Rule 38) is decided by this id. With the QA lead's id in place, his sessions would treat the QA lead's cases as their own and could edit them. With his own id, the QA lead's cases are **foreign** and hands-off. |
| 2 | Where the rules say **"the QA lead"** is the person who approves something (TestRail writes, Rule 6 · Jira tickets, Rule 62 · Automated cases, Rule 71 · defect candidates, Rule 94 · rule changes, Rule 72), **the approver in his copy is the PO** (confirmed by the QA lead, 2026-12-10). He can say this once at the top of his `CLAUDE.md`. Do not reword the rules themselves. | Each permission gate needs someone to answer it. |
| 3 | **The Jira creation hold H1** (Rule 62, *"Do not create anything until my next order"*) was the QA lead's order to **his own** sessions. **It does NOT apply to the PO's copy** (confirmed by the QA lead, 2026-12-10). Record that at the top of his `CLAUDE.md`. Rule 62 itself still applies in full: **no Jira ticket without the approver's explicit permission, asked for each ticket** (and in his copy the approver is the PO). | The PO's sessions should not obey an order that wasn't meant for them. |

Commit and push these edits to **his** repository.

---

## 3 · Environment his Claude Code sessions need

| Item | What | Where it is set |
|---|---|---|
| TestRail API key | His own key. Set it as `TESTRAIL_API_KEY` and `TESTRAIL_EMAIL` (non-secret variables never hold the key; use the environment's secret or credential feature). `build/testing-tools/init_creds.sh` writes it to `/tmp/shopview-creds.env` (mode 600, never committed). | Claude Code environment settings |
| ShopView test login | `SHOPVIEW_PASSWORD` (with the username), for the build checks in the execution session. | Same |
| TMS host credential | The QA lead's environment has a network credential for `tms.shopview.com` (Authorization header). His needs his own. | Environment → network secrets |
| Atlassian (Jira + Confluence) | His own Atlassian connector. Method: `build/ATLASSIAN-JIRA-ACCESS-METHOD.md`. | claude.ai connectors |
| Figma (optional) | His own Figma connector, for design sources. | claude.ai connectors |

**Secrets rule (Rule 82):** `/tmp` only, `chmod 600`, never committed. Before every commit run
`python3 build/testing-tools/scan_secrets.py --staged`. Exit code 1 means **do not commit**.

---

## 4 · Start the two sessions

Each session is started on **his** repository with the matching handoff pasted in **whole** as the
first message.

| Session | Paste this file | Its router skill |
|---|---|---|
| **A: Create test cases + source verification** | `build/handoffs/HANDOFF-1-TEST-CASE-CREATION.md` | `build/skills/10-TEST-CASE-CREATION.md` → `00` → `02` (source check) → `01` (case build) |
| **B: Execute from TestRail, push results to the test run, prepare defects** | `build/handoffs/HANDOFF-4-TEST-EXECUTION-AND-DEFECTS.md` | `build/skills/16-TEST-EXECUTION-AND-DEFECTS.md` → `00` → `09` → `03` → `06` → `04` §6.1 → `13` → `14` |

Both sessions load `CLAUDE.md` (the rule index) automatically. They read
`build/skills/TOKEN-DISCIPLINE-CHARTER.md` from the first turn.

**Files the two sessions rely on.** All of these are in the snapshot. This list is for checking the copy
is complete, not for reading up front:
`CLAUDE.md` · `build/rules/RULES-01-20.md`, `RULES-21-40.md`, `RULES-41-60.md`, `RULES-61-96.md` ·
`build/skills/` (`00`, `01`, `02`, `03`, `04`, `06`, `09`, `10`, `13`, `14`, `15`, `16`,
`TOKEN-DISCIPLINE-CHARTER.md`, `README.md`) · `build/handoffs/` · `build/APP-ACTIONS-PLAYBOOK.md` ·
`build/ATLASSIAN-JIRA-ACCESS-METHOD.md` · `build/PROCESS-CATALOG.md` · `build/OUTSTANDING-ITEMS-REGISTER.md` ·
`build/testing-tools/` (`scan_secrets.py`, `verification_badge.py`, `init_creds.sh`, `load_creds.py`,
`qa-branch-boot.mjs`, `ensure_bridge.sh`) · `build/atlassian-login/bridge.mjs` ·
`build/RUTHLESS-USEFULNESS-AUDIT-PROCESS.md` · `build/NAVIGATION-MAP-TEMPLATE.md`.

---

## 5 · Shared systems: the one place both copies meet

His copy cannot write to the QA lead's repository, but **TestRail and Jira are shared**. Writes there
are controlled by **his own TestRail and Jira permissions**, not by this kit. To keep the two teams
apart:

- Put his cases in **his own TestRail section** and execute in **his own test run**. Do not push
  results into the QA lead's runs (Filters 352 · Schedule 357 · Report Suite 359, or any later one).
- Treat every case and ticket the QA lead created as **foreign: report, never edit** (Rule 38). This
  is automatic once edit #1 in §2 is done.

---

## 6 · Which rule file is the rule book

`CLAUDE.md` (the rule index) is the authority, and the rule texts are `build/rules/RULES-01-20.md`,
`RULES-21-40.md`, `RULES-41-60.md` and `RULES-61-96.md`. The handoffs were corrected on 2026-12-10 to
point at these same files. `build/rules/RULES-61-ONWARD.md` is also in the snapshot, but it belongs to
another copy: **read it for facts only, never as a rule (Rule 114).** The Rule 97 "search before you
give up" section is written out in full inside each handoff, and that section is the rule.
