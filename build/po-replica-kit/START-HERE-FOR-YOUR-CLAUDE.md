# Replica kit for Chris Ward: the "Create Test Cases / Source Verification" session, adapted to Google Sheets

> **Who this is for:** Chris Ward (PO), to give to his own Claude Code session.
> **What it does:** sets up a **private copy he owns** of the rule book, skills, tools and handoffs
> that the QA lead's session *"1. Create Test Cases/Source verification"* works from, and adapts it
> to **one difference: Chris has no TestRail.** The test cases the session writes go into a **Google
> spreadsheet** he names, instead of TestRail. Everything else stays the same: reading the sources
> (Confluence spec, Jira epic and stories, designs, technical design, PO answers), checking they are
> current, and writing cases whose expected results quote the source word for word.
> **Prepared:** 2026-12-11 · **Snapshot:** commit `f448ae6b8e3063d5c4fc156b9b59b86325a0ac91`
> (2026-12-09), branch `claude/slack-session-setup-7v5itm` of `bilalmuzamil-sketch/Manual-test-Cases`.
> That branch is the one this session works on, so the copy carries **its** rule book: `CLAUDE.md`
> and `build/rules/RULES-01-20.md`, `RULES-21-40.md`, `RULES-41-60.md`, `RULES-61-96.md`.
> *(Rebuilt 2026-12-11. An earlier version of this kit copied a different branch and also covered the
> defects session. That session now has its own kit: `build/po-replica-kit/CHRIS-WARD-DEFECTS-SESSION-KIT.md`.)*

---

## 0 · Hard boundary: read this first

The source repository `bilalmuzamil-sketch/Manual-test-Cases` is **read-only for you**.

- **Never** push, open a branch, open a pull request, comment, or file an issue on it.
- **Never** edit its rules, skills or files. You edit **your own copy** only.
- **Never** message the QA lead's Claude sessions.
- Your copy has **no link back** to the source repository. If any file tells you to commit or push to
  the source repository, or to a `claude/...` branch on it, that line is out of date. **Push to your
  own repository instead.**

GitHub also enforces this boundary: Chris is not a collaborator on the source repository, so any push
to it is refused.

---

## 1 · Make your own copy (do this once)

The full branch is about 3 GB, mostly screenshots. The steps below fetch only the **278 files**
(about 7.8 MB) the session works from, and copy them into a fresh repository with no history. These
steps were run end to end on 2026-12-11 and produced exactly those 278 files.

Chris first creates an **empty private repository** in his own GitHub account, for example
`<his-account>/shopview-qa-cases`. **Keep it separate from his defects repository.** The two
sessions use different rule books. Then:

```bash
git init qa-source && cd qa-source
```

```bash
git remote add upstream https://github.com/bilalmuzamil-sketch/Manual-test-Cases.git
```

```bash
git fetch --depth 1 --filter=blob:none upstream f448ae6b8e3063d5c4fc156b9b59b86325a0ac91
```

```bash
git sparse-checkout set --no-cone '/CLAUDE.md' '/build/*' '!/build/*/' '/build/rules/' '/build/skills/' '/build/handoffs/' '/build/testing-tools/' '/build/atlassian-login/'
```

```bash
git checkout FETCH_HEAD
```

```bash
cd .. && mkdir shopview-qa-cases && cd shopview-qa-cases && git init -b main
```

```bash
cp -r ../qa-source/CLAUDE.md ../qa-source/build . && git add -A && git commit -m "Snapshot of QA rule book and tools (f448ae6)"
```

```bash
git remote add origin https://github.com/<his-account>/shopview-qa-cases.git && git push -u origin main
```

Then delete the `qa-source` folder. Check that `git remote -v` in `shopview-qa-cases` lists **only**
`origin`, pointing at **his** repository.

From then on, Chris starts his Claude Code sessions **on this repository**, not on the source one.

**What is not in the copy:** the per-project folders (`build/<project>/`) with the QA lead's cases,
screenshots and project history. The session starts its own project folders
(`build/skills/15-NEW-PROJECT-INTAKE.md`).

---

## 2 · Make the copy his: the adaptation note at the top of `CLAUDE.md`

**Do not rewrite the rules.** They speak of TestRail throughout. Instead, add the block below **at the
very top of his `CLAUDE.md`**, above everything else, so every session reads it first. Fill in the
blanks with Chris. Commit and push it to **his** repository.

