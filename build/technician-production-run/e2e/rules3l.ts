// rules3l.ts — final round: looks that can be measured in the browser (places of the chips, gaps, colors, dark mode, menus). Anything that cannot be measured stays for a person.
import type { Ctx } from './steps.js'; import * as E from './engine.js'; import type { Verdict } from './engine.js'; import { V, allRows } from './rules3.js';
const bx = async (l: any) => { const b = await l.boundingBox().catch(() => null); return b ? [[b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round)] : []; };
const nums = (s: string) => (s.match(/\d+/g) || []).map(Number);
const MINE = /^(The (?:shop supplies, the invoice fee|chips (?:sit on their own|are still under)|gap is 24|filter chips sit in one row|title, the tabs|chips that did not|"Not clocked" tag shows)|No chip is hidden|All six chips|TP-\S+ Ana's \+0\.50|The app turns dark|My Timesheets does not open|The (?:phone menu|list of locations) opens|The Reports menu opens and lists)/;
export async function looks3(x: Ctx, line: string): Promise<Verdict | null> {
  const p = x.page, X = x as any;
  if (!MINE.test(line)) return null;
  let m: RegExpMatchArray | null;
  if (/^The shop supplies, the invoice fee/.test(line)) {
    const L = x.D.wos.flatMap((w) => w.lines); const lab = L.reduce((a, l) => a + l.labor, 0), par = L.reduce((a, l) => a + l.parts * (l.qty || 1), 0);
    const who = Object.keys(x.D.staff)[0]; const r = (await allRows(p)).find((v) => v.kind === 'tech' && v.name === who); const n1 = (s = '') => Number(s.replace(/[^\d.]/g, ''));
    return V(n1(r?.cells.laborDollars) === lab && n1(r?.cells.partsInvoiced) === par, `${who}: labor ${r?.cells.laborDollars}, parts ${r?.cells.partsInvoiced}; the lines alone are $${lab.toFixed(2)} and $${par.toFixed(2)}`, r ? [r.box!] : []);
  }
  if (/^My Timesheets does not open/.test(line)) { const c = await p.locator('[data-test-id=table_my_timesheets_report], [data-test-id=card_my_timesheets_summary]').count(); return V(!c, `the address reads ${p.url().replace(/^https?:\/\/[^/]+/, '').slice(0, 60)}; the page shows "${E.norm(await p.locator('main, body').first().innerText()).slice(0, 80)}"`); }
  if (/^The phone menu opens/.test(line)) { const l = p.locator('.q-drawer, .q-dialog, .q-menu').filter({ visible: true }).last(); const t = E.norm(await l.innerText().catch(() => '')); return V(/Reports/.test(t), t.slice(0, 160), await bx(l)); }
  if (/^The list of locations opens/.test(line)) { const l = p.locator('.q-menu:visible, .q-dialog:visible').last(); const t = E.norm(await l.innerText()); return V(/TP Location-A/.test(t) && /TP Location-B/.test(t), t.slice(0, 160), await bx(l)); }
  if (/^The Reports menu opens and lists Technician Production under Performance/.test(line)) { const l = p.locator('[data-test-id=report_nav_technician_production]').filter({ visible: true }).first(); return V((await l.count()) > 0, 'the menu lists Technician Production', await bx(l)); }
  if (/^The gap is 24 pixels/.test(line)) {
    const g = await p.evaluate(() => { const v = (s: string) => [...document.querySelectorAll(s)].map((e: any) => e.getBoundingClientRect()).filter((r) => r.width > 0); const c = v('[data-test-id^=filter_chip_]'), h = v('[data-test-id=table_technician_production] thead th'); return Math.round(Math.min(...h.map((r) => r.top)) - Math.max(...c.map((r) => r.bottom))); });
    return V(Math.abs(g - 24) <= 1, `${g} px measured from the bottom of the last row of chips to the top of the column headers`);
  }
  if ((m = line.match(/^(?:The app turns dark\. )?(TP-\S+ Ana)'s \+0\.50 (is green|keeps the same green) and (TP-\S+ Ben)'s -0\.50 (?:is|the same) red/)) || (m = line.match(/^(The app turns dark)\.?$/))) {
    const dark = await p.evaluate(() => document.body.classList.contains('body--dark')); if (m[1] === 'The app turns dark') return V(dark, dark ? 'the app is in dark mode' : 'not dark');
    const g = await E.grid(p); const a = g.find((r) => r.name === m![1]), b = g.find((r) => r.name === m![3]); const ca = a?.color?.hrsProfit || '', cb = b?.color?.hrsProfit || ''; const [r1, g1, b1] = nums(ca), [r2, g2, b2] = nums(cb);
    const col = g1 > r1 + 40 && g1 > b1 + 15 && r2 > g2 + 60 && r2 > b2 + 60; const first = /is green/.test(m[2]); if (first) X.deltaColors = [ca, cb];
    return V(a?.cells.hrsProfit === '+0.50' && b?.cells.hrsProfit === '-0.50' && col && (first || (dark && X.deltaColors?.[0] === ca && X.deltaColors?.[1] === cb)), `Ana ${a?.cells.hrsProfit} ${ca}, Ben ${b?.cells.hrsProfit} ${cb}${first ? '' : `; in light mode ${X.deltaColors?.join(' and ')}; dark mode ${dark ? 'on' : 'off'}`}`, [a, b].filter(Boolean).map((v) => v!.boxes!.hrsProfit));
  }
  if (/^The "Not clocked" tag shows in the muted grey/.test(line)) {
    const c = await p.locator('[data-test-id=table_technician_production] tbody tr[data-row-type=line]').evaluateAll((a: any[]) => { for (const r of a) { const e = [...r.querySelectorAll('*')].find((q: any) => !q.children.length && q.textContent.trim() === 'Not clocked') as any; if (e) { const d = [...r.querySelectorAll('td')].find((q: any) => /Line/.test(q.textContent)) as any; const f = getComputedStyle(e), g = getComputedStyle(d.querySelector('*') || d); return [f.fontSize, f.color, g.fontSize, g.color]; } } return null; });
    const sum = (s: string) => nums(s).slice(0, 3).reduce((a, b) => a + b, 0);
    return c ? V(parseFloat(c[0]) < parseFloat(c[2]) && sum(c[1]) > sum(c[3]) + 60, `tag ${c[0]} ${c[1]}, row text ${c[2]} ${c[3]}`) : V(false, 'no such tag');
  }
  const G = (await p.evaluate(() => {
    const b = (e: any) => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round); };
    const c = [...document.querySelectorAll('.tp-filter-band [data-test-id^=filter_chip_], .mobile-filter-chip-row [data-test-id^=filter_chip_]')].filter((e: any) => e.offsetParent && /:/.test(e.innerText)).map((e: any) => [e.innerText.replace(/\s+/g, ' ').trim(), ...b(e)]);
    const u = c.filter((v: any, i) => c.findIndex((w: any) => w[1] === v[1] && w[2] === v[2]) === i); const t = document.querySelector('.tp-tabs');
    const ti = [...document.querySelectorAll('[data-test-id=page_technician_production_report] *')].find((e: any) => !e.children.length && e.textContent.trim() === 'Technician Production' && e.offsetParent);
    const ar = [...document.querySelectorAll('.tp-filter-band i, .tp-filter-band button')].filter((e: any) => e.offsetParent && /^chevron_(left|right)$/.test(e.textContent.trim())).length;
    return { c: u, t: t ? b(t) : null, ti: ti ? b(ti) : null, w: innerWidth, ar };
  })) as any;
  if (!G?.c || !G.t || !G.ti) return { st: 'look', seen: 'the places of the chips could not be read' };
  const lines = new Set(G.c.map((v: any) => Math.round(v[2] / 8))).size; const say = `${G.c.length} chips on ${lines} line(s), first at ${G.c[0]?.[1]} px, title at ${G.ti[0]} px, tabs end at ${G.t[3]} px, chips start at ${G.c[0]?.[2]} px, window ${G.w} px, scroll arrows ${G.ar}`;
  const below = G.c.every((v: any) => v[2] >= G.t[3] - 2);
  if (/^The chips (sit on their own|are still under)/.test(line)) return V(G.c.length === 6 && below && Math.abs(G.c[0][1] - G.ti[0]) <= 2, say);
  if (/^(No chip is hidden|All six chips)/.test(line)) return V(G.c.length === 6 && G.c.every((v: any) => v[1] >= 0 && v[3] <= G.w) && !G.ar, say);
  if (/^The filter chips sit in one row/.test(line)) return V(G.c.length === 6 && lines === 1 && below, say);
  const heads = await p.locator('[data-test-id=table_technician_production] thead th').count();
  if (/^The title, the tabs and the table stay as on a desktop/.test(line)) return V(G.t[1] > G.ti[1] && heads > 8, `title above the tabs, the table with ${heads} headings`);
  if (/^The chips that did not fit come into view/.test(line)) { const l = G.c[G.c.length - 1]; return V(!!X.chipScroll && !!l && l[3] <= G.w + 1 && /Location/.test(l[0]), `last chip "${l?.[0]}" ends at ${l?.[3]} px of ${G.w}; the row was moved ${X.chipScroll?.[2]} px`); }
  return null;
}
