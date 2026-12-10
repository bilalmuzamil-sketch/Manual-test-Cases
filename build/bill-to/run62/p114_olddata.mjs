// p114_olddata.mjs — 10 Dec 2026, Bill To 296631 (Chris Ward, question 42): find "old data" on qb1 — a COMPLETE work order whose invoice is Sent or
// Paid (made before Create Invoice marked work orders Invoiced). Read-only: pages the work order list (status complete), views each, keeps those with
// an invoice. Output /tmp/claude-0/p114.json.
import { session, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const out = { pages: 0, complete: 0, hits: [] };
for (let pg = 1; pg <= 40 && out.hits.length < 8; pg++) {
  const r = await a.call(`/api/work-orders?pagination[rowsPerPage]=100&pagination[page]=${pg}&filters[0][field]=status&filters[0][value]=complete&search=&showMyWorkOrders=0`); const L = r.j?.data?.work_orders || []; out.pages = pg; if (!L.length) break;
  for (const w of L.filter((x) => x.status === 'complete')) { out.complete++; const v = await view(a, w.id); if (v.invoice_id || v.invoice?.id || v.invoice_status) out.hits.push({ id: w.id, number: w.number, cust: w.companyName, inv: v.invoice_id || v.invoice?.id, invStatus: v.invoice_status || v.invoice?.status, bill: v.bill_to_company_name, invoicedDate: w.invoicedDate });
    if (out.hits.length >= 8) break; }
  console.log('page', pg, 'complete so far', out.complete, 'hits', out.hits.length); }
fs.writeFileSync('/tmp/claude-0/p114.json', JSON.stringify(out, null, 1)); console.log(JSON.stringify(out.hits, null, 1).slice(0, 2500)); process.exit(0);
