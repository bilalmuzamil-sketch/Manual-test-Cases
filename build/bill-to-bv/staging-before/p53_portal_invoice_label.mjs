// 10 Dec 2026 — staging, OUR OWN records only (Rule 122). The QA lead chose (10 Dec) to keep the ten customer-portal tests as STAGING
// tests, so their button words must be staging's. This invoices our own staging work order S2-43604 (customer "Test-SV-12289 Portal
// Payer", $25.00 deposit already paid in p52), then signs in to staging's portal as our own "Test-SV-12289 Portal Contact" (address in
// PORTAL_EMAIL, password in /tmp/portal, never printed or committed) and READS the invoice page's button words. Nothing is paid.
import { start } from './lib.mjs'; import { woFlow } from './common.mjs'; import fs from 'fs';
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const EMAIL = process.env.PORTAL_EMAIL; if (!EMAIL) { console.error('PORTAL_EMAIL missing'); process.exit(2); } const PW = fs.readFileSync('/tmp/portal/pw-bt161.txt', 'utf8').trim();
const RF = 'records-p52.json'; const REC = JSON.parse(fs.readFileSync(RF, 'utf8')); const save = () => fs.writeFileSync(RF, JSON.stringify(REC, null, 1));
const K = await start('p53'); const { page, dump, step, dlg, mclick, fld, okNotes } = K; const W = woFlow(K);
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>').split(PW).join('<pw>').replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
console.log('LOCATION', await K.ensureLoc());
await step('invoice', async () => { if (REC.invoiced) return; await page.goto(REC.wo); await page.waitForTimeout(4000); { const cb = page.locator('main button:visible', { hasText: /^Complete$/ }); if (await cb.count()) { await mclick(cb.first()); await page.waitForTimeout(3000); } }
  for (let i = 0; i < 3 && await dlg().count(); i++) { const D = dlg(); console.log('COMPLETE DLG', T(await D.innerText()).slice(0, 220));
    const ta = D.locator('textarea:visible'); for (let j = 0; j < await ta.count(); j++) if (!(await ta.nth(j).inputValue())) { await ta.nth(j).click(); await page.keyboard.type('Test-SV-12289 tech story', { delay: 15 }); await page.keyboard.press('Tab'); await page.waitForTimeout(800); }
    const mi = fld(D, /^Mileage/i).locator('input').first(); if (await mi.count() && !(await mi.inputValue())) { await mi.fill('1000'); await page.keyboard.press('Tab'); await page.waitForTimeout(800); }
    const all = D.getByRole('button', { name: /complete all lines|finish work order/i }); /* label is lower-case in the code; CSS capitalises it */ if (await all.count()) { console.log('BTN DISABLED', await all.first().isDisabled()); await all.first().click({ timeout: 8000 }).catch(e => console.log('CLICK ERR', e.message.slice(0, 120))); await page.waitForTimeout(4000);
      console.log('NOTES', T((await page.locator('.q-notification').allInnerTexts()).join(' | ')).slice(0, 300)); continue; }
    const nx = D.getByText(/Missing Details/).first(); if (await nx.count()) { await nx.click(); await page.waitForTimeout(1500); } }
  await dump('after-complete', true);
  { const t0 = await W.finance(REC.wo); const mr = page.locator('main button:visible').filter({ hasText: /^\s*Mark Reviewed\s*$/i }); if (await mr.count()) { await mclick(mr.first()); await page.waitForTimeout(3500);
      if (await dlg().count()) { console.log('REVIEW DLG', T(await dlg().innerText()).slice(0, 300)); const ok = dlg().getByRole('button', { name: /mark reviewed|confirm|ok|yes/i }).last(); if (await ok.count()) { await ok.click(); await page.waitForTimeout(3500); } }
      console.log('AFTER REVIEW', T(await page.locator('main').last().innerText()).slice(0, 200)); } }
  const t = await W.invoice(REC.wo); Object.assign(REC, W.readInv(t), { invoiced: true }); save(); console.log('INVOICED', JSON.stringify(W.readInv(t)), t.slice(0, 600)); await dump('finance-invoiced', true); });
await K.r.browser?.close?.();
// portal, as our own contact, in a fresh browser
const b = await chromium.launch(); const pp = await (await b.newContext()).newPage(); pp.setDefaultTimeout(15000); fs.mkdirSync('p53', { recursive: true });
await pp.goto('https://staging.portal.shopview.com/login'); await pp.waitForSelector('input[type=email], input[name=email]', { timeout: 20000 }).catch(() => {}); await pp.waitForTimeout(1500);
await pp.locator('input[type=email], input[name=email]').first().fill(EMAIL); await pp.locator('input[type=password]').first().fill(PW);
await pp.locator('button:visible').filter({ hasText: /^\s*log in\s*$/i }).first().click(); await pp.waitForURL(u => !/\/login/.test(String(u)), { timeout: 20000 }).catch(() => {}); await pp.waitForTimeout(4000);
await pp.locator('nav a, aside a').filter({ hasText: /^\s*Invoices\s*$/ }).first().click().catch(() => {}); await pp.waitForTimeout(5000);
const lt = T(await pp.locator('main').innerText()); fs.writeFileSync('p53/10-portal-invoices.txt', lt); console.log('PORTAL INVOICES', lt.slice(0, 600));
const row = pp.locator('main tr, main [role=row]').filter({ hasText: REC.number }).first(); console.log('ROW FOUND', REC.number, await row.count());
if (await row.count()) { await row.click(); await pp.waitForTimeout(5000); const t = T(await pp.locator('main').innerText()); fs.writeFileSync('p53/11-portal-invoice.txt', t);
  const bt = (await pp.locator('main button:visible').allInnerTexts()).map(T).filter(Boolean); console.log('PORTAL INVOICE BUTTONS', JSON.stringify(bt)); REC.portalButtons = bt; REC.portalSeenAt = new Date().toISOString(); save(); }
await b.close(); console.log('RECORDS', JSON.stringify(REC)); process.exit(0);
