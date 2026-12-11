// p180_stg_cm_due.mjs — 11 Dec 2026, Rule 153 sweep for 333969 (case 724097): on STAGING (Credit Terms released, location Staging Heavy Duty - 9919,
// America/Edmonton, has daylight saving), give a new Net 30 customer a $50 store credit dated Oct 20, 2026 through Issue Credit, then read every screen that
// could show the credit memo's due date: the customer's Invoices tab, the statement PDF, A/R Aging Detail and A/R Aging Collection filtered to the customer.
// The app's own unpaid-transactions list (API) is read as the reference value (S11-R14 expects Nov 19, 2026). Output p180/out.json + pictures.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs'; import { execSync } from 'child_process';
const OUT = new URL('./p180/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page, m = MV(s); const o = { where: s.where, signedIn: s.signedIn };
const T = Date.now().toString().slice(-4), name = `ZZ CT969 Cm ${T}`; const toasts = []; p.on('console', () => {});
try {
  const cr = await m.createCustomer(name, 'Net 30', null); o.cust = cr; const v = await m.call('/api/customers/view/' + cr.id, null, 'GET'); o.acc = v.j?.data?.company?.customer_account_id || v.j?.data?.customer_account_id;
  o.contact = (await m.call('/api/contacts/create', { company_id: cr.id, first_name: 'ZZ', last_name: 'Cm969' })).status;
  await p.goto(`https://${s.HOST}/customers/${cr.id}/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
  await p.getByRole('button', { name: /Issue Credit/ }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last();
  const cdi = d.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: 'Credit Date' }) }).locator('input').first(); await cdi.click(); await p.keyboard.press('Control+A'); await p.keyboard.type('10202026', { delay: 50 }); await p.waitForTimeout(500);
  await d.getByText('Issue Store Credit', { exact: true }).click().catch(() => {}); await p.waitForTimeout(600);
  const am = d.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /^\s*Amount/ }) }).locator('input').first(); await am.click(); await am.fill('50');
  const rs = d.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: 'Reason' }) }).locator('input, textarea').first(); if (await rs.count()) await rs.fill('ZZAUTOTEST credit dated Oct 20');
  o.dateTyped = await cdi.inputValue().catch(() => null); o.picDlg = await s.shot('issue-credit');
  await d.locator('button').filter({ hasText: /^\s*Issue (Credit|Store Credit)\s*$/ }).last().click(); await p.waitForTimeout(6000); o.dialogOpen = await p.locator('.q-dialog:visible').count();
  o.unpaid = ((await m.call(`/api/customer-account/list-unpaid-transaction?accountId=${o.acc}&openOnly=false`, null, 'GET')).j?.data?.response?.collection || []).map((x) => ({ n: x.formatted_invoice_number, date: x.date, due: x.due_date, type: x.type }));
  await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.headers = await p.locator('main thead th').allInnerTexts().catch(() => []);
  o.rows = await p.locator('main tbody tr').evaluateAll((trs) => trs.map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); o.picTab = await s.shot('invoices-tab');
  const pr = await p.context().request.get(`https://${s.API}/api/customers/${cr.id}/statement-pdf`, { headers: { 'x-location-id': s.where.id, Accept: 'application/pdf' } }).catch(() => null); o.pdfStatus = pr ? pr.status() : null;
  if (pr && pr.status() === 200) { fs.writeFileSync(OUT + 'statement.pdf', await pr.body()); try { o.pdfText = execSync(`pdftotext -layout ${OUT}statement.pdf -`).toString().split('\n').filter((l) => /CM|Credit|Due|Oct|Nov/i.test(l)).slice(0, 20); } catch (e) { o.pdfText = String(e).slice(0, 100); } }
  for (const rep of ['ar-aging-detail', 'ar-aging-collection']) { const r = (o[rep] = {});
    try { await p.goto(`https://${s.HOST}/reports/${rep}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(10000); r.headers = await p.locator('main thead th').allInnerTexts().catch(() => []);
      await p.locator('button').filter({ hasText: /Customer/ }).first().click(); await p.waitForTimeout(1500); await p.locator('.q-menu:visible input').first().click(); await p.keyboard.type('ZZ CT969 Cm ' + T, { delay: 70 }); await p.waitForTimeout(5000);
      r.menu = await p.locator('.q-menu:visible .q-item').allInnerTexts().catch(() => []); const it = p.locator('.q-menu:visible .q-item').filter({ hasText: name }).first(); if (await it.count()) { await it.click(); await p.waitForTimeout(800); }
      await p.keyboard.press('Escape'); await p.waitForTimeout(8000);
      const ex = p.locator('button[aria-label^="Expand"]'); for (let i = 0; i < Math.min(await ex.count(), 5); i++) { await ex.nth(i).click().catch(() => {}); await p.waitForTimeout(1500); }
      r.rows = (await p.locator('main tbody tr').evaluateAll((trs) => trs.map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean))).slice(0, 30); r.pic = await s.shot(rep);
    } catch (e) { r.ERR = String(e).slice(0, 300); r.errPic = await s.shot(rep + '-err'); } }
} catch (e) { o.ERR = String(e).slice(0, 400); o.errPic = await s.shot('err'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); await s.close(); console.log(JSON.stringify(o, null, 1).slice(0, 4000));
