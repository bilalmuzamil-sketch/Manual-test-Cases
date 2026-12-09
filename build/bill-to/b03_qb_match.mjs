// b03_qb_match.mjs — 9 Dec 2026, Bill To prep: prove the QuickBooks company in /tmp/intuit/qb-billto.json is the one Fort Worth Fleet Center (qb1) syncs to —
// names from qb1's QuickBooks customer list (GET /api/bookkeeping/integration, x-location-id Fort Worth) looked up on the QuickBooks Customers page. Read-only.
import { qaStart } from '../credit-terms/run66/qalib.mjs'; import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
process.env.QAFILE = process.env.QAFILE || '/tmp/qa-cookies/qb1-full.json';
const OUT = new URL('./b03/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = { at: new Date().toISOString() };
const s = await qaStart(OUT); const d = await s.page.evaluate(async () => { const r = await fetch('https://sv12289api.qa.shopview.com/api/bookkeeping/integration', { credentials: 'include', headers: { accept: 'application/json', 'x-location-id': 'f8a8b802-7780-4b16-bf10-343caeb616b2' } }); return (await r.json())?.data; });
const cust = d?.customers; o.custShape = Array.isArray(cust) ? 'list ' + cust.length : typeof cust; const list = Array.isArray(cust) ? cust : (cust?.collection || []);
o.sample = list.slice(0, 40).map((c) => c.DisplayName || c.displayName || c.name || c.label || JSON.stringify(c).slice(0, 60)).filter((n) => n && n.length > 4).slice(0, 8); await s.close();
const q = await qbStart(OUT, 'billto'); await q.page.goto('https://sandbox.qbo.intuit.com/app/customers', { waitUntil: 'domcontentloaded', timeout: 90000 }); await q.page.waitForTimeout(15000);
const t = await q.text(); o.qbCompany = (t.match(/Skip to Main Content (.{0,40}?) B Create/) || [])[1]; o.found = o.sample.map((n) => [n, t.includes(n)]); o.pic = await q.shot('qb-customers'); await q.close();
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); process.exit(0);
