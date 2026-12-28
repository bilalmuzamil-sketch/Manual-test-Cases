# Sales by Technician (screen name "Technician Production"): turn the 28 Dec findings into exact drafts
Read only for every outside system: no TMS, site, Jira, artifact or git action. Write only your own file(s) in this folder.
Findings: `../full-check-2026-12-28/REPORT-<letter>.md` (section B findings, then the new tests in full). Sources that decide: PRD v43 `../sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md`, tech plan `../sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt`, PO answers `../po-answers-*`, `../PRD-VALIDATION-ANSWER-LEDGER.md`. The build never supplies an expected result.

## Output: `drafts-W<n>.py`, run it, it writes `drafts-W<n>.json`
```python
from fx import load, dump, KEY
E={}; N=[]
d=load(10006262)      # dict: id,key,title,refs,pre[list],pics(html, never touch),steps[list],exp[list of lists, one per step],tail[list]
... edit the lists ...; E[d['id']]=dict(d, finding='B-01', kind='content'|'wording', why='one plain sentence a manual tester understands')
N.append(dict(key='S4-53',folder='S4',title=...,refs='SV-13757, S4-R1',pre=[...],steps=[...],exp=[[...],...],tail=['','AUTOMATION: ...'],pics=[repo-relative picture paths],finding='B-10',why='...'))
```
`kind`: "content" = a step, setup or expected result changes so the test must be run again; "wording" = only clearer words, an earlier Passed still stands. In the .py use assert before each replacement (`assert old in s`), so nothing is silently missed. End with checks: len(steps)==len(exp), title <= 80 characters and no semicolon, no step with two UI actions, no "Blocked" line, every edit really differs.

## Rules for every test
- Plain words for a manual tester; the screen's own labels (the Edit Line button is "Save & close"; the permission reads 'Work orders → View mode → Full View', leave that spelling alone). Names per test: "TP-S4-53 Ana". Exact permissions, only the ones the steps need. One action per step. Every precondition is needed. No test depends on or mentions another test, and no test numbers in tester text. "Make sure …" only for shared settings. Every record the test changes is created for it. Computations shown in the result where useful.
- Check the finding yourself against the source and the LIVE text before drafting. If it is wrong, already covered, or not worth a change, do not draft it: put it in `REJECTED` (list of dicts finding, reason) in the json. Recalculate every figure.
- **Tab / sort / columns line: do NOT write it in edits** (I add one standard line to every test that needs it afterwards). In NEW tests include exactly: `Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).` (leave out for My Timesheets tests; if the test needs other columns, set them in steps or adapt the line).
- Edited test: keep its tail as it is (last-checked line and AUTOMATION line) when kind is wording. For content, keep the "Last checked" line out and set the last tail line to `AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026` only if it is on that already or HOLD; otherwise keep `AUTOMATION: READY`. New tests: tail `['','AUTOMATION: READY']`, or a HOLD line with the plain reason when they wait for something.
- "leave only X selected (clear every other …)" becomes two steps: `Click "Select all" to untick every technician.` then `Tick X.` (only in tests you touch for another reason, or that a finding names).
- A question for the PO (QUESTION findings): do not draft; ignore.
- Design tests' titles start "Design: ". Pictures: paths under `build/technician-production/sources/…` or none.
- Never touch 10008171, 10008172, 10008173 (made by someone else).

## Hand back
The two file names, counts (content / wording / new / rejected), the rejected ones with reasons, and anything I must decide. Short.
