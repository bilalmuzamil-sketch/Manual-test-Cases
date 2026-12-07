// s30_acct096_095.mjs — 7 Dec 2026, run 66 on STAGING Heavy Duty, Accounting module.
// 334096: AccountingHub Settings > Payment terms written down → New Credit Term "ZZ CT096 <T>" (14 days) through the screen (blue line, toast) → Payment terms list again.
// 334095: term A (20 days) + customer A on it → Move Customers to Net 45 → what AccountingHub received (outbound accounting events, newest first) — plus an Edit
// Customer save on another customer as the comparison of "the same kind an Edit Customer save sends".
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./s30/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const c = CT(s), m = MV(s); const T = String(Date.now() % 10000).padStart(4, '0'); const o = { T };
const toasts = []; setInterval(async () => { try { for (const t of await p.evaluate(() => [...document.querySelectorAll('.q-notification')].map((x) => x.innerText.replace(/\s+/g, ' ').trim()))) if (!toasts.includes(t)) toasts.push(t); } catch {} }, 150);
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const ptList = async (tag) => { await p.goto(`https://${s.HOST}/accounting/settings/payment-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); const t = (await p.locator('body').innerText()).replace(/\s+/g, ' '); return { text: t.replace(/^.*?Payment terms/, 'Payment terms').slice(0, 400), pic: await s.shot(tag) }; };
const events = async () => { const r = await m.call('/api/accounting/accounting-events/outbound?page=1&per_page=15', null, 'GET'); return (r.j?.commands || []).map((x) => [x.created_at, x.command_type, x.aggregate_type, x.aggregate_id, x.status]); };
try {
  o.pt0 = await ptList('096-payment-terms-before'); save();
  await c.open('Active'); toasts.length = 0; const A = `ZZ CT096 ${T}`; o.A = A; await p.locator('main button[aria-label="New Credit Term"]').first().click(); await p.waitForTimeout(1500); const d = p.locator('.q-dialog').last(); o.s1 = (await d.innerText()).replace(/\s+/g, ' ').slice(0, 200);
  await d.locator('input[aria-label="Name"]').fill(A); o.s2 = await d.locator('input[aria-label="Name"]').inputValue(); await d.getByText('Due Net X days').click(); await d.locator('input[aria-label="Days"]').fill('14'); await p.waitForTimeout(1200); o.s3 = (await d.innerText()).replace(/\s+/g, ' ').slice(0, 400); o.pic3 = await s.shot('096-dialog-filled');
  await d.getByRole('button', { name: 'Create Credit Term' }).click(); await p.waitForTimeout(3000); o.s4 = [...toasts]; o.pic4 = await s.shot('096-created');
  o.pt1 = await ptList('096-payment-terms-after'); save();
  o.ev0 = await events(); const B = `ZZ CT095 Net20 ${T}`; o.B = B; o.mkB = await c.create(B, 'net', 20); const cu = await m.createCustomer(`ZZ CT095 Customer ${T}`, B, 0); o.cust = cu.id;
  await c.open('Active'); toasts.length = 0; o.m1 = await c.menu(B, 'Move Customers'); await p.waitForTimeout(1200); o.m2 = (await m.readMove())?.title; o.m3ok = await m.moveTo('Net 45'); o.m3 = (await m.readMove())?.moveTo; o.picM3 = await s.shot('095-move-to'); await m.moveBtn().click(); await p.waitForTimeout(4000); o.m4 = [...toasts]; o.picM4 = await s.shot('095-moved'); o.movedAt = new Date().toISOString();
  const cu2 = await m.createCustomer(`ZZ CT095 Control ${T}`, 'Net 15', 0); const ch = await m.change(cu2.id, `ZZ CT095 Control ${T}`, 'Net 45', 0); o.ctrl = { id: cu2.id, st: ch.status, at: new Date().toISOString() };
  await p.waitForTimeout(30000); o.ev1 = await events(); save();
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
save(); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
