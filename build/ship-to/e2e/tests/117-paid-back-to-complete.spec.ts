// 117-paid-back-to-complete.spec.ts — 26 Dec 2026: makes, WITHOUT a developer, the "old data" work order of 10005698 and 10006539: status Complete while its invoice is Paid in full. Way (read in the app's code): clock in on a line of the paid work order (it goes In Progress although it has a paid invoice), then POST /api/work-orders/<id>/simple-complete. Run: ./run.sh staging oldwo tests/117-paid-back-to-complete.spec.ts
import { test, expect } from '../../../bill-to/e2e/fixtures/test.js'; import * as A from '../../../bill-to/e2e/fixtures/api.js'; import * as H from '../st.js';
const st = async (s: any, id: string) => { const v = await A.view(s, id); return `${v.display_number} status=${v.status} invoice=${v.invoice_status ?? v.invoice_id} balance=${v.invoice_balance}`; };
test('probe', async ({ s }) => { test.setTimeout(100000);
  const me = (await H.call(s, '/api/auth/me')).j?.data; console.log('ME staff', JSON.stringify(me?.staff ?? me?.user?.staff ?? Object.keys(me || {})).slice(0, 400));
  const c = await H.shop(s, 'ST-OLD Probe'); const w = await A.workOrder(s, c.id, 'STOLD'); await A.fixedLine(s, w.id, '100.00'); await A.completeLines(s, w.id); await A.invoiceWO(s, w.id); await A.payFull(s, w.id); console.log('PAID', await st(s, w.id));
  const L = (await H.call(s, '/api/work-orders/lines/' + w.id)).j?.data?.collection || []; console.log('LINE', L.length, JSON.stringify(L[0]?.assigned_techs), L[0]?.status);
  const cur = await H.call(s, '/api/technician-tasks/my-current-task'); console.log('CURRENT', JSON.stringify(cur.j).slice(0, 300));
  const r = await H.call(s, '/api/technician-tasks/check-in', { line: L[0].line_id, line_id: L[0].line_id }); console.log('CHECKIN', r.status, JSON.stringify(r.j).slice(0, 400)); console.log('AFTER IN', await st(s, w.id));
  if (r.status < 300) { const k = await H.call(s, `/api/work-orders/${w.id}/simple-complete`, {}); console.log('COMPLETE', k.status, JSON.stringify(k.j).slice(0, 300)); console.log('AFTER COMPLETE', await st(s, w.id), 'id', w.id); }
});
