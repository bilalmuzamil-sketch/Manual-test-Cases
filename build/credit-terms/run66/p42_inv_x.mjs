// p42_inv_x.mjs — 4 Dec 2026: make one invoice-ready work order for a customer on Net 30, then on its Finance tab set Invoice Date (Oct 5, 2026) and Create Invoice through the screen,
// capturing the request the page sends and what the invoice then shows (terms, due date). Closes the payment window without paying.
import { qaStart } from './qalib.mjs'; import { INV } from './invlib.mjs'; import fs from 'fs';
const OUT = new URL('./p42/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const iv = INV(s); const o = { req: [] }; const T = String(Date.now() % 10000).padStart(4, '0');
p.on('request', (r) => { if (/\/api\/(invoices|work-orders\/.*invoice)/.test(r.url()) && r.method() !== 'GET') o.req.push({ m: r.method(), u: r.url().replace(/^https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 800) }); });
try { o.wo = await iv.readyWO(`ZZ CT Inv Probe ${T}`, 'Net 30', 0); await p.goto(`https://${s.HOST}/workorders/${o.wo.woId}/finance`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); o.url = p.url(); o.fin = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 1200); o.pic1 = await s.shot('finance');
  o.inputs = await p.locator('main input:visible').evaluateAll((es) => es.map((e) => [e.getAttribute('aria-label') || e.placeholder, e.value, e.type]));
} catch (e) { o.ERR = String(e).slice(0, 400); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await s.close(); process.exit(0);
