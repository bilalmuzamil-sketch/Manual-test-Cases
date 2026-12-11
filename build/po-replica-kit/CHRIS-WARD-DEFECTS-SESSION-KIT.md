# Replica kit for Chris Ward: the "Create Defects from TestRail (Push Results to Test Run)" session

> **Who this is for:** Chris Ward (PO), to give to his own Claude Code session.
> **What it does:** sets up a **private copy he owns** of the rule book, skills, tools and handoffs
> that the QA lead's session *"4. Create Defects from Testrail (Push Results to TestRun)"* works from.
> His session then works from that copy and writes only to it.
> **Prepared:** 2026-12-11 · **Snapshot:** commit `1b07f848397031fb888b78566f04676924565cd0`
> (2026-12-11), branch `claude/test-execution-defects-cdrjsq` of `bilalmuzamil-sketch/Manual-test-Cases`.
> That branch is the one this session works on, so the copy carries **its** rule book (Rules 1–153,
> in `build/rules/RULES-01-20.md`, `RULES-21-40.md`, `RULES-41-60.md`, `RULES-61-ONWARD.md`).

---

## 0 · Hard boundary: read this first

The source repository `bilalmuzamil-sketch/Manual-test-Cases` is **read-only for you**.

- **Never** push, open a branch, open a pull request, comment, or file an issue on it.
- **Never** edit its rules, skills or files. You edit **your own copy** only.
- **Never** message the QA lead's Claude sessions. `build/handoffs/SESSION-CARD-manual-test-cases-c2.md`
  describes how to reach one of them. That is for the QA lead's own sessions, not for you.
- Your copy has **no link back** to the source repository. If any file tells you to commit or push to
  the source repository, or to a `claude/...` branch on it, that line is out of date. **Push to your
  own repository instead.**

GitHub also enforces this boundary: Chris is not a collaborator on the source repository, so any push
to it is refused.

---

## 1 · Make your own copy (do this once)

The full branch is about 4.4 GB, mostly screenshots. The steps below fetch only the **241 files**
(about 6.5 MB) the session works from, and copy them into a fresh repository with no history. These
steps were run end to end on 2026-12-11 and produced exactly those 241 files.

First create an **empty private repository** in your own GitHub account, for example
`<your-account>/shopview-qa-defects`. Then:

```bash
git init qa-source && cd qa-source
```

```bash
git remote add upstream https://github.com/bilalmuzamil-sketch/Manual-test-Cases.git
```

```bash
git fetch --depth 1 --filter=blob:none upstream 1b07f848397031fb888b78566f04676924565cd0
```

```bash
git sparse-checkout set --no-cone '/CLAUDE.md' '/build/*' '!/build/*/' '/build/rules/' '/build/skills/' '/build/handoffs/' '/build/testing-tools/' '/build/atlassian-login/'
```

```bash
git checkout FETCH_HEAD
```

```bash
cd .. && mkdir shopview-qa-defects && cd shopview-qa-defects && git init -b main
```

```bash
cp -r ../qa-source/CLAUDE.md ../qa-source/build . && git add -A && git commit -m "Snapshot of QA rule book and tools (1b07f84)"
```

```bash
git remote add origin https://github.com/<your-account>/shopview-qa-defects.git && git push -u origin main
```

Then delete the `qa-source` folder. Check that `git remote -v` in `shopview-qa-defects` lists
**only** `origin`, pointing at **your** repository.

From then on, start your Claude Code session **on your repository**, not on the source one.

**What is not in the copy:** the per-project folders (`build/<project>/`) with the QA lead's
screenshots, results and project history. Your session starts your own project folders under the
rules (new-project onboarding: `build/skills/15-NEW-PROJECT-INTAKE.md`).

---

## 2 · Make the copy yours: three edits before the first session

Make these in **your copy only**. Without them, your session would treat the QA lead's TestRail cases
as its own and could edit them.

