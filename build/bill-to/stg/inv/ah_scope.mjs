// ah_scope.mjs — 16 Dec 2026: read-only. Did the Lethbridge invoices of Bill To tests 17 reach AccountingHub on Staging, does x-location-id scope the list,
// and which locations does AccountingHub hold invoices for? Same call the AccountingHub Invoices screen makes (/api/accounting/invoices, paged).
import { session } from '../stgapi.mjs';
const LE = 'f8a8b802-7780-4b16-bf10-343caeb616b2', HD = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
const want = (process.env.WANT || '44138,44140,44141,44222').split(',');
for (const [nm, loc] of [['Lethbridge', LE], ['HeavyDuty', HD]]) {
  const a = await session('admin', loc); const all = []; let st;
  for (let p = 1; p <= 120; p++) { const r = await a.call(`/api/accounting/invoices?per_page=100&page=${p}&source%5B%5D=shopview&with_options=1`); st = r.status; const L = r.j?.invoices || r.j?.data?.invoices || []; if (p === 1) console.log(nm, 'status', r.status, 'meta', JSON.stringify(r.j?.meta || r.j?.pagination || Object.keys(r.j || {})).slice(0, 300), 'keys', Object.keys(L[0] || {}).join(',').slice(0, 400)); all.push(...L); if (L.length < 100) break; }
  const locs = {}; for (const i of all) { const k = i.location_name || i.location?.name || i.location_id || i.workplace_id || '?'; locs[k] = (locs[k] || 0) + 1; }
  console.log(nm, 'total', all.length, 'by location', JSON.stringify(locs).slice(0, 500));
  const pre = {}; for (const i of all) { const k = String(i.invoice_number || '').replace(/\d+$/, ''); pre[k] = (pre[k] || 0) + 1; } console.log(nm, 'prefixes', JSON.stringify(pre));
  all.sort((x, y) => String(y.created_at || y.invoice_date || '').localeCompare(String(x.created_at || x.invoice_date || '')));
  for (const i of all.slice(0, 6)) console.log('  newest', i.invoice_number, '|', i.customer_name, '|', i.invoice_date, '|', i.created_at, '|', i.location_name || i.location_id || '');
  for (const w of want) console.log('  WANT', w, JSON.stringify(all.filter((i) => String(i.invoice_number || '').endsWith(w)).map((i) => [i.invoice_number, i.customer_name, i.total, i.created_at, i.location_name || i.location_id])));
}
process.exit(0);