```markdown
# ADAPTATION FOR THIS COPY — READ BEFORE ANY RULE (set up 2026-12-11)

This copy is owned by Chris Ward. The points below differ from the rule book. Where a rule
conflicts with this block, this block wins.

## A. Who approves
Wherever a rule says "the QA lead" approves, allows or is asked, that person is **Chris Ward**.
This covers writing or changing test cases (Rule 6), Automated cases (Rule 71), rule and skill
changes (Rule 72), every Jira ticket (Rule 62) and every PO / Dev question sheet.

## B. The Jira creation hold H1 does NOT apply to this copy
The QA lead ruled this on 2026-12-10. Rule 62 still applies in full: no Jira ticket without Chris's
explicit permission, asked for each ticket, one at a time.

## C. There is no TestRail. The Google spreadsheet takes its place.
Chris names a Google spreadsheet (and tab) for each project. The cases this session writes go there.
Read every TestRail instruction in the rules as follows:

| The rules say | In this copy it means |
|---|---|
| A TestRail project, suite, section or folder | The spreadsheet and tab Chris names |
| `add_case` / the TestRail import file (`testrail-import/...csv`) | Adding the new cases as rows in that tab, after Chris's go-ahead (Rule 6) |
| `update_case` / correcting an existing case | Editing that case's row, after Chris's go-ahead (Rule 6) |
| `delete_case` | Never. Ask Chris. |
| Case fields (title, section, preconditions, steps, expected result, references, automation marker) | The columns Chris names (see the column map below) |
| A TestRail case id (C-id) and its link | The case's id column in the spreadsheet, and a link to its row |
| A test run, keeping runs in sync (Rules 34 and 47) | Not used by this session. Results are the defects session's job. |
| TestRail API, `created_by`, "ours vs foreign" by TestRail user | Not used. Read and write through the Google Sheets connector. Never change a row this session did not write without Chris's go-ahead. |

Column map. Confirm it with Chris before the first write, and record his answer here. **Use the
same layout as the spreadsheet his defects session reads from,** so that session can run these cases:
- Spreadsheet link and tab: ______
- Case columns (id, section, title, preconditions, steps, expected result, source / references,
  owning story, automation marker): ______

If the spreadsheet has no column for something a rule needs, ask Chris. Never assume a column and
never add one yourself.

## D. Which rule file is the rule book
The rule texts are `build/rules/RULES-01-20.md`, `RULES-21-40.md`, `RULES-41-60.md` and
`RULES-61-96.md`, as this `CLAUDE.md` says. Where a handoff names `RULES-61-ONWARD.md`, read
`RULES-61-96.md` instead. `RULES-61-ONWARD.md` belongs to another copy: facts only, never rules
(Rule 114). Where a handoff's "search before you give up" (Rule 97) section points at a rule file,
that section is written out in full in the handoff, and the section is the rule.
```

---

## 3 · Environment his Claude Code session needs

| Item | What | Where it is set |
|---|---|---|
| Google Sheets | His Google Sheets connector, signed in with the Google account that can **edit** the spreadsheet | claude.ai connectors |
| Atlassian (Jira + Confluence) | His own Atlassian connector, to read the spec, epic and stories. Method: `build/ATLASSIAN-JIRA-ACCESS-METHOD.md` | claude.ai connectors |
| Figma (optional) | His Figma connector, for design sources | claude.ai connectors |
| ShopView test login (optional) | Only if he wants the session to check screen labels on the build. The rules allow cases to be finished without build access | Claude Code environment settings (never in the chat) |

Not needed: a TestRail API key or the `tms.shopview.com` credential.

**Secrets rule (Rule 82):** keep secrets in `/tmp` only, `chmod 600`, never committed. Before every
commit, run `python3 build/testing-tools/scan_secrets.py --staged`. Exit code 1 means **do not commit**.

---

## 4 · Start the session

Chris starts a **new** Claude Code session on **this** repository and pastes
`build/handoffs/HANDOFF-1-TEST-CASE-CREATION.md` in **whole** as the first message, followed by:
- the project name
- the links to its sources: Confluence spec, Jira epic, designs, technical design
- the spreadsheet link and tab for the cases.

The session:
- loads `CLAUDE.md`, with the adaptation block on top, automatically
- follows the lane router `build/skills/10-TEST-CASE-CREATION.md`, which points to `00` (common core),
  then `02` (source check), then `01` (case build).

---

## 5 · Shared systems

His copy cannot write to the QA lead's repository. **Jira and Confluence are shared**, and Chris's own
permissions control what he can do there. This kit cannot.

- Treat every Jira ticket Chris did not create as **foreign: report, never edit** (Rule 38).
- Write only to the spreadsheet Chris names. Never write to any other spreadsheet.