| # | What to change in your copy | Why |
|---|---|---|
| 1 | Change every `created_by = 3` (the QA lead's TestRail user id) to **your own TestRail user id**. Files: `CLAUDE.md`, `build/rules/RULES-41-60.md`, `build/rules/RULES-61-ONWARD.md`, `build/rules/CLAUDE-FULL-ARCHIVE-2026-08-21.md`, `build/rules/PROJECT-HISTORY-ARCHIVE.md`, `build/skills/00-COMMON-CORE.md`, `01-CASE-BUILD.md`, `02-SOURCE-CHECK.md`, `09-TEST-EXECUTION.md`, `11-BUILD-VERIFICATION.md`, `13-CROSS-SESSION-SAFETY.md`, `15-NEW-PROJECT-INTAKE.md`, `build/skills/verification-2026-08-13/oplog-and-working.md`, `build/testing-tools/snapshot_case_bodies.py`. Find them with `grep -rnE "created_by\s*(=|==|:)\s*3\b" .` | The rules decide whether a case is "ours" or "foreign" (Rule 38) by this id. With your id in place, the QA lead's cases become **foreign and hands-off**. |
| 2 | Wherever the rules say **"the QA lead"** approves or allows something, **the approver in your copy is Chris Ward** (QA lead's ruling, 2026-12-10). That includes TestRail writes (Rule 6), each Jira ticket (Rules 62 and 113), Automated cases (Rule 71), defect candidates (Rule 62 §62-T4), rule changes (Rule 72), and accepting terms or confirmations on someone's behalf (Rule 145). Write this once at the top of your `CLAUDE.md`. Don't reword the rules themselves. | Every permission gate needs someone to answer it. |
| 3 | **The Jira creation hold H1** (Rule 62, *"Do not create anything until my next order"*) **does NOT apply to your copy** (QA lead's ruling, 2026-12-10). Record that at the top of your `CLAUDE.md`. Rule 62 itself still applies in full: **no Jira ticket without your explicit permission, asked for each ticket.** | The hold was the QA lead's order to his own sessions. |

Commit and push these edits to **your** repository.

---

## 3 · Environment your Claude Code session needs

| Item | What | Where it is set |
|---|---|---|
| TestRail API key | Your own key, as `TESTRAIL_API_KEY` with `TESTRAIL_EMAIL`. Store the key with the environment's secret or credential feature, never as a plain variable. `build/testing-tools/init_creds.sh` writes it to `/tmp/shopview-creds.env` (mode 600, never committed). | Claude Code environment settings |
| ShopView test login | `SHOPVIEW_PASSWORD` with the username, for running the tests on the build. | Same |
| TMS host credential | Your own credential for `tms.shopview.com` (Authorization header). | Environment → network secrets |
| Atlassian (Jira + Confluence) | Your own Atlassian connector. Method: `build/ATLASSIAN-JIRA-ACCESS-METHOD.md`. | claude.ai connectors |

**Secrets rule (Rule 82):** keep secrets in `/tmp` only, `chmod 600`, never committed. Before every
commit, run `python3 build/testing-tools/scan_secrets.py --staged`. Exit code 1 means **do not commit**.

---

## 4 · Start the session

Start one Claude Code session on **your** repository. Paste
`build/handoffs/HANDOFF-4-TEST-EXECUTION-AND-DEFECTS.md` in **whole** as the first message.

- The session loads `CLAUDE.md` (the rule index) automatically.
- Its lane router is `build/skills/16-TEST-EXECUTION-AND-DEFECTS.md`.
- Before any new task, it uses `python3 build/testing-tools/recall.py "<words>"` to look up what is
  already known (Rule 127).

What the session does, under the rules in your copy:
- Runs the cases in a TestRail test run and records **Passed / Blocked** results without asking.
- On a **Failed**, records the result and **holds the Jira ticket**. It lists the candidate tickets
  and asks you **one at a time** (Rule 113).
- Prepares each defect to pass the admissibility checks before it asks you (Rule 62 §62-T4; Rule 94 was folded into it).

---

## 5 · Shared systems: the one place both copies meet

Your copy cannot write to the QA lead's repository, but **TestRail and Jira are shared**. Your own
TestRail and Jira permissions control what you can write there; this kit cannot. To keep the two
teams apart:

- Run your tests in **your own TestRail test runs**. Never push results into a run you didn't create.
- Treat every case and ticket the QA lead created as **foreign: report, never edit** (Rule 38). This
  is automatic once edit #1 in §2 is done.
