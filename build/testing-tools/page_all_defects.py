#!/usr/bin/env python3
"""page_all_defects.py — puts the block "All defects of this feature so far" (reported / fixed / still to be fixed, with bar and list) under the block "Defects: reported, fixed, still to be fixed" of a testing status page (QA lead 29 Dec 2026). Data: all-defects.csv from feature_defects.py, dataset "alldefects".
Usage: page_all_defects.py <index.json {"text": page}> "<Feature>" "<heading of the block above, e.g. Defects found on Staging: ...>" """
import json, re, sys
p, F, H1 = sys.argv[1:4]; d = json.load(open(p)); h = d['text']
if 'id="alldefects"' in h: sys.exit('already there')
i = h.index('id="defects"'); e = h.index('</section>', i) + len('</section>'); s = h[h.rindex('<section', 0, i):e]
h = h[:i] + re.sub(r'<h2>[^<]*</h2>', f'<h2>{H1}</h2>', h[i:e], count=1) + f'''

  <section class="card big" id="alldefects" data-embeddable>
    <h2>All {F} defects since testing began: reported, fixed, still to be fixed</h2>
    <div class="ov" data-draw="alldefbar" data-source="alldefs" role="img" aria-label="Share of all {F} defects that are fixed, waiting for our retest, or with the developer"></div>
    <div class="kpis">
      <div class="kpi k-todo"><div class="n" data-draw="alldef-all" data-source="alldefs" data-field="n" data-where="kind=Reported">—</div><div class="l">Reported in total</div><div class="s">Every {F} defect ever reported from this testing, on every site and in every run.</div></div>
      <div class="kpi k-pass"><div class="n" data-draw="alldef-fixed" data-source="alldefs" data-field="n" data-where="kind=Fixed">—</div><div class="l">Fixed until now</div><div class="s">The fix was retested and works.</div></div>
      <div class="kpi k-fail"><div class="n" data-draw="alldef-left" data-source="alldefs" data-field="n" data-where="kind=Pending">—</div><div class="l">Still to be fixed</div><div class="s" data-draw="alldef-split" data-source="alldefs">Not confirmed as fixed yet.</div></div>
    </div>
    <details><summary>Show the list</summary>
      <div class="tw"><table data-source="alldefects" data-row-key="ticket">
        <thead><tr><th data-field="ticket">Ticket</th><th data-field="summary">What is wrong</th><th data-field="reported">Reported on</th><th data-field="status">Status in Jira</th><th data-field="state">State</th></tr></thead>
        <tbody data-draw="alldefrows"></tbody>
      </table></div>
    </details>
  </section>''' + h[e:]
a = h.index("dash.calc('ticketTests'")
h = h[:a] + """dash.calc('alldefs', {inputs: ['alldefects'], title: 'All defects so far', description: 'Fixed = passed our retest. Pending = everything else: waiting for our retest or with the developer.',
    fn: (all) => { const c = (s) => all.filter((k) => k.state === s).length; const n = all.length, fixed = c('Fixed'); return [{kind: 'Reported', n}, {kind: 'Fixed', n: fixed}, {kind: 'Pending', n: n - fixed}, {kind: 'Waiting for our retest', n: c('Waiting for our retest')}, {kind: 'With the developer', n: c('With the developer')}]; }});
  """ + h[a:]
b = h.index("dash.draw('defbar'"); t = h[b:]; end = t.index('\n  });') + len('\n  });'); bar = t[:end]
extra = ''.join('\n  ' + x for x in ["num('alldef-all', 'alldefs', (r) => dn(r, 'Reported'));", "num('alldef-fixed', 'alldefs', (r) => dn(r, 'Fixed'));", "num('alldef-left', 'alldefs', (r) => dn(r, 'Pending'));",
 "dash.draw('alldef-split', (el) => { const d = dash.data('alldefs'); if (d.status !== 'ok') return; const a = dn(d.data, 'With the developer'), b = dn(d.data, 'Waiting for our retest'); el.textContent = a + b === 0 ? 'Nothing is left to fix.' : a + ' with the developer, ' + b + ' waiting for our retest.'; });",
 bar.replace("'defbar'", "'alldefbar'").replace("dash.data('defects')", "dash.data('alldefs')"),
 "dash.draw('alldefrows', (el) => { const d = dash.data('alldefects'); if (d.status !== 'ok') return; el.replaceChildren(...d.data.map((k) => { const r = document.createElement('tr'); const c = (v) => { const x = document.createElement('td'); x.textContent = v || ''; r.appendChild(x); return x; }; const t = c(''); if (/^https:\\/\\//.test(k.link || '')) { const l = document.createElement('a'); l.href = k.link; l.target = '_blank'; l.rel = 'noopener'; l.textContent = k.ticket; t.appendChild(l); } else t.textContent = k.ticket; c(k.summary); c(k.reported); c(k.status); c(k.state); return r; })); });"])
h = h[:b + end] + extra + h[b + end:]
d['text'] = h; json.dump(d, open(p, 'w')); print('block added,', len(h), 'characters'); print(bar[:700])
