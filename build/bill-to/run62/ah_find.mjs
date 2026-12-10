// ah_find.mjs — 10 Dec 2026: page through ALL AccountingHub invoices on qb1 (GET /api/accounting/invoices?page=N&per_page=100 → {invoices:[…]}; its search
// parameter is ignored) and print the ones whose work_order_number is in WO=… (comma list). Positive control: include a number known to be there. Read only.
import { session } from './btapi.mjs';
const a = await session(); const want = (process.env.WO || '').split(','); const found = {}; let n = 0, p;
for (p = 1; p <= 60; p++) { const r = await a.call(`/api/accounting/invoices?page=${p}&per_page=100`); const L = r.j?.invoices || []; n += L.length;
  for (const x of L) if (want.includes(x.work_order_number)) (found[x.work_order_number] ||= []).push([x.invoice_number, x.customer_name, x.total, x.status, x.invoice_date?.slice(0, 10)]); if (L.length < 100) break; }
console.log(JSON.stringify({ pages: p, invoices: n, found }, null, 1)); process.exit(0);
