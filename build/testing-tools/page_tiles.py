#!/usr/bin/env python3
"""page_tiles.py — puts exact words under every number of the block "where every test stands" of a status page (QA lead, 30 Dec 2026, about "1 Not run yet - Still to come in this run.": "This is too vague"): which test, when, by whom, why, with ticket links; nothing open = said in words (Rule 167).
Usage: page_tiles.py <docs/index.json> --feature "Technician Production" --site "the test site"      (run again after a change of the words: replaces its own block)"""
import argparse, json, re
a = argparse.ArgumentParser(); a.add_argument('doc'); a.add_argument('--feature', required=True); a.add_argument('--site', required=True); a = a.parse_args()
s = json.load(open(a.doc))['text']; TILES = {'k-pass': 't-pass', 'k-todo': 't-todo', 'k-fail': 't-fail', 'k-block': 't-block', 'k-portal': 't-portal', 'k-wait': 't-wait'}
i = s.index('id="overall"'); j = s.index('</section>', i); b = s[i:j]
if 'data-where="state=Run, being checked"' in b: TILES['k-portal'] = 't-check'
for k, n in TILES.items(): b = re.sub(r'(<div class="kpi ' + k + r'">.*?<div class="l">[^<]*</div>)<div class="s"[^>]*>.*?</div>(</div>)', lambda m: f'{m[1]}<div class="s" data-draw="{n}" data-source="tests"></div>{m[2]}', b, count=1)
s = s[:i] + b + s[j:]; s = '\n'.join(l for l in s.split('\n') if not re.match(r"\s*dash\.draw\('sub-(fail|portal|stg)'", l))
s = re.sub(r'  /\* tiles:start \*/.*?/\* tiles:end \*/\n', '', s, flags=re.S)
JS = r"""  /* tiles:start */
  { const link = (href, t) => { const x = document.createElement('a'); x.href = href; x.textContent = t; x.target = '_blank'; x.rel = 'noopener'; return x; };
    const tk = (t) => [...new Set(String(t || '').match(/\bSV-\d+\b/g) || [])]; const tks = (L) => { const w = document.createElement('span'); L.forEach((k, i) => { if (i) w.append(', '); w.append(link('https://shopview.atlassian.net/browse/' + k, k)); }); return w; };
    const plain = (t) => String(t || '').replace(/\[([^\]]+)\]\([^)]*\)/g, '$1'); const split = (t) => { const w = plain(t).replace(/^PLANNED: /, ''); const i = w.indexOf(': '); return i > 0 ? [w.slice(0, i), w.slice(i + 2)] : ['', w]; };
    const cnt = (n) => n + (n === 1 ? ' test' : ' tests'); const test = (t) => link('https://tms.shopview.com/cases/' + encodeURIComponent(t.case), '“' + t.title + '”');
    const why = (t) => split(t.waiting_on)[1].split(/ (?:Ticket|Document|Promised in|Asked in): /)[0]; const row = (...k) => { const d = document.createElement('div'); d.className = 'tl'; d.append(...k); return d; };
    const by = (L, f) => { const m = new Map(); for (const t of L) { const k = f(t); m.set(k, [...(m.get(k) || []), t]); } return [...m].sort((x, y) => y[1].length - x[1].length); };
    const tile = (name, state, none, some) => dash.draw(name, (el) => { const d = dash.data('tests'); if (d.status !== 'ok') return; const L = d.data.filter((t) => t.state === state); el.replaceChildren(...(L.length ? some(L, d.data) : [row(none)])); });
    const each = (L) => L.map((t) => { const k = tk(t.ticket + ' ' + t.waiting_on), w = why(t); return row(test(t), w ? ': ' + w : '', ...(k.length ? [' Ticket: ', tks(k)] : [])); });
    const areas = (L) => { const A = by(L, (t) => t.area); return A.slice(0, 4).map(([k, x]) => k + ' (' + x.length + ')').join(', ') + (A.length > 4 ? ' and ' + (A.length - 4) + ' more areas' : ''); };
    tile('t-pass', 'Passed', 'No test has passed yet.', (L, all) => [row('Checked on the screen on SITE and working as the test says: ' + L.length + ' of the ' + all.length + ' FEATURE tests.')]);
    tile('t-todo', 'Not run yet', 'Nothing is left: every test that can run on SITE has run.', (L) => L.length < 4 ? each(L) : [row('Prepared, and we run them ourselves in this run. Most of them are in: ' + areas(L) + '.')]);
    tile('t-fail', 'Failed', 'No test has failed.', (L) => { const D = new Map(); for (const t of L) for (const k of tk(t.ticket)) D.set(k, (D.get(k) || 0) + 1); const P = [...new Set(L.map((t) => split(t.waiting_on)[0]).filter(Boolean))].join(' and ') || 'a developer'; return [row('Does not work as the test says. ' + P + ' has to fix ' + (D.size === 1 ? 'this defect' : 'these ' + D.size + ' defects') + ', then we test again:'), ...[...D].sort((x, y) => y[1] - x[1]).map(([k, n]) => row(tks([k]), ' (' + cnt(n) + ')')), ...([...D.values()].reduce((x, y) => x + y, 0) > L.length ? [row('Some tests wait for two of them.')] : [])]; });
    tile('t-block', 'Blocked', 'No test is blocked.', (L) => L.length < 4 ? each(L) : [row('Could not be judged. Most of them are in: ' + areas(L) + '. The reason of each is in the list below.')]);
    tile('t-portal', 'Waiting for a colleague', 'Nobody has to do anything for us.', (L) => by(L, (t) => t.waiting_on).map(([w, x]) => { const [p] = split(w), k = tk(w), y = why(x[0]).split(/(?<=[?])\s|\. /)[0].replace(/[.]$/, ''); return row(p + ' (' + cnt(x.length) + '): ' + y + (/[?]$/.test(y) ? '' : '.'), ...(k.length ? [' Ticket: ', tks(k)] : [])); }));
    tile('t-check', 'Run, being checked', 'Nothing is waiting: the pictures of every test that ran are checked.', (L) => [row('Ran on SITE; we look at the pictures before the result goes into the test run. Most of them are in: ' + areas(L) + '.')]);
    tile('t-wait', 'Waiting for Staging', 'No test waits for Staging.', (L) => by(L, (t) => split(t.waiting_on)[0]).map(([p, x]) => { const k = [...new Set(x.flatMap((t) => tk(t.waiting_on)))]; return row((p || 'A developer') + ' has to put FEATURE on Staging first; then we run these ' + cnt(x.length) + ' there.', ...(k.length ? [' Ticket: ', tks(k)] : [])); }));
  }
  /* tiles:end */
"""
JS = JS.replace('SITE', a.site).replace('FEATURE', a.feature); k = s.index("  dash.draw('left', (el) => {"); s = s[:k] + JS + s[k:]
if '.bt .tl+' not in s: assert s.count('.bt .pill.s-wait{color:#1b1400}') <= 1; m = re.search(r'\.bt\{[^}]*\}', s); s = s[:m.end()] + '\n.bt .tl+.tl{margin-top:4px}\n.bt .tl a{color:inherit;text-decoration:underline}' + s[m.end():]
json.dump({'text': s}, open(a.doc, 'w'), ensure_ascii=False); print(a.doc, 'tiles:', [n for n in TILES.values() if f'data-draw="{n}"' in s])
