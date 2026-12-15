// ah_newest.mjs — 15 Dec 2026: read-only. Prints AccountingHub's newest invoices (number, customer, date, created) from GET /api/accounting/invoices,
// plus whether invoice numbers given in WANT=… (comma list, trailing digits) are present anywhere. Used to tell "sync not arriving" from "script can't find it".
import { session } from './btapi.mjs';
const a = await session(); const want = (process.env.WANT || '').split(',').filter(Boolean); const hit = {}; let all = [];
for (let p = 1; p <= 80; p++) { const r = await a.call(`/api/accounting/invoices?page=${p}&per_page=100`); const L = r.j?.invoices || []; if (p === 1) console.log('status', r.status, 'keys', Object.keys(L[0] || {}).join(',')); all.push(...L); if (L.length < 100) break; }
console.log('total AH invoices read', all.length);
const num = (i) => String(i.invoice_number ?? i.number ?? i.doc_number ?? i.reference ?? '');
all.sort((x, y) => String(y.created_at || y.date || '').localeCompare(String(x.created_at || x.date || '')));
for (const i of all.slice(0, 15)) console.log(num(i), '|', i.customer_name || i.customer?.name || '', '|', i.date || '', '|', i.created_at || '');
for (const w of want) hit[w] = all.filter((i) => num(i).endsWith(w) || JSON.stringify(i).includes(w)).map(num);
console.log('WANT', JSON.stringify(hit));
