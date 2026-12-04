// p17_explore.mjs — 4 Dec 2026, run 66 S5: how to add a new customer from Create Work Order and New Part Sale (labels only).
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p17x/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
const dump = async () => (await p.locator('.q-dialog:visible').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 500);
await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
o.woButtons = (await p.locator('button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 30);
await p.getByRole('button', { name: /Create Work Order|New Work Order/i }).first().click(); await p.waitForTimeout(4000); o.woDialog = await dump(); o.pic1 = await s.shot('wo-dialog');
const cust = p.locator('.q-dialog:visible .q-field').filter({ hasText: /Customer/i }).first(); await cust.click(); await p.waitForTimeout(2500);
o.woMenu = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ')).slice(0, 12); o.woMenuOther = (await p.locator('.q-menu:visible').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300); o.pic2 = await s.shot('wo-customer-picker');
await p.keyboard.press('Escape'); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
await p.goto(`https://${s.HOST}/parts`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); o.partsLeft = (await p.locator('a:visible, .q-item:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 40);
await p.getByText('Part Sales', { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(4000); o.psUrl = p.url(); o.psButtons = (await p.locator('button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 30);
await p.getByRole('button', { name: /New Part Sale/i }).first().click().catch(() => {}); await p.waitForTimeout(4000); o.psDialog = await dump(); o.pic3 = await s.shot('ps-dialog');
const c2 = p.locator('.q-dialog:visible .q-field').filter({ hasText: /Customer/i }).first(); await c2.click().catch(() => {}); await p.waitForTimeout(2500); o.psMenu = (await p.locator('.q-menu:visible').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400); o.pic4 = await s.shot('ps-customer-picker');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await s.close(); process.exit(0);
