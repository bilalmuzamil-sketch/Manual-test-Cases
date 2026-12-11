# Replica kit for Chris Ward: the "Create Defects from TestRail (Push Results to Test Run)" session, adapted to Google Sheets

> **Who this is for:** Chris Ward (PO), to give to his own Claude Code session.
> **What it does:** sets up a **private copy he owns** of the rule book, skills, tools and handoffs
> that the QA lead's session *"4. Create Defects from Testrail (Push Results to TestRun)"* works from,
> and adapts it to **one difference: Chris has no TestRail.** His test cases come from a **Google
> spreadsheet**, and the results go back into **that same spreadsheet**. Everything else stays the
> same, including filing Story Defects in Jira, with annotated screenshots, one at a time, after his
> go-ahead.
> **Prepared:** 2026-12-11 (rewritten the same day for Google Sheets) · **Snapshot:** commit
> `1b07f848397031fb888b78566f04676924565cd0` (2026-12-11), branch `claude/test-execution-defects-cdrjsq`
> of `bilalmuzamil-sketch/Manual-test-Cases`. That branch is the one this session works on, so the copy
> carries **its** rule book (Rules 1–153, in `build/rules/RULES-01-20.md`, `RULES-21-40.md`,
> `RULES-41-60.md`, `RULES-61-ONWARD.md`).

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

Chris first creates an **empty private repository** in his own GitHub account, for example
`<his-account>/shopview-qa-defects`. Then:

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
git remote add origin https://github.com/<his-account>/shopview-qa-defects.git && git push -u origin main
```

Then delete the `qa-source` folder. Check that `git remote -v` in `shopview-qa-defects` lists
**only** `origin`, pointing at **his** repository.

From then on, Chris starts his Claude Code sessions **on his repository**, not on the source one.

**What is not in the copy:** the per-project folders (`build/<project>/`) with the QA lead's
screenshots, results and project history. The session starts its own project folders.

---

## 2 · Make the copy his: the adaptation note at the top of `CLAUDE.md`

**Do not rewrite the rules.** They speak of TestRail throughout. Instead, add the block below **at the
very top of his `CLAUDE.md`**, above everything else, so every session reads it first. Fill in the
three blanks with Chris. Commit and push it to **his** repository.

```markdown
# ADAPTATION FOR THIS COPY — READ BEFORE ANY RULE (set up 2026-12-11)

This copy is owned by Chris Ward. Three things differ from the rule book below. Where a rule
conflicts with this block, this block wins.

## A. Who approves
Wherever a rule says "the QA lead" approves, allows or is asked, that person is **Chris Ward**.
This covers every Jira ticket (Rules 62 and 113), defect candidates (Rule 62 §62-T4), rule changes
(Rule 72), the screenshot question (Rule 130), and accepting terms or confirmations (Rule 145).

## B. The Jira creation hold H1 does NOT apply to this copy
The QA lead ruled this on 2026-12-10. Rule 62 still applies in full: no Jira ticket without Chris's
explicit permission, asked for each ticket, one at a time.

## C. There is no TestRail. The Google spreadsheet takes its place.
Chris gives a Google spreadsheet link for each piece of work. It holds the test cases, and the
results go back into the same spreadsheet. Read every TestRail instruction in the rules as follows:

| The rules say | In this copy it means |
|---|---|
| A TestRail case, section, suite or folder link | A row of the spreadsheet Chris gives (the tab he names) |
| Case title / preconditions / steps / expected result / references (owning story) | The columns Chris names for these (see the column map below) |
| A test run; "push results to the run" | Writing the result into the result columns of that same spreadsheet |
| Passed / Blocked / Failed (and Retest / Untested) | The same words, written in the status column, unless Chris names other values |
| The result comment | The comment column |
| Attaching annotated screenshots to the result (Rule 130) | Ask Chris (Rule 130's question) whether pictures go with the results. If yes, ask him where: for example a link in a column to a Google Drive folder. Never guess the place. The pictures are always made, and always go on the Jira ticket as before. |
| The TestRail API, `push_results_to_run.py`, TestRail ids, `created_by` | Not used. Read and write the spreadsheet through the Google Sheets connector. |
| Rule 6 (no case write without permission) | Never change, add or delete a test-case row or a case column without Chris's go-ahead. Writing results (status, comment, ticket number, date) needs no go-ahead (Rule 113). |

Column map. Confirm it with Chris before the first write, and record his answer here:
- Spreadsheet link and tab: ______
- Case columns (id, title, preconditions, steps, expected, owning story): ______
- Result columns (status, comment, Jira ticket, date, pictures link): ______

If the spreadsheet has no column for something a rule needs (for example the owning story, which
Rule 112 needs to decide Blocked), ask Chris. Never assume a column and never add one yourself.
```

**Why no TestRail-id edit is needed:** the rules decide "ours" vs "foreign" test cases by a TestRail
user id. Without TestRail that check never runs, and block C stops the session touching case rows
without Chris's go-ahead.

---

## 3 · Environment his Claude Code session needs

| Item | What | Where it is set |
|---|---|---|
| Google Sheets | His Google Sheets connector, signed in with the Google account that can **edit** the spreadsheet | claude.ai connectors |
| Google Drive (only if pictures go to Drive) | His Google Drive connector | claude.ai connectors |
| Atlassian (Jira + Confluence) | His own Atlassian connector. Tickets are created **from his account**. Method: `build/ATLASSIAN-JIRA-ACCESS-METHOD.md` | claude.ai connectors |
| ShopView test login | Username and `SHOPVIEW_PASSWORD`, for running the tests on the build | Claude Code environment settings (never in the chat) |

Not needed: a TestRail API key, the `tms.shopview.com` credential, or `init_creds.sh`'s TestRail part.

**Secrets rule (Rule 82):** keep secrets in `/tmp` only, `chmod 600`, never committed. Before every
commit, run `python3 build/testing-tools/scan_secrets.py --staged`. Exit code 1 means **do not commit**.

---

## 4 · Start the session

Chris starts a **new** Claude Code session on **his** repository and pastes
`build/handoffs/HANDOFF-4-TEST-EXECUTION-AND-DEFECTS.md` in **whole** as the first message, followed
by the spreadsheet link for the work.

- The session loads `CLAUDE.md`, with the adaptation block on top, automatically.
- Its lane router is `build/skills/16-TEST-EXECUTION-AND-DEFECTS.md`.
- Before any new task, it uses `python3 build/testing-tools/recall.py "<words>"` to look up what is
  already known (Rule 127).

What the session does, under the rules in his copy (Rule 113, with block C):
- Reads the test cases from the spreadsheet and runs them on the build.
- Writes **Passed** and **Blocked** results into the spreadsheet without asking.
- On a **Failed**: writes the Failed result straight away, prepares the annotated screenshots, the
  comment and the ticket, then gives Chris the list of failures and asks for a go-ahead on the
  **first** one. It creates that Jira Story Defect only after he approves, adds the ticket number to
  that row's comment, and then asks about the next one.
- Marks a case **Blocked**, not Failed, when its story is not yet "Ready for QA" or "Testing QA"
  (Rule 112).

---

## 5 · Shared systems: the one place both copies meet

His copy cannot write to the QA lead's repository. **Jira is shared**, and Chris's own Jira
permissions control what he can do there. This kit cannot.

- Treat every Jira ticket Chris did not create as **foreign: report, never edit** (Rule 38).
- Write only to the spreadsheet Chris gives. Never write to any other spreadsheet.
