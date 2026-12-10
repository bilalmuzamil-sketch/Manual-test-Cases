// p28_billing.mjs — 10 Dec 2026, Bill To run 62 section 9 (296740, 296745): find existing contacts on qb1 whose Department is Billing (older data — the
// contact window has no Department control on this build). Pages the customer list and reads each customer's contacts. Read-only. Output p28/out.json.
import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); fs.mkdirSync('p28', { recursive: true }); const hits = []; let n = 0, first = null;
for (let page = 1; page < 60 && hits.length < 12; page++) { const r = await a.call(`/api/customers?per_page=100&page=${page}`); const L = r.j?.data?.collection || []; if (!L.length) break;
  for (let i = 0; i < L.length; i += 10) { await Promise.all(L.slice(i, i + 10).map(async (c) => { const cr = await a.call(`/api/customers/${c.id}/contacts?per_page=100`); const cs = cr.j?.data?.collection || cr.j?.data || []; n++;
      if (!first && cs.length) first = Object.keys(cs[0]); for (const x of (Array.isArray(cs) ? cs : [])) { const dep = String(x.department || x.type || x.contact_type || '').toLowerCase(); if (dep.includes('billing')) hits.push({ customer: c.name, customer_id: c.id, contact: [x.first_name, x.last_name].join(' '), email: x.email, department: x.department, id: x.contact_id || x.id }); } })); } }
fs.writeFileSync('p28/out.json', JSON.stringify({ scanned: n, keys: first, hits }, null, 1)); console.log('scanned', n, 'keys', JSON.stringify(first), 'hits', hits.length); console.log(JSON.stringify(hits.slice(0, 12), null, 0)); process.exit(0);
