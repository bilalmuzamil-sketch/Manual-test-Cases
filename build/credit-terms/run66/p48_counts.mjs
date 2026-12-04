// p48_counts.mjs — 4 Dec 2026, run 66 "Counts and due dates" preview tests: 333995–334007, 334010, 334011. Rule 125: the browser runs on the location's own zone (TZID=America/Edmonton,
// the zone South Dallas is set to) and the match is proved first (app's stored zone == browser zone; the Finance tab's default Invoice Date == today on that zone).
// One ready work order per term (invlib); each date is typed into "Invoice Date" and the preview's Due date is read and photographed. No invoice is created.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import { INV } from './invlib.mjs'; import fs from 'fs';
const OUT = new URL('./p48/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const c = CT(s); const iv = INV(s); const o = {}; const T = String(Date.now() % 10000).padStart(4, '0');
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
o.tz = await p.evaluate(() => ({ app: JSON.parse(localStorage.getItem('timezone') || 'null'), browser: Intl.DateTimeFormat().resolvedOptions().timeZone, now: new Date().toString() }));
const wos = {}; const woFor = async (term, kind, n) => { if (wos[term]) return wos[term]; if (kind) await c.create(term, kind, n); const w = await iv.readyWO(`ZZ CT Cnt ${term} ${T}`, term, 0); wos[term] = w; return w; };
const preview = async (w, dates, tag) => { await p.goto(`https://${s.HOST}/workorders/${w.woId}/finance`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); const out = []; const box = p.locator('input[aria-label="Invoice Date"]').first(); out.push({ default: await box.inputValue() });
  for (const d of dates) { await box.click(); await box.fill(d); await box.press('Enter').catch(() => {}); await p.waitForTimeout(2500); await p.keyboard.press('Escape'); await p.waitForTimeout(1500); const txt = (await p.locator('main').innerText()).replace(/\s+/g, ' '); const m = txt.match(/Invoice date: (\w+ \d+, \d{4}) Due date: (\w+ \d+, \d{4})/); const terms = (txt.match(/Terms (.{1,40}?) WORK PERFORMED/) || [])[1]; const pic = await s.shot(`${tag}-${d.replace(/\//g, '')}`); out.push({ typed: d, inv: m?.[1], due: m?.[2], terms, pic }); }
  return out; };
const run = async (k, f) => { const r = {}; try { await f(r); } catch (e) { r.ERR = String(e).slice(0, 300); r.errPic = await s.shot(k + '-error'); } o[k] = r; save(); console.log(k, JSON.stringify(r, (key, v) => key === 'pic' ? undefined : v).slice(0, 700)); };
await run('333995', async (r) => { r.p = await preview(await woFor('Net 30'), ['10/05/2026'], '995'); });
await run('333996', async (r) => { r.p = await preview(await woFor('ZZ A Net 10'), ['10/05/2026', '10/25/2026'], '996'); });
await run('333997', async (r) => { r.p = await preview(await woFor('ZZ Day 10'), ['10/05/2026', '10/28/2026', '10/10/2026'], '997'); });
await run('333998', async (r) => { r.p = await preview(await woFor('ZZ Day 31'), ['10/05/2026', '03/15/2027', '05/15/2027', '08/15/2027', '11/15/2027'], '998'); });
await run('333999', async (r) => { r.p31 = await preview(await woFor('ZZ Day 31'), ['01/20/2027'], '999-31'); r.p30 = await preview(await woFor(`ZZ Day 30 ${T}`, 'day', 30), ['01/20/2027'], '999-30'); r.p29 = await preview(await woFor(`ZZ Day 29 ${T}`, 'day', 29), ['01/20/2027'], '999-29'); });
await run('334000', async (r) => { r.p = await preview(await woFor('ZZ Day 31'), ['01/20/2028', '01/31/2028'], '000'); });
await run('334001', async (r) => { r.p28 = await preview(await woFor(`ZZ Day 28 ${T}`, 'day', 28), ['01/20/2027'], '001-28'); r.p29 = await preview(await woFor(`ZZ Day 29 ${T}`, 'day', 29), ['01/20/2027', '01/20/2028'], '001-29'); });
await run('334002', async (r) => { r.p = await preview(await woFor('ZZ Day 10'), ['12/15/2026', '12/31/2026'], '002'); });
await run('334003', async (r) => { r.p = await preview(await woFor(`ZZ Day 1 ${T}`, 'day', 1), ['10/01/2026', '10/31/2026'], '003'); });
await run('334004', async (r) => { r.p = await preview(await woFor('Net 30'), ['01/31/2027', '02/01/2027'], '004'); });
await run('334005', async (r) => { r.p1 = await preview(await woFor('ZZ Net 1'), ['10/31/2026', '12/31/2026'], '005-1'); r.p365 = await preview(await woFor('ZZ Net 365'), ['10/05/2026', '02/01/2028'], '005-365'); });
await run('334006', async (r) => { r.p = await preview(await woFor('Net 30'), ['03/01/2027', '02/20/2027'], '006'); });
await run('334007', async (r) => { r.p = await preview(await woFor('Net 30'), ['10/20/2026'], '007'); });
await run('334010', async (r) => { r.p = await preview(await woFor('ZZ Day 10'), ['10/05/2026', '11/12/2026', '01/31/2027'], '010'); });
await run('334011', async (r) => { r.cod = await preview(await woFor('COD'), ['10/05/2026'], '011-cod'); r.dor = await preview(await woFor('Due on Receipt'), ['10/05/2026'], '011-dor'); });
o.wos = Object.fromEntries(Object.entries(wos).map(([k, v]) => [k, v.number])); save(); await s.close(); process.exit(0);
