// p120_addline_go.mjs — 11 Dec 2026, Bill To 296631: on old-data S12289-20317 (Complete, invoice Paid) add a line (New Line → Title → Save & Close) and read
// what happens: dialogs, URL, the customer's work orders before/after (a new work order expected per Chris Q42), and the new one's Bill To.
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import { BT } from './lock5.mjs'; import fs from 'fs';
const o = JSON.parse(fs.readFileSync('seed42.json')); const a = await session(); const u = await ui(); const { p, norm } = u; u.test('296631-probe'); const r = {};
const wos = async () => { const v = await a.call('/api/work-orders/view/' + o.id); const cid = v.j?.data?.company_id || v.j?.data?.customer?.id || v.j?.data?.work_order?.company_id; r.cid = cid; const l = await a.call(`/api/customers/${cid}/work-orders?pagination%5BrowsPerPage%5D=20`); return { status: l.status, rows: JSON.stringify(l.j).match(/S12289-\d+/g) }; };
r.before = await wos();
await u.openJob(`/workorders/${o.id}`); await p.waitForTimeout(5000);
await p.locator('main button:visible', { hasText: 'New Line' }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
const t = d.locator('.q-field').filter({ hasText: 'Title' }).first(); await t.click(); await p.keyboard.type('ZZAUTOTEST added line after paid'); await p.waitForTimeout(1500); await p.keyboard.press('Enter'); await p.waitForTimeout(1000);
await p.screenshot({ path: 'ev/296631-probe-3.png' });
await d.locator('button', { hasText: 'Save & Close' }).last().click(); await p.waitForTimeout(6000);
r.dialogs = await p.locator('.q-dialog:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').slice(0, 500))); r.url = p.url(); await p.screenshot({ path: 'ev/296631-probe-4.png' });
const toasts = await p.locator('.q-notification').allInnerTexts().catch(() => []); r.toasts = toasts.map((x) => x.replace(/\s+/g, ' '));
r.after = await wos(); r.head = norm(await p.locator('main').innerText()).slice(0, 300); r.bt = norm(await BT(p).innerText().catch(() => ''));
fs.writeFileSync('ev/296631-probe2.json', JSON.stringify(r, null, 1)); console.log(JSON.stringify(r).slice(0, 2500)); process.exit(0);
