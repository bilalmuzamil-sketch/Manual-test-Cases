// s03_recheck.mjs — 11 Dec 2026: Staging still has no Bill To (v26.50.1-8b2eb72). Read back the before-release records of the 15 "Staging -" tests
// (work orders S2-435xx / S2-436xx) so a change made by someone since 9 Dec is seen before the release, not mistaken for a release effect. Read-only.
import { session } from './stgapi.mjs'; import fs from 'fs';
const a = await session(); const o = { at: new Date().toISOString() };
const NUMS = ['S2-43575', 'S2-43576', 'S2-43577', 'S2-43583', 'S2-43585', 'S2-43586', 'S2-43587', 'S2-43588', 'S2-43590', 'S2-43594', 'S2-43596', 'S2-43599', 'S2-43600'];
for (const n of NUMS) { const s = await a.call('/api/work-orders?search=' + n.split('-')[1] + '&pagination%5BrowsPerPage%5D=5'); const rows = s.j?.data?.work_orders || s.j?.data?.collection || []; const r = rows.find((x) => x.number === n) || {};
  const id = r.id; let v = {}; if (id) { const vv = await a.call('/api/work-orders/view/' + id); v = vv.j?.data?.work_order || {}; }
  o[n] = { found: !!id, status: v.status_value || v.status || r.displayStatus, customer: v.company_name, total: v.total ?? v.grand_total ?? r.total, invBalance: v.invoice_balance, invoiced: v.is_invoice_created, billToKey: 'bill_to_company_name' in v, updated: v.updated_at }; }
fs.mkdirSync('s03', { recursive: true }); fs.writeFileSync('s03/out.json', JSON.stringify(o, null, 1)); for (const [k, x] of Object.entries(o)) console.log(k, JSON.stringify(x)); process.exit(0);
