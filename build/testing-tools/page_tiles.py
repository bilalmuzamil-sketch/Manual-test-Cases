#!/usr/bin/env python3
"""page_tiles.py — puts exact words under every number of the block "where every test stands" of a status page (QA lead, 30 Dec 2026, about "1 Not run yet - Still to come in this run.": "This is too vague"): which test, when, by whom, why, with ticket links; nothing open = said in words (Rule 167). Same day: each number shows its own words only while the mouse is on it (keyboard and tap too), and the page opens with "Testing Status: Running / Complete".
Usage: page_tiles.py <docs/index.json> --feature "Technician Production" --site "the test site"      (run again after a change of the words: replaces its own block)"""
import argparse, json, re
a = argparse.ArgumentParser(); a.add_argument('doc'); a.add_argument('--feature', required=True); a.add_argument('--site', required=True); a = a.parse_args()
s = json.load(open(a.doc))['text']; TILES = {'k-pass': 't-pass', 'k-todo': 't-todo', 'k-fail': 't-fail', 'k-block': 't-block', 'k-portal': 't-portal', 'k-wait': 't-wait'}
i = s.index('id="overall"'); j = s.index('</section>', i); b = s[i:j]
if 'data-where="state=Run, being checked"' in b: TILES['k-portal'] = 't-check'
for k, n in TILES.items(): b = re.sub(r'<div class="kpi ' + k + r'(?: (?:tip|more)" tabindex="0)?">(.*?<div class="l">[^<]*</div>)<div class="s"[^>]*>.*?</div>(</div>)', lambda m: f'<div class="kpi {k} more" tabindex="0">{m[1]}<div class="s" data-draw="{n}" data-source="tests"></div>{m[2]}', b, count=1)
HINT = ' Point the mouse at a number to see its details.'
if HINT not in b: b = b.replace('</p>', HINT + '</p>', 1)
s = s[:i] + b + s[j:]; # the two defect blocks: the same hover, each ticket named (30 Dec 2026, about "1 Still to be fixed": "I am not sure what it is about")
for sec, src, pre in (('defects', 'tickets', 'd'), ('alldefects', 'alldefects', 'a')):
    i = s.index(f'id="{sec}"'); j = s.index('<details>' if sec == 'alldefects' else '</section>', i); b = s[i:j]
    for k, n in (('k-todo', 'all'), ('k-pass', 'fixed'), ('k-fail', 'left')): b = re.sub(r'<div class="kpi ' + k + r'(?: more" tabindex="0)?">(.*?<div class="l">[^<]*</div>)<div class="s"[^>]*>.*?</div>(</div>)', lambda m: f'<div class="kpi {k} more" tabindex="0">{m[1]}<div class="s" data-draw="t-{pre}-{n}" data-source="{src}"></div>{m[2]}', b, count=1)
    if 'data-draw="jiraread"' not in b: b = re.sub(r'(<p class="sub">.*?</p>)', lambda m: m[1] + '\n    <p class="sub" data-draw="jiraread" data-source="alldefects"></p>', b, count=1, flags=re.S)
    if HINT not in b: b = re.sub(r'(<p class="sub">.*?)</p>', lambda m: m[1] + HINT + '</p>', b, count=1, flags=re.S)
    s = s[:i] + b + s[j:]
