// p116_oldloc.mjs — 10 Dec 2026, Bill To 296631: look in EVERY location of qb1 for a Complete work order that already has an invoice (Chris Ward's
// "old data"). Read-only. Output /tmp/claude-0/p116.json.
import { session, view } from './btapi.mjs'; import fs from 'fs';
const a0 = await session(); const locs = (await a0.call('/api/workplaces')).j?.data?.collection || (await a0.call('/api/locations')).j?.data?.collection || []; const out = { locs: locs.map((l) => [l.id, l.name]), hits: [] };
for (const [lid, lname] of out.locs) { const a = await session('admin', lid); let n = 0;
  for (let pg = 1; pg <= 20; pg++) { const r = await a.call(`/api/work-orders?pagination[rowsPerPage]=100&pagination[page]=${pg}&filters[0][field]=status&filters[0][value]=complete&search=&showMyWorkOrders=0`); const L = r.j?.data?.work_orders || []; if (!L.length) break;
    for (const w of L.filter((x) => x.status === 'complete')) { n++; if (w.invoicedDate) { const v = await view(a, w.id); out.hits.push({ loc: lname, id: w.id, number: w.number, cust: w.companyName, invoicedDate: w.invoicedDate, inv: v.invoice_id, invStatus: v.invoice_status, bill: v.bill_to_company_name }); } } }
  console.log(lname, 'complete', n, 'hits', out.hits.length); }
fs.writeFileSync('/tmp/claude-0/p116.json', JSON.stringify(out, null, 1)); console.log(JSON.stringify(out.hits.slice(0, 10), null, 1).slice(0, 2000)); process.exit(0);
