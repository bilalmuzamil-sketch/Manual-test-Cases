// s59_ibslist.mjs — why is S2-43450 not on IBS Batch Transactions > Ready To Send? Record the page's own list call and whether it holds the invoice. Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s59/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { calls: [] };
p.on('response', async (r) => { const u = r.url(); if (/ibs/.test(u)) { let t = ''; try { t = await r.text(); } catch {} o.calls.push([r.status(), u.replace('https://api.staging.shopview.com', '').slice(0, 200), t.length, t.includes('43450'), t.slice(0, 200)]); } });
await p.goto(`https://${s.HOST}/reports/batch-transactions`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(10000);
o.rows = (await p.locator('tbody tr').allInnerTexts()).slice(0, 4).map((x) => x.replace(/\s+/g, ' ')); o.n = await p.locator('tbody tr').count(); o.pic = await s.shot('094-list');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
