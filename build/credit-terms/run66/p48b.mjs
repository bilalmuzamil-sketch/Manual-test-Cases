// p48_counts.mjs — 4 Dec 2026, run 66 "Counts and due dates" preview tests: 333995–334007, 334010, 334011. Rule 125: the browser runs on the location's own zone (TZID=America/Edmonton,
// the zone South Dallas is set to) and the match is proved first (app's stored zone == browser zone; the Finance tab's default Invoice Date == today on that zone).
// One ready work order per term (invlib); each date is typed into "Invoice Date" and the preview's Due date is read and photographed. No invoice is created.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import { INV } from './invlib.mjs'; import fs from 'fs';
const OUT = new URL('./p48b/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const c = CT(s); const iv = INV(s); const o = {}; const T = String(Date.now() % 10000).padStart(4, '0');
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
o.tz = await p.evaluate(() => ({ app: JSON.parse(localStorage.getItem('timezone') || 'null'), browser: Intl.DateTimeFormat().resolvedOptions().timeZone, now: new Date().toString() }));
const wos = {}; const woFor = async (term, kind, n) => { if (wos[term]) return wos[term]; if (kind) await c.create(term, kind, n); const w = await iv.readyWO(`ZZ CT Cnt ${term} ${T}`, term, 0); wos[term] = w; return w; };
const preview = async (w, dates, tag) => { await p.goto(`https://${s.HOST}/workorders/${w.woId}/finance`, { waitUntil: 'domcontentloaded' }); await p.locator('input[aria-label="Invoice Date"]').first().waitFor({ timeout: 60000 }); await p.waitForTimeout(3000); const out = []; const box = p.locator('input[aria-label="Invoice Date"]').first(); out.push({ default: await box.inputValue() });
  for (const d of dates) { await box.click(); await box.fill(d); await box.press('Enter').catch(() => {}); await p.waitForTimeout(2500); await p.keyboard.press('Escape'); await p.waitForTimeout(1500); const txt = (await p.locator('main').innerText()).replace(/\s+/g, ' '); const m = txt.match(/Invoice date: (\w+ \d+, \d{4}) Due date: (\w+ \d+, \d{4})/); const terms = (txt.match(/Terms (.{1,40}?) WORK PERFORMED/) || [])[1]; const pic = await s.shot(`${tag}-${d.replace(/\//g, '')}`); out.push({ typed: d, inv: m?.[1], due: m?.[2], terms, pic }); }
  return out; };
const run = async (k, f) => { const r = {}; try { await f(r); } catch (e) { r.ERR = String(e).slice(0, 300); r.errPic = await s.shot(k + '-error'); } o[k] = r; save(); console.log(k, JSON.stringify(r, (key, v) => key === 'pic' ? undefined : v).slice(0, 700)); };
await run('333996', async (r) => { r.p = await preview(await woFor('ZZ A Net 10'), ['10/05/2026', '10/25/2026'], '996'); });
await run('334011', async (r) => { r.cod = await preview(await woFor('COD'), ['10/05/2026'], '011-cod'); r.dor = await preview(await woFor('Due on Receipt'), ['10/05/2026'], '011-dor'); });
o.wos = Object.fromEntries(Object.entries(wos).map(([k, v]) => [k, v.number])); save(); await s.close(); process.exit(0);
