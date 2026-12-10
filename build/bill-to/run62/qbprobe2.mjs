// qbprobe2.mjs — 10 Dec 2026: how QuickBooks' customer page edits a customer's display name (for the section 16 twin recipe). Pictures → ev/qbprobe (git-ignored).
import { qb } from '../qbread.mjs';
const Q = await qb('ev/qbprobe'); await Q.start(); const p = Q.p;
await p.goto('https://sandbox.qbo.intuit.com/app/customerdetail?nameId=100000663', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
await Q.shot('cust663'); console.log('buttons', JSON.stringify(await p.locator('button:visible').evaluateAll((es) => es.map((e) => (e.innerText || e.getAttribute('aria-label') || '').trim()).filter(Boolean))).slice(0, 1500));
const ed = p.getByRole('button', { name: /^Edit$/ }).first(); console.log('edit', await ed.count()); if (await ed.count()) { await ed.click(); await p.waitForTimeout(6000); await Q.shot('edit-open');
  console.log('inputs', JSON.stringify(await p.locator('input:visible').evaluateAll((es) => es.map((e) => ({ id: e.id, name: e.name, label: e.getAttribute('aria-label'), ph: e.placeholder, v: e.value })))).slice(0, 2500)); }
await Q.close?.(); process.exit(0);
