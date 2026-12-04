// p116_qbreport.mjs — 4 Dec 2026, run 66 333935: is invoice S36781-19698 (created ~12:00 UTC, QuickBooks NOT connected — Settings shows "Connect to QuickBooks")
// in the QB Unexported report? The screen loads 62 of 235 rows, so the report's own call is captured and re-asked for every page.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p116/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const o = { calls: [] };
p.on('request', (q) => { if (/api/.test(q.url()) && /unexport|quickbooks|qb/i.test(q.url())) o.calls.push(q.method() + ' ' + q.url().replace(/^https:\/\/[^/]+/, '')); });
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); });
await p.goto(`https://${s.HOST}/reports/unexported-items`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000);
const api = s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'); const first = o.calls.find((c) => /^GET/.test(c));
if (first) { const path = first.slice(4); const base = path.replace(/([?&])(page|pagination\[page\]|per_page|pagination\[rowsPerPage\]|limit)=[^&]*/g, '$1').replace(/[?&]+$/, ''); o.base = base; const all = [];
  for (let pg = 1; pg <= 15; pg++) { const sep = base.includes('?') ? '&' : '?'; const r = await p.evaluate(async (u) => { const x = await fetch(u, { credentials: 'include', headers: { accept: 'application/json' } }); return { s: x.status, t: await x.text() }; }, `https://${api}${base}${sep}page=${pg}&pagination[page]=${pg}&per_page=100&pagination[rowsPerPage]=100`); const hit = r.t.includes('19698'); all.push([pg, r.s, r.t.length, hit]); if (hit) { const i = r.t.indexOf('19698'); o.snippet = r.t.slice(Math.max(0, i - 300), i + 300); break; } if (r.s !== 200 || r.t.length < 200) break; }
  o.pages = all; }
o.pic = await s.shot('qb-report'); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await s.close(); process.exit(0);
