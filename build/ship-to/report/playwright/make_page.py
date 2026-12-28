"""make_page.py — the "Ship To automation on Staging" page, made from the Bill To automation page (same look, QA lead 28 Dec 2026: "create the artifact fir playwright too just like you did for bill to"). Writes index.html beside this file. Usage: python3 make_page.py"""
import re, os
H = os.path.dirname(os.path.abspath(__file__)); s = open(f'{H}/../../../bill-to/report/pages/automation/index.html').read()
def r(a, b, n=1):
    global s
    assert s.count(a) >= 1, a[:80]; s = s.replace(a, b)
r('Bill To', 'Ship To')
r('What the percentage means: <b>this share of the tests has been tested and verified to run successfully in the nightly cloud run, both without a screen and with the browser on screen.</b> A test counts only when (1) it passed in a whole run with the browser on screen, (2) it passed in a whole run without a screen, (3) both runs were of the tests exactly as they will be handed over (a test run before its last change, or before a change to the shared code, does not count), and (4) it has not failed in any such run. A test that has failed even once on the final tests is not counted until it is fixed and passes both runs again.',
  'What the percentage means: <b>this share of the tests is proved steady.</b> A test counts only when it passed two runs without a screen and two whole runs with the browser on screen, all four after its last change, and never failed since. Run 3 goes only through the tests that were added or repaired since Run 1, twice, so that they too get two runs without a screen. Runs 6 and 7 do the same at the end, without a screen and on screen, for every test repaired after that. Runs 8 and 9 do it for the 24 newest tests. A test that failed once is not counted until its cause is found, fixed, and it passes all four again.')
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
r('ready to hand over, half proved, not yet proved', 'ready to hand over, partly proved, not yet proved')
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
# progress section (QA lead 28 Dec 2026)
r('  <section class="card big" id="overall" data-embeddable>', '''  <section class="card big" id="progress" data-embeddable>
    <h2>The runs</h2>
    <div class="head">
      <span class="hn" data-draw="p-fin" data-source="progress" data-field="finished" data-row="0">—</span>
      <span class="hof">of <span data-draw="p-tot" data-source="progress" data-field="total" data-row="0">—</span> tests finished in <b data-draw="p-run" data-source="progress" data-field="run" data-row="0">—</b> (<span data-draw="p-mode" data-source="progress" data-field="mode" data-row="0">—</span>)</span>
    </div>
    <div class="ov" data-draw="p-bar" data-source="progress" role="img" aria-label="Tests passed, failed and still to come in the run that is going"></div>
    <div class="legend"><span><i class="s-pass"></i>Passed</span><span><i class="s-fail"></i>Failed</span><span><i class="s-todo"></i>Still to come</span></div>
    <p class="now"><b data-draw="p-what" data-source="progress" data-field="what" data-row="0">—</b></p>
    <div class="kpis">
      <div class="kpi k-pass"><div class="n" data-draw="p-pass" data-source="progress" data-field="passed" data-row="0">—</div><div class="l">Passed in this run</div></div>
      <div class="kpi k-fail"><div class="n" data-draw="p-fail" data-source="progress" data-field="failed" data-row="0">—</div><div class="l">Failed in this run</div></div>
      <div class="kpi k-todo"><div class="n" data-draw="p-end" data-source="progress" data-field="run_end" data-row="0">—</div><div class="l">The last run ended at</div></div>
      <div class="kpi k-todo"><div class="n" data-draw="p-all" data-source="progress" data-field="all_end" data-row="0">—</div><div class="l">All runs were done at</div></div>
    </div>
    <h3>Every update, newest first</h3>
    <p class="sub">The runs of 28 December 2026. Times are in your own time zone.</p>
    <div class="tw"><table data-source="progress" data-row-key="at">
      <thead><tr><th data-field="at">Time</th><th data-field="run">Run</th><th data-field="finished" class="num">Finished</th><th data-field="passed" class="num">Passed</th><th data-field="failed" class="num">Failed</th><th data-field="what">What was happening</th></tr></thead>
      <tbody data-draw="p-log"></tbody>
    </table></div>
  </section>

  <section class="card big" id="overall" data-embeddable>''')
r("  table('left', 'left', 3,", '''  const p0 = (f) => (r) => r.length ? r[0][f] ?? '—' : '—'; const pt = (f) => (r) => { const d = r.length && window.atTime(r[0][f]); return d ? fmtT(d) : '—'; };
  num('p-fin', 'progress', p0('finished')); num('p-tot', 'progress', p0('total')); num('p-run', 'progress', p0('run')); num('p-mode', 'progress', (r) => r.length ? String(r[0].mode).toLowerCase() : '—'); num('p-what', 'progress', p0('what')); num('p-pass', 'progress', p0('passed')); num('p-fail', 'progress', p0('failed')); num('p-end', 'progress', pt('run_end')); num('p-all', 'progress', pt('all_end'));
  dash.draw('p-bar', (el) => {
    const d = dash.data('progress'); el.replaceChildren(); if (d.status === 'error') return failMsg(el, 'chart'); if (d.status !== 'ok' || !d.data.length) return;
    const r = d.data[0]; const tot = +r.total || 1; const bar = document.createElement('div'); bar.className = 'bar'; el.appendChild(bar);
    for (const [n, cls, lab] of [[+r.passed, 's-pass', 'Passed'], [+r.failed, 's-fail', 'Failed'], [tot - r.passed - r.failed, 's-todo', 'Still to come']]) { if (!n) continue; const x = document.createElement('span'); x.className = cls; x.style.width = (100 * n / tot) + '%'; hover(el, x, lab + ': ' + n + ' of ' + tot); bar.appendChild(x); }
  });
  table('p-log', 'progress', 6, (tr, r) => { tr.dataset.key = r.at; cell(tr, when(r.at)); cell(tr, r.run); cell(tr, r.finished + ' of ' + r.total, 'num'); cell(tr, r.passed, 'num'); cell(tr, r.failed, 'num'); cell(tr, r.what); });
  table('left', 'left', 3,''')
r('The page is refreshed after every run.', 'The page is refreshed about every 20 minutes while the runs go on.')
r("passed + failed === tests.length ? 'Complete' :", "parts.filter((r) => String(r.run_order) === String(o)).every((r) => r.status === 'Finished') ? 'Complete' :")
r('<th data-field="run5">Run 5</th></tr>', '<th data-field="run5">Run 5</th><th data-field="run6">Run 6</th><th data-field="run7">Run 7</th></tr>')
r("table('problems', 'everFailed', 7,", "table('problems', 'everFailed', 9,"); r("['run1', 'run2', 'run3', 'run4', 'run5']", "['run1', 'run2', 'run3', 'run4', 'run5', 'run6', 'run7']")
s = re.sub(r"  dash\.calc\('(?:partSummary|followCount)'.*?(?=\n  dash\.calc\()", '', s, flags=re.S)
open(f'{H}/index.html', 'w').write(s); print(len(s), [w for w in ('Half', 'followCount', 'partSummary', 'parts-3') if w in s])
