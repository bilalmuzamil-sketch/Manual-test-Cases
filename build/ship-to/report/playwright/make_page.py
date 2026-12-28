"""make_page.py — the "Ship To automation on Staging" page, made from the Bill To automation page (same look, QA lead 28 Dec 2026: "create the artifact fir playwright too just like you did for bill to"). Writes index.html beside this file. Usage: python3 make_page.py"""
import re, os
H = os.path.dirname(os.path.abspath(__file__)); s = open(f'{H}/../../../bill-to/report/pages/automation/index.html').read()
def r(a, b, n=1):
    global s
    assert s.count(a) >= 1, a[:80]; s = s.replace(a, b)
r('Bill To', 'Ship To')
r('What the percentage means: <b>this share of the tests has been tested and verified to run successfully in the nightly cloud run, both without a screen and with the browser on screen.</b> A test counts only when (1) it passed in a whole run with the browser on screen, (2) it passed in a whole run without a screen, (3) both runs were of the tests exactly as they will be handed over (a test run before its last change, or before a change to the shared code, does not count), and (4) it has not failed in any such run. A test that has failed even once on the final tests is not counted until it is fixed and passes both runs again.',
  'What the percentage means: <b>this share of the tests is proved steady.</b> A test counts only when it passed two whole runs without a screen and two whole runs with the browser on screen, all four after its last change, and never failed since. A test that failed once is not counted until its cause is found, fixed, and it passes all four again.')
r('Passed a whole run on screen and a whole run without a screen, on the final tests, and never failed on them.', 'Passed two runs without a screen and two with the browser on screen since its last change, and never failed since.')
r('<div class="l">Half proved</div><div class="s">Passed on the final tests in one of the two ways; waiting for the other run.</div>', '<div class="l">Partly proved</div><div class="s">Passed every run so far, but not all four yet.</div>')
r('Has not run since the tests last changed; the runs in the queue will reach it.', 'Has not run since it last changed; the next run will reach it.')
r('Being looked into; after a fix it has to pass both runs again.', 'Being looked into; after a fix it has to pass all four runs again.')
r('Two passing runs, one of each kind, are strong evidence that a test is not flaky, but they are not a guarantee. Every failure so far is listed further down with its cause; none was a fault in the Ship To feature.', 'Every failure is listed further down with its cause.')
r('Every run goes through all the tests, one at a time, with nothing repeated.', 'Every run goes through all the tests, several at once, with nothing repeated.')
i = s.index('<p class="sub">The runs go one test file at a time'); j = s.index('</section>', i)
s = s[:i] + '''<p class="sub">A run goes through the areas in order, several tests at a time. The tests that switch something for the whole company run last, one by one.</p>
    <span data-draw="now-switch"></span>
    <p class="now" data-now="running">Working on now: <b data-draw="now-run" data-source="progressNow" data-field="run" data-row="0">—</b>, <span data-draw="now-mode" data-source="progressNow" data-field="mode" data-row="0">—</span>, started at <b data-draw="now-since" data-source="progressNow" data-field="started_at" data-row="0">—</b>.</p>
    <p class="now" data-now="between" hidden>Between runs: the next run has not started yet.</p>
    <p class="now" data-now="finished" hidden>All planned runs have finished.</p>
    <details class="stage"><summary>Results per run and area</summary>
    <div class="tw"><table data-source="parts" data-row-key="step">
      <thead><tr><th data-field="run">Run</th><th data-field="section">Area</th><th data-field="status">State</th><th data-field="passed" class="num">Passed</th><th data-field="failed" class="num">Failed</th></tr></thead>
      <tbody data-draw="parts-all"></tbody>
    </table></div></details>
  ''' + s[j:]
