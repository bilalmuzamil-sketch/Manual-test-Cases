#!/usr/bin/env python3
"""page_people.py <in.html> <out.html> [--waiting] — 30 Dec 2026 (QA lead, Rule 167): makes a status page's files/index.html say WHO everywhere: defect blocks ("9 with Nikola - Developer"), defect lists, state labels ("Waiting for Nikola - Developer"), a "With whom" column; --waiting also: the people table counts every test that is not passed (nothing is hidden) and a table of what was already answered (datasets/closed). Needs the column `who` in tickets.csv and all-defects.csv. Every replacement must fit exactly once or it stops."""
import re, sys
s = open(sys.argv[1]).read(); W = '--waiting' in sys.argv
def one(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
OWN = "const own = (L) => { const m = new Map(); for (const k of L) { const w = k.who || 'a developer'; m.set(w, (m.get(w) || 0) + 1); } return [...m].map(([w, c]) => c + ' with ' + w).join(', ') || 'None with a developer'; };"
R = "' waiting for our retest (Bilal - QA Lead).'"
one("const n = tickets.length; return [{kind: 'Reported', n}", "const n = tickets.length; " + OWN + " const dev = tickets.filter((k) => !/qa complete|done|closed|released|ready for production/.test(s(k)) && !/^(ready for qa|testing qa|in testing)$/.test(s(k).trim())); return [{kind: 'Split', n: n - fixed, text: own(dev) + ', ' + retest + " + R + "}, {kind: 'Reported', n}")
one("const n = all.length, fixed = c('Fixed'); return [{kind: 'Reported', n}", "const n = all.length, fixed = c('Fixed'); " + OWN + " return [{kind: 'Split', n: n - fixed, text: own(all.filter((k) => k.state === 'With the developer')) + ', ' + c('Waiting for our retest') + " + R + "}, {kind: 'Reported', n}")
one("a + ' with the developer, ' + b + ' waiting for our retest.'", "d.data.find((x) => x.kind === 'Split').text", 2)
one("hover(el, s, k + ': ' + n + ' of ' + tot)", "hover(el, s, k === 'With the developer' ? d.data.find((x) => x.kind === 'Split').text : k + ': ' + n + ' of ' + tot)", 2)
one("c(k.status); c(k.state); return r;", "c(k.status); c(k.state === 'With the developer' ? 'With ' + (k.who || 'a developer') : k.state === 'Waiting for our retest' ? 'Waiting for our retest: ' + (k.who || 'Bilal - QA Lead') : k.state); return r;")
one("status: k.status, link: k.link, tests:", "status: k.status, link: k.link, who: /qa complete|done|closed|released|ready for production/i.test(k.status || '') ? 'Fixed, nobody has to do anything' : (k.who || 'a developer'), tests:")
one('<th data-field="status">Status</th><th data-field="tests">Tests waiting</th>', '<th data-field="status">Status</th><th data-field="who">With whom it is now</th><th data-field="tests">Tests waiting</th>')
one("cell(tr, r.status); cell(tr, r.tests);", "cell(tr, r.status); cell(tr, r.who); cell(tr, r.tests);")
i = s.index("dash.draw('tickets'"); j = s.index("dash.draw('all'"); t = s[i:j]; s = s[:i] + t.replace('colSpan = 4', 'colSpan = 5') + s[j:]
m = re.search(r"const stat = \(r\) => \{.*?return s; \};", s); assert m
s = s.replace(m[0], "const who = (r) => { const w = String(r.waiting_on || ''); const i = w.indexOf(': '); return i > 0 && / - /.test(w.slice(0, i)) ? w.slice(0, i) : ''; };\n  const stat = (r) => { const s = document.createElement('span'); const p = pill(r.state); const w = who(r); if (r.state === 'Waiting for a colleague' && w) p.textContent = 'Waiting for ' + w; s.append(p); if (r.ticket) s.append(': ', tlink(r.ticket)); if (w && r.state !== 'Waiting for a colleague') s.append(r.ticket ? ', with ' + w : ': ' + w); return s; };")
if W:
    one("if (t.state !== 'Waiting for a colleague') continue; const w = String(t.waiting_on || '');", "if (t.state === 'Passed' || !t.waiting_on) continue; const w = String(t.waiting_on);")
    one("""description: 'Tests in state "Waiting for a colleague", grouped by the person and what is needed from them ("Name: what is needed" in waiting_on).'""", """description: 'Every test that has not passed, grouped by the person with the department and what is needed ("Name - Department: what is needed" in waiting_on).'""")
    one("Each row is one thing we need from one person before those tests can be finished.", "Every test that has not passed is counted here, with the person, the department and what is needed. Nothing is left out.")
    one("t.state !== 'Passed' && t.state !== 'Not run yet')", "t.state !== 'Passed' && (t.state !== 'Not run yet' || t.waiting_on))"); one("tests simply not run yet are left out.", "a test simply not run yet stands here only when it waits for a day or a person.")
    one("['Failed', 'Blocked', 'Waiting for a colleague', 'Waiting for Staging'].indexOf(a.state) - ['Failed', 'Blocked', 'Waiting for a colleague', 'Waiting for Staging'].indexOf(b.state)", "['Failed', 'Blocked', 'Waiting for a colleague', 'Not run yet', 'Waiting for Staging'].indexOf(a.state) - ['Failed', 'Blocked', 'Waiting for a colleague', 'Not run yet', 'Waiting for Staging'].indexOf(b.state)")
    def sub(name, label, state, before):
        global s; m = re.search(r'(<div class="l">' + re.escape(label) + r'</div>)<div class="s">(.*?)</div>', s); assert m, label
        s = s.replace(m[0], m[1] + f'<div class="s" data-draw="{name}" data-source="tests">{m[2]}</div>')
        return f"  dash.draw('{name}', (el) => {{ const d = dash.data('tests'); if (d.status !== 'ok') return; const m = new Map(); for (const t of d.data) if (t.state === '{state}') {{ const w = who(t) || 'nobody named'; m.set(w, (m.get(w) || 0) + 1); }} if (m.size) el.textContent = '{before}' + [...m].map(([w, c]) => c + ' with ' + w).join(', ') + '.'; }});\n"
    D = sub('sub-portal', 'Waiting for a colleague', 'Waiting for a colleague', 'We cannot finish these on our own: ') + sub('sub-fail', 'Failed, waiting on a fix', 'Failed', 'Does not work as the test says: ') + sub('sub-stg', 'Waiting for Staging', 'Waiting for Staging', 'They run once the report is on Staging: ')
    one("  dash.draw('people',", D + "  dash.draw('closed', (el) => { const d = dash.data('closed'); if (d.status !== 'ok') return; el.replaceChildren(...d.data.map((r) => { const tr = document.createElement('tr'); tr.dataset.key = r.need; for (const k of ['who', 'need', 'tests', 'closed_on', 'outcome']) cell(tr, r[k]); return tr; })); });\n  dash.draw('people',")
    i = s.index('<section class="card" id="people"'); j = s.index('</section>', i) + len('</section>')
    s = s[:j] + """

  <section class="card" id="closed" data-embeddable>
    <h2>What we waited for before, and what came of it</h2>
    <p class="sub">Rows that are no longer in the table above move here, so nothing disappears.</p>
    <div class="tw"><table data-source="closed" data-row-key="need">
      <thead><tr><th data-field="who">Who</th><th data-field="need">What we needed</th><th data-field="tests">Tests that waited</th><th data-field="closed_on">Closed on</th><th data-field="outcome">What came of it</th></tr></thead>
      <tbody data-draw="closed"></tbody>
    </table></div>
  </section>""" + s[j:]
open(sys.argv[2], 'w').write(s); print('ok', len(s))