s = '\n'.join(l for l in s.split('\n') if not re.match(r"\s*dash\.draw\('sub-(fail|portal|stg)'|\s*dash\.draw\('(all)?def-split'|\s*dash\.draw\('now'", l))
s = re.sub(r', and <b data-draw="todo"[^>]*>—</b> are still to be run\. ?</p>', '.</p>', s)
s = re.sub(r'<p class="now" data-draw="now" data-source="tests"></p>', '<section class="now" id="status"><h2>Testing Status: <span data-draw="tstatus" data-source="tests"></span></h2><p data-draw="now" data-source="tests"></p></section>', s)
s = re.sub(r'  /\* tiles:start \*/.*?/\* tiles:end \*/\n', '', s, flags=re.S)
JS = r"""  /* tiles:start */
  { const CA = (t) => new Date(t.replace(' UTC', '').replace(' ', 'T') + 'Z').toLocaleString('en-GB', {timeZone: 'America/Toronto', day: 'numeric', month: 'short', year: 'numeric', hour: 'numeric', minute: '2-digit', hour12: true}).replace(/ ([ap]m)$/, (m) => m.toUpperCase()) + ', Canada time (Eastern)';
    const link = (href, t) => { const x = document.createElement('a'); x.href = href; x.textContent = t; x.target = '_blank'; x.rel = 'noopener'; return x; };
    const tk = (t) => [...new Set(String(t || '').match(/\bSV-\d+\b/g) || [])]; const tks = (L) => { const w = document.createElement('span'); L.forEach((k, i) => { if (i) w.append(', '); const x = link('https://shopview.atlassian.net/browse/' + k, k); x.style.whiteSpace = 'nowrap'; w.append(x); }); return w; };
    const plain = (t) => String(t || '').replace(/\[([^\]]+)\]\([^)]*\)/g, '$1'); const split = (t) => { const w = plain(t).replace(/^PLANNED: /, ''); const i = w.indexOf(': '); return i > 0 ? [w.slice(0, i), w.slice(i + 2)] : ['', w]; };
    const cnt = (n) => n + (n === 1 ? ' test' : ' tests'); const test = (t) => link('https://tms.shopview.com/cases/' + encodeURIComponent(t.case), '“' + t.title + '”');
    const why = (t) => split(t.waiting_on)[1].split(/ (?:Ticket|Document|Promised in|Asked in): /)[0]; const row = (...k) => { const d = document.createElement('div'); d.className = 'tl'; d.append(...k); return d; };
    const by = (L, f) => { const m = new Map(); for (const t of L) { const k = f(t); m.set(k, [...(m.get(k) || []), t]); } return [...m].sort((x, y) => y[1].length - x[1].length); };
    const tile = (name, state, none, some) => dash.draw(name, (el) => { const d = dash.data('tests'); if (d.status !== 'ok') return; const L = d.data.filter((t) => t.state === state); el.replaceChildren(...(L.length ? some(L, d.data) : [row(none)])); });
    /* Running = something is still to come; Complete = every test has a result (Passed, Failed or Blocked) */
    const state = (T) => { const c = (x) => T.filter((t) => t.state === x).length; const o = {all: T.length, pass: c('Passed'), fail: c('Failed'), block: c('Blocked'), check: c('Run, being checked'), todo: c('Not run yet'), wait: c('Waiting for a setting or an answer'), stg: c('Waiting for Staging')}; o.done = o.pass + o.fail + o.block; o.word = o.done === o.all ? 'Complete' : o.done + o.check ? 'Running' : 'Not started'; return o; };
    dash.draw('tstatus', (el) => { const d = dash.data('tests'); if (d.status !== 'ok') return; const w = state(d.data).word; const p = document.createElement('span'); p.className = 'pill ' + ({Complete: 's-pass', Running: 's-todo'}[w] || 's-block'); p.textContent = w; el.replaceChildren(p); });
    dash.draw('now', (el) => { const d = dash.data('tests'); if (d.status !== 'ok') return; const o = state(d.data), here = o.all - o.stg; const last = d.data.map((t) => t.tested_at).filter(Boolean).sort().pop(); const when = last ? CA(last) : ''; const S = [];
      if (o.word === 'Not started') S.push('The tests are prepared and wait for the start.'); else { S.push(o.done === here ? 'All ' + here + ' tests that run on SITE have a result.' : o.done + ' of the ' + here + ' tests that run on SITE have a result.');
        const L = []; if (o.wait) L.push(o.wait + ' wait for a setting or an answer'); if (o.todo) L.push(o.todo + (o.todo === 1 ? ' runs' : ' run') + ' later in this run'); if (o.check) L.push(o.check + ' ran and are being checked'); if (L.length) S.push('Still to come: ' + L.join(', ') + '.'); if (o.stg) S.push(o.stg + ' more tests run once FEATURE is on Staging.'); if (when) S.push('Newest result: ' + when + '.'); } el.textContent = S.join(' '); });
    const each = (L) => L.map((t) => { const k = tk(t.ticket + ' ' + t.waiting_on), w = why(t); return row(test(t), w ? ': ' + w : '', ...(k.length ? [' Ticket: ', tks(k)] : [])); });
    const areas = (L) => { const A = by(L, (t) => t.area); return A.slice(0, 4).map(([k, x]) => k + ' (' + x.length + ')').join(', ') + (A.length > 4 ? ' and ' + (A.length - 4) + ' more areas' : ''); };
    tile('t-pass', 'Passed', 'No test has passed yet.', (L, all) => [row('Checked on the screen on SITE and working as the test says: ' + L.length + ' of the ' + all.length + ' FEATURE tests.')]);
    tile('t-todo', 'Not run yet', 'Nothing is left: every test that can run on SITE has run.', (L) => L.length < 4 ? each(L) : [row('Prepared, and we run them ourselves in this run. Most of them are in: ' + areas(L) + '.')]);
    tile('t-fail', 'Failed', 'No test has failed.', (L) => { const D = new Map(); for (const t of L) for (const k of tk(t.ticket)) D.set(k, (D.get(k) || 0) + 1); const P = [...new Set(L.map((t) => split(t.waiting_on)[0]).filter(Boolean))].join(' and ') || 'a developer'; return [row('Does not work as the test says. ' + P + ' has to fix ' + (D.size === 1 ? 'this defect' : 'these ' + D.size + ' defects') + ', then we test again:'), ...[...D].sort((x, y) => y[1] - x[1]).map(([k, n]) => row(tks([k]), ' (' + cnt(n) + ')')), ...([...D.values()].reduce((x, y) => x + y, 0) > L.length ? [row('Some tests wait for two of them.')] : [])]; });
    tile('t-block', 'Blocked', 'No test is blocked.', (L) => L.length < 4 ? each(L) : [row('Could not be judged. Most of them are in: ' + areas(L) + '. The reason of each is in the list below.')]);
    tile('t-portal', 'Waiting for a setting or an answer', 'Nobody has to do anything for us.', (L) => by(L, (t) => t.waiting_on).map(([w, x]) => { const [p] = split(w), k = tk(w), y = why(x[0]).split(/(?<=[?])\s|\. /)[0].replace(/[.]$/, ''); return row(p + ' (' + cnt(x.length) + '): ' + y + (/[?]$/.test(y) ? '' : '.'), ...(k.length ? [' Ticket: ', tks(k)] : [])); }));
    tile('t-check', 'Run, being checked', 'Nothing is waiting: the pictures of every test that ran are checked.', (L) => [row('Ran on SITE; we look at the pictures before the result goes into the test run. Most of them are in: ' + areas(L) + '.')]);
    tile('t-wait', 'Waiting for Staging', 'No test waits for Staging.', (L) => by(L, (t) => split(t.waiting_on)[0]).map(([p, x]) => { const k = [...new Set(x.flatMap((t) => tk(t.waiting_on)))]; return row((p || 'A developer') + ' has to put FEATURE on Staging first; then we run these ' + cnt(x.length) + ' there.', ...(k.length ? [' Ticket: ', tks(k)] : [])); }));
    dash.draw('jiraread', (el) => { const d = dash.data('alldefects'); if (d.status !== 'ok') return; const at = d.data.map((k) => k.read_at).filter(Boolean).sort().pop(); el.textContent = at ? 'The statuses are as they stood in Jira on ' + CA(at) + '. A later change in Jira shows here after the next refresh.' : ''; });
    const fixed = (k) => /qa complete|testing stage|done|closed|released|ready for production/i.test(k.status || ''), retest = (k) => /^(ready for qa|testing qa)$/i.test(String(k.status || '').trim());
    const step = (k) => fixed(k) ? 'fixed, our retest passed' : /\(fix seen on /.test(k.summary || '') ? 'with ' + (k.who || 'a developer') + ' in Jira' : retest(k) ? 'the fix is ready, our retest is next (Bilal - QA Lead)' : 'with ' + (k.who || 'a developer') + ': ' + ({'code review': 'the fix is written, another developer checks it now', 'in progress': 'being fixed now', 'ready to fix': 'next in line to be fixed'}[String(k.status || '').toLowerCase()] || 'not started yet');
    const live = (L) => L.filter((k) => !/obsolete|duplicate/i.test(k.status || '')); const name = (k) => String(k.summary || '').replace(/^FEATURE\s*[-–]\s*/, '');
    const dt = (key, src, pick, none, head) => dash.draw(key, (el) => { const d = dash.data(src); if (d.status !== 'ok') return; const L = live(d.data).filter(pick); if (!L.length) { el.replaceChildren(row(none)); return; } el.replaceChildren(row(head), ...(L.length <= 9 ? L.map((k) => row(tks([k.ticket]), ' ' + name(k) + ' (' + step(k) + ')')) : [row(tks(L.map((k) => k.ticket)))])); });
    for (const [p, src, where] of [['d', 'tickets', 'in the current run'], ['a', 'alldefects', 'since testing began, in every run']]) {
      dt('t-' + p + '-all', src, () => true, 'No FEATURE defect was reported ' + where + '.', 'FEATURE defects we reported ' + where + ':');
      dt('t-' + p + '-fixed', src, fixed, 'No fix has been retested yet.', 'Fixed, and our retest passed:');
      dt('t-' + p + '-left', src, (k) => !fixed(k), 'Nothing is left to fix.', 'Not finished yet:'); }
  }
  /* tiles:end */
"""
JS = JS.replace('SITE', a.site).replace('FEATURE', a.feature); k = s.index("  dash.draw('left', (el) => {"); s = s[:k] + JS + s[k:]
CSS = """/* tiles-css:start */
.bt .tl+.tl{margin-top:4px}
.bt .tl a{color:inherit;text-decoration:underline}
.bt .kpi.more{position:relative;cursor:help;padding-bottom:10px}
.bt .kpi.more .l{text-decoration:underline dotted;text-underline-offset:4px}
.bt .kpi.more .s{display:none;position:absolute;z-index:40;top:100%;left:0;margin:0;box-sizing:border-box;width:100%;padding:12px 14px;background:var(--color-panel);color:var(--color-fg);border:1px solid var(--color-border-line);border-top:4px solid var(--k);border-radius:8px;box-shadow:0 10px 32px rgba(0,0,0,.28);font-size:13px;line-height:1.45;cursor:auto}
.bt .kpi.more:hover .s,.bt .kpi.more:focus-visible .s,.bt .kpi.more:has(:focus-visible) .s{display:block}
.bt .kpis:hover .kpi.more:not(:hover) .s{display:none}
.bt .now h2{font-size:20px;margin:0 0 4px}
.bt .now p{margin:0}
.bt .now .pill{font-size:15px}
@media(hover:none){.bt .kpi.more .s,.bt .kpis:hover .kpi.more:not(:hover) .s{display:block;position:static;margin-top:8px;box-shadow:none}}
/* tiles-css:end */"""
s = re.sub(r'/\* tiles-css:start \*/.*?/\* tiles-css:end \*/\n', '', s, flags=re.S); s = s.replace('\n.bt .tl+.tl{margin-top:4px}\n.bt .tl a{color:inherit;text-decoration:underline}', '', 1) if '/* tiles-css' not in s else s
k = s.index('</style>', s.index('.bt .now{')); s = s[:k] + CSS + '\n' + s[k:]
json.dump({'text': s}, open(a.doc, 'w'), ensure_ascii=False); print(a.doc, 'tiles:', [n for n in TILES.values() if f'data-draw="{n}"' in s])
