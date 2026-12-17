// qbread.mjs — 10 Dec 2026, Bill To section 16: read the QuickBooks sandbox company "QA 1 CA" the way a tester does, with the QA lead's own session
// (/tmp/intuit/qb-billto-qa-1-ca.json — never printed or committed; no password typed). start() opens the company through the "Choose your company"
// page; invoice(num) searches the Invoices list for a number and opens it (customer + total, pictures); customer(name) opens a customer and reads its
// id (from the page address) and Transaction List. Pictures land in OUT (2x). Usage: import { qb } from '../qbread.mjs'; const q = await qb(OUT);
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const HOST = 'https://sandbox.qbo.intuit.com';
export const CUST_INPUT = 'input[aria-label*="ustomer" i], [data-automation-id*="ustomer" i] input, [data-testid*="ustomer" i] input';
// 17 Dec 2026: WHICH = the saved Intuit session name (/tmp/intuit/qb-<WHICH>.json), default unchanged ('billto-qa-1-ca'); env QBWHICH / QBPICK also work (Staging: 'stg-1217', 'STAGING Canada').
export async function qb(OUT, PICK = process.env.QBPICK || 'QA 1 CA', WHICH = process.env.QBWHICH || 'billto-qa-1-ca') { // OUT may be replaced per test by setNumbering(u)
  process.env.ALLOWSIGNIN = '1'; const q = await qbStart(OUT, WHICH); const p = q.page; let n = 0;
  // shot(tag): picture in OUT. With setNumbering(u) (a btui test) the picture takes the test's next Screenshot number and joins its marks.json
  // (marks: [{ text: string|RegExp, kind, label }] boxed at 1x) so annotate.py banners it; the file stays QB-*.png (git-ignored, TMS only).
  let U = null; const setNumbering = (ui) => { U = ui; OUT = ui.dirOf().replace(/\/$/, ''); };
  const shot = async (tag, title = '', marks = []) => { tag = String(tag).replace(/[^\w.-]+/g, '_'); /* 10 Dec: no spaces in file names (a shell list split them; 4 pictures of 296815 failed to attach) */ const k = U ? U.next() : ++n; const f = U ? `${OUT}/QB-${k}-${tag}.png` : `${OUT}/QB-${String(k).padStart(2, '0')}-${tag}.png`;
    const mk = []; for (const m of marks) { const loc = m.sel ? p.locator(m.sel) : typeof m.text === 'string' ? p.getByText(m.text, { exact: false }) : p.getByText(m.text); let b = null;
      for (const l of await loc.all().catch(() => [])) { const bb = await l.boundingBox().catch(() => null); if (bb && bb.width > 0 && bb.y >= 0 && bb.y < 900) { b = [bb.x, bb.y, bb.width, bb.height].map(Math.round); if (m.last !== true) break; } }
      mk.push(b ? { b, kind: m.kind || 'good', text: m.label } : { b: null, kind: m.kind || 'good', text: m.label, missing: true }); }
    await p.screenshot({ path: f }).catch(() => {}); if (U) U.push({ n: k, file: f, tag, title, marks: mk, scale: 1 }); return f; };
  const text = async () => (await p.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ');
  const start = async () => { await p.goto(`${HOST}/login?deeplinkcompanyid=1`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000);
    const pick = p.getByText(PICK, { exact: true }).first(); if (await pick.count()) { await pick.click(); await p.waitForURL(/qbo\.intuit\.com\/app/, { timeout: 90000 }).catch(() => {}); await p.waitForTimeout(10000); }
    const ck = await p.context().cookies(); return { url: p.url(), cid: ck.find((c) => c.name === 'qbo.currentcompanyid')?.value }; };
  const banner = async () => { const b = p.locator('#onetrust-accept-btn-handler, #onetrust-consent-sdk button').filter({ hasText: /I Understand/i }).first(); if (await b.count()) await b.click({ timeout: 3000 }).catch(() => {}); else await p.getByRole('button', { name: /I Understand/i }).first().click({ timeout: 3000 }).catch(() => {}); await p.waitForTimeout(500); };
  // the test's own route: the search bar at the top of QuickBooks ("Navigate. Find transactions, contacts, help, reports, and more.") → the Invoice row
  // under Transactions → the invoice opens (its Customer field and total read from the page). found=false when no Invoice row has that number.
  const invoice = async (num, open = true, o = {}) => { await p.goto(`${HOST}/app/homepage`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); await banner();
    const top = p.getByPlaceholder(/Navigate\. Find transactions/i).first(); await top.click(); await p.waitForTimeout(1500); await p.keyboard.type(num, { delay: 60 }); await p.waitForTimeout(9000);
    const drop = (await text()); const r = { num, searchText: drop.slice(drop.indexOf(num) - 200, drop.indexOf(num) + 400) }; r.searchShot = await shot(`search-${num}`, o.searchTitle || `QuickBooks search for ${num}`, o.searchMarks || [{ text: num, label: o.searchLabel || num, kind: o.searchKind || 'good', last: true }]);
    const m = drop.match(new RegExp(`Invoice \\|?${num}\\|([^|]+)\\|([^|]+)\\|(-?\\$[\\d,]+\\.\\d\\d)`)); r.found = !!m; if (m) Object.assign(r, { listCustomer: m[1].trim(), listDate: m[2].trim(), listAmount: m[3] });
    const hit = p.getByText(num, { exact: false }).last();
    if (open && r.found) { await hit.click(); await p.waitForTimeout(14000); await banner(); r.url = p.url(); r.detailShot = await shot(`invoice-${num}`, o.detailTitle || `QuickBooks invoice ${num}`, o.detailMarks || []);
      const t = await text(); r.detailText = t.slice(0, 2500); r.customer = await p.locator('input[aria-label*="ustomer" i], [data-automation-id*="ustomer" i] input, [data-testid*="ustomer" i] input').first().inputValue().catch(() => null);
      r.total = (t.match(/(?:Balance due|Total)\s*\$?\s*([\d,]+\.\d\d)/i) || [])[1] || null; }
    return r; };
  const customer = async (name, o = {}) => { await p.goto(`${HOST}/app/customers`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); await banner();
    const box = p.locator('input[placeholder="Search"]:visible').last(); await box.click().catch(() => {}); await box.fill('').catch(() => {}); await box.type(name, { delay: 40 }).catch(() => {}); await p.keyboard.press('Enter'); await p.waitForTimeout(7000); const listShot = await shot(`customers-${name.slice(0, 30)}`, o.listTitle || `QuickBooks customers matching "${name}"`, o.listMarks || []);
    const t = await text(); const count = (t.match(new RegExp(name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g')) || []).length; const r = { name, listShot, mentions: count };
    const link = p.getByText(name, { exact: true }).first(); if (await link.count()) { await link.click(); await p.waitForTimeout(12000); r.url = p.url(); r.id = (r.url.match(/nameId=(\d+)/) || [])[1]; await tour(); const tl = p.getByRole('tab', { name: /Transaction List/i }).first(); if (await tl.count()) { await tl.click().catch(() => {}); await p.waitForTimeout(6000); } await tour();
      r.detailShot = await shot(`customer-${name.slice(0, 30)}`, o.detailTitle || `QuickBooks customer "${name}", Transaction List`, o.detailMarks || []); r.detailText = (await text()).slice(0, 4000); }
    return r; };
  // 10 Dec 2026 (section 16 twin recipe): rename a QuickBooks customer by its id (customer page → Edit → "Customer display name (required)" + "Company name" →
  // Save), or make a new one (Customers & leads → New customer). Returns the display name read back from the page after saving.
  // 10 Dec 2026 traps: (1) filling "Company name" auto-fills the display name, so TYPING into it doubled the name — fill() both and read it back;
  // (2) a QuickBooks tour pop-up ("View transaction details", "1 of 4") covers Save — close it first.
  const tour = async () => { for (let i = 0; i < 8; i++) { // the "View transaction details · 1 of 4" tour: step through it with Next until it is gone
    if (!(await p.getByText(/^\s*\d of \d\s*$/).count())) break; const b = p.locator('button:visible').filter({ hasText: /^\s*(Next|Done|Got it|Finish|Close)\s*$/ }).last();
    if (await b.count()) await b.click({ timeout: 3000 }).catch(() => {}); else await p.keyboard.press('Escape').catch(() => {}); await p.waitForTimeout(900); } };
  const fillSave = async (name) => { await tour(); const dn = p.getByLabel('Customer display name (required)').first(); const cn = p.getByLabel('Company name').first();
    // filling "Company name" sets the display name by itself (qbdbg 10 Dec: dn.fill after it APPENDS) — fill the company name, then read the display name
    // (3) the OneTrust cookie notice ("I Understand", accepted under Rule 145) sits over the drawer's Save button — dismiss it first
    await banner(); await cn.fill('x').catch(() => {}); await p.waitForTimeout(800); await cn.fill(name).catch(() => {}); await p.waitForTimeout(1200); let v = await dn.inputValue();
    if (v !== name) { await tour(); await dn.click().catch(() => {}); await p.keyboard.press('End'); for (let k = 0; k < v.length + 2; k++) await p.keyboard.press('Backspace'); await p.waitForTimeout(500); await dn.pressSequentially(name, { delay: 20 }); await p.waitForTimeout(800); await p.getByText('Name and contact').first().click().catch(() => {}); await p.waitForTimeout(600); v = await dn.inputValue(); } // (no Escape: it asks "leave without saving?")
    if (v !== name) throw new Error(`display name reads "${v}", not "${name}" — not saving`); await tour();
    const before = await shot('edit-' + name.slice(0, 30), `QuickBooks: display name typed "${name}"`, [{ sel: '[aria-label="Customer display name (required)"]', label: `"${name}"` }]);
    await banner(); await tour(); await p.getByRole('button', { name: /^Save$/ }).last().click({ timeout: 15000 }).catch(async () => { await tour(); await p.getByRole('button', { name: /^Save$/ }).last().click({ force: true }); }); await p.waitForTimeout(9000); return before; };
  const renameCustomer = async (id, name) => { await p.goto(`${HOST}/app/customerdetail?nameId=${id}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); await banner();
    await p.getByRole('button', { name: /^Edit$/ }).first().click(); await p.waitForTimeout(6000); await fillSave(name);
    await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000); const t = await text(); return { id, name, shown: t.includes(name), after: await shot('renamed-' + id, `QuickBooks customer ${id} after Save`, [{ text: name, label: `"${name}"` }]) }; };
  const newCustomer = async (name) => { await p.goto(`${HOST}/app/customers`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); await banner();
    await p.getByRole('button', { name: /^New customer$/ }).first().click(); await p.waitForTimeout(6000); await fillSave(name); await p.waitForTimeout(3000); return { name, url: p.url(), id: (p.url().match(/nameId=(\d+)/) || [])[1] }; };
  // a customer RECORD by its QuickBooks id (proves "the same customer record" whatever it is named now): its page → Transaction List
  const customerById = async (id, o = {}) => { await p.goto(`${HOST}/app/customerdetail?nameId=${id}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); await banner(); await tour();
    const tl = p.getByRole('tab', { name: /Transaction List/i }).first(); if (await tl.count()) { await tl.click().catch(() => {}); await p.waitForTimeout(6000); } await tour();
    const t = await text(); const r = { id, url: p.url(), text: t.slice(0, 5000) }; r.shot = await shot(`record-${id}`, o.title || `QuickBooks customer record ${id}, Transaction List`, o.marks || []); return r; };
  return { ...q, p, start, invoice, customer, customerById, shot, text, setNumbering, renameCustomer, newCustomer, tour };
}
