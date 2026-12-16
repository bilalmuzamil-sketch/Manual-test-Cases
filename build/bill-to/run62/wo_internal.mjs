// wo_internal.mjs — 16 Dec 2026, read-only: print a work order's internal / no-charge fields and its customer's internal settings. WO=<display number>.
import { session } from './btapi.mjs';
const a = await session(); const num = process.env.WO;
const L = await a.call(`/api/work-orders?search=${encodeURIComponent(num)}&limit=5`); const row = (L.j?.data?.collection || L.j?.data || []).find((x) => (x.display_number || x.number) === num) || (L.j?.data?.collection || [])[0];
console.log('list', L.status, row ? Object.keys(row).filter((k) => /intern|charge|bill|company|customer/i.test(k)).map((k) => k + '=' + JSON.stringify(row[k]).slice(0, 80)).join(' | ') : 'none');
if (row?.id) { const v = await a.call(`/api/work-orders/view/${row.id}`); const d = v.j?.data || {}; console.log('view', v.status, Object.keys(d).filter((k) => /intern|no_charge|charge_type|bill_to|category/i.test(k)).map((k) => k + '=' + JSON.stringify(d[k]).slice(0, 100)).join(' | '));
  const cid = d.company_id || d.company?.id || row.company_id; if (cid) { const c = await a.call(`/api/companies/${cid}`); const cd = c.j?.data || {}; console.log('company', c.status, Object.keys(cd).filter((k) => /intern/i.test(k)).map((k) => k + '=' + JSON.stringify(cd[k])).join(' | ')); } }
