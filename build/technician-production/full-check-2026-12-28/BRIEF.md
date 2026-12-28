# Sales by Technician ("Technician Production" report and the My Timesheets summary card): full check of the test cases, 28 Dec 2026

Goal: prove, sentence by sentence, whether our live manual tests cover 100% of what the sources say, and whether each test is right and
can be run by a manual tester. READ ONLY: change nothing in TMS, Jira, Confluence, Slack, the design or git. Write only your one report file.
Do the check yourself, in this turn; do not start other agents.

Folder: /home/user/Manual-test-Cases/build/technician-production (call it P)
- PRD v43 (the requirements, newest): P/sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md (710 lines). Read ALL of it, in pieces.
- Technical plan v11: P/sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt. It adds testable behaviour; it never overrules the PRD.
- The PO's answers (Chris Ward): P/PRD-VALIDATION-ANSWER-LEDGER.md and P/po-answers-2026-12-*/ (the newest dated statement wins).
- Live tests, exported today: P/full-check-2026-12-28/tests-<A..F,S>.txt; all together: P/full-check-2026-12-28/live-tests.txt (grep it before calling
  something missing: another story, "What must not change", "Design" or "To be Run On Staging" may cover it).
- Already judged not doable by hand, with reasons: NOT_TESTABLE in P/authoring/tp_lib.py (lines 102 to 127). Challenge a reason if a tester could do it.
- Design (45 boards, the newest file of each): /tmp/claude-0/s/009377708766/scratchpad/design-now/ (pictures in img/).

How to judge
1. COVERAGE: for each requirement of your part (every S-code, and every sentence or table row without a code), split it into its separate
   checkable statements. For each statement name the test (number and step) whose expected result would FAIL if the app did it wrong. A test that only
   mentions the code in its references is not coverage. Verdict per statement: COVERED (test, step) / PARTLY (what is missing) / GAP / NOT BY HAND (why).
2. EACH TEST: OK, or a problem: wrong against the newest source; out of date; contradicts another test; precondition missing, impossible or not needed;
   a step a tester cannot do; an expected result that cannot be seen or judged; wrong arithmetic (recalculate every number yourself); vague words;
   title longer than 80 characters or with a semicolon; more than one action in a step; on hold for a reason that no longer applies.
3. Expected results come only from PRD / PO answers / design (for looks) / tech plan where the PRD is silent. Never from how the app behaves.
4. Look for what a user could hit that no test tries: empty and zero values, one record against many, boundaries of dates, long names with and without spaces,
   special characters, two locations and time zones, permissions switched off, clicking twice, doing something before a load finishes, a failure without a
   message, saved state after reload, and links shared with another person. Propose a new test only if a source sentence gives the expected result; if no source
   settles it, list it as a QUESTION with why it matters.
5. Be strict and honest: try to disprove your own finding before writing it. Quote the source sentence for every problem and gap. Style wishes are not findings.

Report file: P/full-check-2026-12-28/REPORT-<your letter>.md, in this order:
 A. Reading coverage (each file, lines read).
 B. FINDINGS table: id | GAP / PARTLY / WRONG / UNRUNNABLE / WORDING / QUESTION | test number(s) | source sentence quoted with its code | what is wrong | exact fix
    (for a changed test: old words and new words; for a new test: title of 80 characters or less, preconditions, one-action steps, expected result per step).
 C. Coverage table: every code of your part, statement by statement, verdict.
 D. Test table: every test number of your part: OK or finding id.
Finish with a short message: counts per kind and the findings in one line each.
