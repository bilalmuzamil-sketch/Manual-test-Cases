// p09_ps.mjs — 9 Dec 2026: can a qb1 part sale be invoiced quickly? Part sale for BT-P09 Customer billed to BT-P09 Payer → status Complete by
// the work-order status call → Finance tab Create Invoice (screen) — record the bodies and what the screen says. Output p09/out.json.
import { session, customer, contact, partSale, billTo } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const o = {}; fs.mkdirSync('p09', { recursive: true });
const c = await customer(a, 'BT-P09 Customer'); const pay = await customer(a, 'BT-P09 Payer'); const ct = await contact(a, c.id); const ps = await partSale(a, c.id, ct); o.ps = ps; o.bt = await billTo(a, ps.id, pay.id);
const st = await a.call('/api/work-orders/change-status', { id: ps.id, status: 'complete' }); o.st = [st.status, JSON.stringify(st.j).slice(0, 200)];
const u = await ui(); const p = u.p; const reqs = []; p.on('request', (r) => { if (r.method() === 'POST' && /invoice|status/.test(r.url())) reqs.push({ u: r.url().replace(/^https:\/\/[^/]+/, ''), b: r.postData()?.slice(0, 1200) }); });
await u.openJob(`/parts/part-sale/${ps.id}/finance`); await p.waitForTimeout(3000); await p.screenshot({ path: 'p09/1.png' }); o.fin = (await u.body()).slice(300, 1200);
const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first(); o.ci = await ci.count(); o.dis = await ci.isDisabled().catch(() => null);
if (o.ci && !o.dis) { await ci.click(); await p.waitForTimeout(5000); o.dlg = u.norm(await p.locator('.q-dialog:visible').last().innerText().catch(() => '')).slice(0, 400); await p.screenshot({ path: 'p09/2.png' }); }
o.reqs = reqs; const v = (await a.call('/api/work-orders/view/' + ps.id)).j?.data; o.status = (v?.work_order || v)?.status;
fs.writeFileSync('p09/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await u.close(); process.exit(0);
