// s40_acctinv.mjs — 7 Dec 2026: is there an "edit invoice date" in the Accounting module (AccountingHub) on Staging? Read-only: nav items, invoices list, open S2-43402, list inputs/buttons/menus.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s40/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {};
const vis = async () => p.evaluate(() => ({ inputs: [...document.querySelectorAll('input,textarea')].filter((e) => e.offsetParent).map((e) => [e.getAttribute('aria-label') || e.placeholder || e.name || '', e.value, e.readOnly || e.disabled]), btns: [...document.querySelectorAll('button,a.q-btn')].filter((e) => e.offsetParent).map((e) => e.innerText.replace(/\s+/g, ' ').trim() || e.getAttribute('aria-label') || '').filter(Boolean) }));
try {
  await p.goto(`https://${s.HOST}/accounting`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000);
  o.nav = await p.evaluate(() => [...document.querySelectorAll('a.accounting-nav-item, a[href^="/accounting"]')].map((a) => [a.innerText.trim(), a.getAttribute('href')]));
  o.pic0 = await s.shot('acct-dash');
  const inv = "/accounting/sales/invoices";
  await p.goto(`https://${s.HOST}${inv}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.invUrl = p.url(); o.invText = (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 1200); o.pic1 = await s.shot('acct-invoices');
  const srch = p.locator('input[placeholder*="Search" i]:visible').first(); if (await srch.count()) { await srch.fill('S2-43402'); await p.waitForTimeout(5000); }
  const row = p.getByText('S2-43402').first(); if (await row.count()) { await row.click(); await p.waitForTimeout(8000); o.detUrl = p.url(); o.det = (await p.locator('main, .q-dialog').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 1500); o.v = await vis(); o.pic2 = await s.shot('acct-invoice-detail');
    const kebabs = p.locator('button:visible:has(i:text-is("more_vert")), button[aria-label*="more" i]:visible'); o.menus = []; for (let i = 0; i < Math.min(await kebabs.count(), 4); i++) { await kebabs.nth(i).click().catch(() => {}); await p.waitForTimeout(1200); o.menus.push((await p.locator('.q-menu:visible').innerText().catch(() => '')).replace(/\s+/g, ' ')); await p.keyboard.press('Escape'); } }
  o.apiInv = await p.evaluate(async () => { const r = await fetch('https://api.staging.shopview.com/api/accounting/invoices?search=S2-43402', { credentials: 'include', headers: { Accept: 'application/json', Authorization: 'Bearer ' + (JSON.parse(localStorage.getItem('user') || '{}').token || '') } }); return [r.status, (await r.text()).slice(0, 1500)]; });
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
