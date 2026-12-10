// qbread.mjs — 10 Dec 2026, Bill To section 16: read the QuickBooks sandbox company "QA 1 CA" the way a tester does, with the QA lead's own session
// (/tmp/intuit/qb-billto-qa-1-ca.json — never printed or committed; no password typed). start() opens the company through the "Choose your company"
// page; invoice(num) searches the Invoices list for a number and opens it (customer + total, pictures); customer(name) opens a customer and reads its
// id (from the page address) and Transaction List. Pictures land in OUT (2x). Usage: import { qb } from '../qbread.mjs'; const q = await qb(OUT);
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const HOST = 'https://sandbox.qbo.intuit.com';
export async function qb(OUT, PICK = 'QA 1 CA') {
  process.env.ALLOWSIGNIN = '1'; const q = await qbStart(OUT, 'billto-qa-1-ca'); const p = q.page; let n = 0;
  const shot = async (tag) => { const f = `${OUT}/QB-${String(++n).padStart(2, '0')}-${tag}.png`; await p.screenshot({ path: f }).catch(() => {}); return f; };
  const text = async () => (await p.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ');
  const start = async () => { await p.goto(`${HOST}/login?deeplinkcompanyid=1`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000);
    const pick = p.getByText(PICK, { exact: true }).first(); if (await pick.count()) { await pick.click(); await p.waitForURL(/qbo\.intuit\.com\/app/, { timeout: 90000 }).catch(() => {}); await p.waitForTimeout(10000); }
    const ck = await p.context().cookies(); return { url: p.url(), cid: ck.find((c) => c.name === 'qbo.currentcompanyid')?.value }; };
  // Invoices list → its own search box → the rows for that number; then open the invoice and read customer + total
  const invoice = async (num, open = true) => { await p.goto(`${HOST}/app/invoices`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
    const box = p.locator('input[placeholder*="Search" i]:visible').last(); await box.click().catch(() => {}); await box.fill(num).catch(() => {}); await p.keyboard.press('Enter').catch(() => {}); await p.waitForTimeout(8000);
    const t = await text(); const rows = [...t.matchAll(new RegExp(`(\\d\\d/\\d\\d/\\d\\d) (${num.replace(/-/g, '\\-')}) (.{1,90}?) (-?\\$[\\d,]+\\.\\d\\d)`, 'g'))].map((m) => ({ date: m[1], number: m[2], customer: m[3], amount: m[4] }));
    const listShot = await shot(`list-${num}`); const r = { num, rows, listShot };
    if (open && rows.length) { await p.getByText(num, { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(12000); r.url = p.url(); r.detailShot = await shot(`invoice-${num}`);
      r.customerField = await p.locator('[data-automation-id*="customer" i] input, input[aria-label*="customer" i]').first().inputValue().catch(() => null); r.detailText = (await text()).slice(0, 1500); }
    return r; };
  const customer = async (name) => { await p.goto(`${HOST}/app/customers`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
    const box = p.locator('input[placeholder="Search"]:visible').last(); await box.fill(name).catch(() => {}); await p.waitForTimeout(6000); const listShot = await shot(`customers-${name.slice(0, 30)}`);
    const t = await text(); const count = (t.match(new RegExp(name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g')) || []).length; const r = { name, listShot, mentions: count };
    const link = p.getByText(name, { exact: true }).first(); if (await link.count()) { await link.click(); await p.waitForTimeout(12000); r.url = p.url(); r.id = (r.url.match(/nameId=(\d+)/) || [])[1]; r.detailShot = await shot(`customer-${name.slice(0, 30)}`); r.detailText = (await text()).slice(0, 2000); }
    return r; };
  return { ...q, p, start, invoice, customer, shot, text };
}
