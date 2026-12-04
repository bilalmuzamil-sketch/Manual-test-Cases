// p114_picker.mjs — 4 Dec 2026, run 66 334078: the New part sale Customer picker answered "No results" for "CT-V10-11 Customer 4504" twice (p106, p111).
// Positive control and variants: a long-standing customer ("Abbey"), a partial name ("CT-V10"), the number alone ("4504"); records the search request the picker sends.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p114/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); });
const reqs = []; p.on('response', async (r) => { if (/customers|companies|search/i.test(r.url()) && /api/.test(r.url())) { let n = null; try { const j = await r.json(); const c = j?.data?.collection || j?.data; n = Array.isArray(c) ? c.length : null; } catch {} reqs.push([r.status(), r.url().replace(/^https:\/\/[^/]+/, '').slice(0, 160), n]); } });
await p.goto(`https://${s.HOST}/parts/part-sales`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); await p.getByRole('button', { name: /New Part Sale/i }).first().click(); await p.waitForTimeout(2500);
const f = p.locator('.q-dialog:visible').last().locator('.q-field').first();
for (const q of ['Abbey', 'CT-V10', '4504', 'Customer 4504']) { await f.click(); await p.waitForTimeout(500); await p.keyboard.press('Control+A'); await p.keyboard.press('Backspace'); reqs.length = 0; await p.keyboard.type(q, { delay: 90 }); await p.waitForTimeout(5000); o[q] = { opts: (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).slice(0, 5), reqs: reqs.slice(-4) }; await s.shot('picker-' + q.replace(/\W+/g, '_')); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