r('So far every cause has been in the automated tests or in Staging\'s speed, never in the Ship To feature.', 'The table says for each one if it was the test, Staging being slow, or the Ship To feature.')
r('Each one passed a whole run on screen and a whole run without a screen on the final tests.', 'Each one passed two runs on screen and two without a screen since its last change.')
r('one test at a time with no second tries, so a test that passes here passed on its first attempt. All times are shown in your own time zone. The page is refreshed every 3 hours while the runs go on.', 'with no second tries, so a test that passes here passed on its first attempt. All times are shown in your own time zone. The page is refreshed after every run. The kinds of tests left out of the hand-over are listed above.')
r("const RSTATES = ['Ready to hand over', 'Passed without a screen; needs the on-screen run', 'Passed on screen; needs the run without a screen', 'Not yet run on the current tests', 'Failed on the current tests'];", "const RSTATES = ['Ready to hand over', 'Partly proved', 'Not yet run on the current tests', 'Failed on the current tests'];")
r("'Passed without a screen; needs the on-screen run': 's-block', 'Passed on screen; needs the run without a screen': 's-block'", "'Partly proved': 's-block'")
r("/^Passed (without a screen|on screen);/.test(t.ready)", "t.ready === 'Partly proved'")
r("title: 'Half proved', description: 'Tests that passed on the final tests in only one of the two ways (on screen or without a screen).'", "title: 'Partly proved', description: 'Tests that passed every run since their last change, but not all four yet.'")
r("Every test that passed a whole run on screen and a whole run without a screen on the final tests, with no failure.", "Every test that passed two runs on screen and two without a screen since its last change, with no failure.")
r("(o >= 3 ? 'In progress' : 'Stopped early')", "'In progress'")
r("  for (const o of ['3', '4', '5']) { num('r' + o + '-done', 'partSummary', ps(o, 'done')); num('r' + o + '-total', 'partSummary', ps(o, 'total')); }\n", ''); r("  const ps = (o, f) => (r) => (r.find((x) => x.run_order === o) || {})[f] ?? 0;\n", '')
r("  num('now-sec', 'progressNow', (r) => r.length ? r[0].section : '—');\n", '')
a = s.index("  const partRow = (tr, r)"); b = s.index("  table('fixes', 'fixes'")
s = s[:a] + "  table('parts-all', 'parts', 5, (tr, r) => { tr.dataset.key = r.step; cell(tr, r.run); cell(tr, sec(r)); cell(tr, pill(r.status, SCLS[r.status])); cell(tr, r.passed, 'num'); cell(tr, r.failed, 'num'); }, (r) => r.status !== 'Waiting');\n  table('left', 'left', 3, (tr, r) => { tr.dataset.key = r.kind; cell(tr, r.kind); cell(tr, r.tests, 'num'); cell(tr, r.why); });\n  num('left-n', 'leftCount', (v) => v);\n" + s[b:]
r("  dash.calc('total',", "  dash.calc('leftCount', {inputs: ['left'], title: 'Tests left out', description: 'All tests of the run that are not in the hand-over set.', fn: (left) => left.reduce((n, r) => n + +r.tests, 0)});\n  dash.calc('total',")
r('  <section class="card" id="fixes" data-embeddable>', '''  <section class="card" id="left" data-embeddable>
    <h2>Left out of the hand-over (<span data-draw="left-n" data-source="leftCount">—</span> tests)</h2>
    <p class="sub">The same kinds as for Bill To. These tests are still run by hand.</p>
    <div class="tw"><table data-source="left" data-row-key="kind">
      <thead><tr><th data-field="kind">Kind</th><th data-field="tests" class="num">Tests</th><th data-field="why">Why</th></tr></thead>
      <tbody data-draw="left"></tbody>
    </table></div>
  </section>

  <section class="card" id="fixes" data-embeddable>''')
s = re.sub(r"  dash\.calc\('(?:partSummary|followCount)'.*?(?=\n  dash\.calc\()", '', s, flags=re.S)
open(f'{H}/index.html', 'w').write(s); print(len(s), [w for w in ('Half', 'followCount', 'partSummary', 'parts-3') if w in s])
