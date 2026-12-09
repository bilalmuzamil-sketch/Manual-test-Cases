// p07b_probe.mjs — 9 Dec 2026: take the p07 work order (billed to BT-P07 Payer) to Complete by API, then press the screen's Create Invoice and record
// the request body (who the invoice is for) and the windows that follow. Output p07/inv.json + pictures in p07/.
import { session } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const o = JSON.parse(fs.readFileSync('p07/out.json')); const id = o.wo;
const L = (await a.call('/api/work-orders/lines/' + id)).j.data.collection[0]; o.lineSt = L.status;
o.story = (await a.call('/api/work-orders/lines/change-story', { line_id: L.line_id, tech_story: 'ZZAUTOTEST', work_order_id: id })).status;
o.lc = (await a.call('/api/work-orders/lines/change-status', { line_id: L.line_id, work_order_id: id, status: 'complete' })).status;
const wc = await a.call('/api/work-orders/change-status', { id, status: 'complete' }); o.wc = [wc.status, JSON.stringify(wc.j).slice(0, 200)];
const u = await ui(); const p = u.p; const reqs = [];
p.on('request', (r) => { if (/invoices\/create|deposits|customer-payment/.test(r.url()) && r.method() === 'POST') reqs.push({ u: r.url().replace(/^https:\/\/[^/]+/, ''), b: r.postData()?.slice(0, 1500) }); });
await u.openJob(`/workorders/${id}/finance`); await p.waitForTimeout(3000); await p.screenshot({ path: 'p07/1-finance.png' });
o.fin = (await u.body()).slice(0, 600);
await p.locator('button', { hasText: 'Create Invoice' }).first().click(); await p.waitForTimeout(5000); await p.screenshot({ path: 'p07/2-after.png' });
o.dlg = u.norm(await p.locator('.q-dialog:visible').last().innerText().catch(() => '')).slice(0, 600);
const ch = p.locator('.q-dialog:visible button', { hasText: /Charge Account/i }); o.charge = await ch.count(); if (o.charge) { await ch.first().click(); await p.waitForTimeout(4000); }
await p.screenshot({ path: 'p07/3-done.png' }); o.after = (await u.body()).slice(0, 500); o.reqs = reqs;
const v = (await a.call('/api/work-orders/view/' + id)).j.data; o.status = v.work_order?.status || v.status;
fs.writeFileSync('p07/inv.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await u.close(); process.exit(0);
