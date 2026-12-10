// 10 Dec 2026 — sv12289 (Bill To feature branch 8cd0422, shares qb1's database; customer portal works here). OUR OWN records only
// (Rule 122), to see the portal routes the portal tests name (Rule 115 amendment 4 — proving setup, not running the tests):
//   "Test-SV-12289 PV Payer" + contact "Test-SV-12289 PV Payer Contact" (QA lead's +bt alias in PORTAL_EMAIL, never in the repo,
//   "Customer Portal Access" ticked); "Test-SV-12289 PV Fleet" with "Bill Invoices To" = PV Payer, a contact and an asset; one work
//   order for PV Fleet with one $100.00 line, invoiced (so it bills PV Payer). Re-runnable: records-q33.json.
import { start, A } from './lib.mjs'; import { woFlow } from '../staging-before/common.mjs'; import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL; if (!EMAIL) { console.error('PORTAL_EMAIL missing'); process.exit(2); }
const RF = 'records-q33.json'; const REC = fs.existsSync(RF) ? JSON.parse(fs.readFileSync(RF, 'utf8')) : {}; const save = () => fs.writeFileSync(RF, JSON.stringify(REC, null, 1));
const OUT = 'q33'; const K0 = await start(OUT, '/customers'); const { page, dump, step, go } = K0;
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>');
const dlg = () => page.locator('.q-dialog:visible').last();
const mclick = async loc => { await loc.scrollIntoViewIfNeeded(); await page.waitForTimeout(300); const bb = await loc.boundingBox(); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); };
const fld = (root, re) => root.locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: re }) }).first();
const okNotes = async () => { for (let i = 0; i < 2; i++) { const ok = page.locator('.q-dialog:visible button', { hasText: /^Ok$/ }).first(); if (await ok.count()) { await ok.click(); await page.waitForTimeout(1000); } } };
const K = { page, T, dlg, mclick, fld, dump, okNotes }; const W = woFlow(K);
const PAYER = 'Test-SV-12289 PV Payer', FLEET = 'Test-SV-12289 PV Fleet', UNIT = 'Test-SV-12289 PV Unit';
const find = async name => { await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); await page.locator('main input:visible').first().fill(name); await page.waitForTimeout(3500);
  const c = page.locator('main tbody tr:visible').filter({ hasText: name }); if (!(await c.count())) return null; await c.first().locator('td').nth(1).click(); await page.waitForTimeout(3500); return page.url().replace(/\/(work-orders|contacts|assets|invoices|payments|deposits|part-sales).*$/, ''); };
const newCustomer = async (name, billTo) => { await go('/customers'); await mclick(page.locator('main button:visible').filter({ hasText: /new customer/i }).first()); await page.waitForTimeout(2500); const D = dlg();
  await fld(D, /^Name/).locator('input').first().fill(name);
  if (billTo) { const f = D.locator('[data-test-id="field_customer_bill_invoices_to"]'); console.log('BILL INVOICES TO FIELD', await f.count(), T(await f.innerText().catch(() => '')));
    const inp = f.locator('input').first(); await inp.click(); await page.waitForTimeout(1200); await inp.pressSequentially('PV Payer', { delay: 80 }); await page.waitForTimeout(4500);
    const its = page.locator('.q-menu:visible .q-item'); const tx = (await its.allInnerTexts()).map(T); console.log('BILL TO OPTIONS', JSON.stringify(tx.slice(0, 6))); const i = tx.findIndex(x => x.includes(billTo)); await its.nth(i < 0 ? 0 : i).click(); await page.waitForTimeout(800);
    console.log('BILL INVOICES TO NOW', T(await f.innerText())); }
  await D.locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(4000);
  if (await page.locator('.q-dialog:visible').filter({ hasText: 'New Contact' }).count()) await page.keyboard.press('Escape'); await page.waitForTimeout(800); return await find(name); };
const tab = async (cu, re) => { await page.goto(cu + '/work-orders'); await page.waitForTimeout(3500); await page.locator('main .q-tab', { hasText: re }).first().click(); await page.waitForTimeout(3500); return T(await page.locator('main').innerText()); };
const addContact = async (cu, first, last, email, portal) => { const t0 = await tab(cu, /^\s*Contacts/); if (t0.includes(`${first} ${last}`)) return 'exists';
  await mclick(page.locator('main button:visible').filter({ hasText: /New Contact/i }).first()); await page.waitForTimeout(2000); const D = dlg();
  const tid = id => D.locator(`[data-test-id="${id}"]`).locator('xpath=descendant-or-self::input').first();
  await tid('input_first_name').fill(first); await tid('input_last_name').fill(last); if (email) await tid('input_email').fill(email); await page.waitForTimeout(800);
  if (portal) { const box = D.locator('[data-test-id="input_checkbox_has_portal_access"]'); await box.click(); await page.waitForTimeout(1000); console.log('PORTAL BOX', await box.getAttribute('aria-checked')); }
  await D.locator('[data-test-id="button_confirm_dialog"]').first().click(); await page.waitForTimeout(3500); const t = await tab(cu, /^\s*Contacts/); console.log('CONTACTS', t.slice(t.indexOf('First Name'), t.indexOf('First Name') + 300)); return 'made'; };
const addAsset = async (cu, contact, unit) => { let t = await tab(cu, /^\s*Assets/); if (t.toUpperCase().includes(unit.toUpperCase())) return 'exists';
  await mclick(page.locator('main button:visible', { hasText: 'New Asset' }).first()); await page.waitForTimeout(2500); const D = dlg();
  await fld(D, /^Contact/).click(); await page.waitForTimeout(1200); const its = page.locator('.q-menu:visible .q-item'); const tx = (await its.allInnerTexts()).map(T); const i = tx.findIndex(x => x.includes(contact)); await its.nth(i < 0 ? 0 : i).click(); await page.waitForTimeout(600);
  const vin = fld(D, /^VIN/).locator('input').first(); await vin.click(); await page.keyboard.type('TSV12289' + String(Date.now()).slice(-9), { delay: 30 }); await page.keyboard.press('Tab'); await page.waitForTimeout(2500);
  if (await page.locator('.q-dialog:visible').filter({ hasText: 'already exists' }).count()) throw new Error('duplicate serial window - stopped');
  await mclick(fld(D, /^Make/)); await page.waitForTimeout(1500); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(800); await fld(D, /^Unit/).locator('input').first().fill(unit);
  const y = fld(D, /^Year/).locator('input').first(); if (await y.count() && !(await y.inputValue())) await y.fill('2020');
  await D.locator('button:visible', { hasText: /^(Save|Save & Close|Create)$/ }).first().click(); await page.waitForTimeout(4000); t = await tab(cu, /^\s*Assets/); console.log('ASSET LISTED', t.toUpperCase().includes(unit.toUpperCase())); return 'made'; };
console.log('SITE', A, 'VERSION', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null), 'LOCATION', T(await page.locator('header').innerText()).slice(-40));
await step('payer', async () => { REC.payer = REC.payer || await find(PAYER) || await newCustomer(PAYER); save(); console.log('PAYER', REC.payer); console.log('PAYER CONTACT', await addContact(REC.payer, 'Test-SV-12289', 'PV Payer Contact', EMAIL, true)); });
await step('fleet', async () => { REC.fleet = REC.fleet || await find(FLEET) || await newCustomer(FLEET, PAYER); save(); console.log('FLEET', REC.fleet);
  const t = await tab(REC.fleet, /^\s*Contacts/); console.log('FLEET LEFT PANEL', t.slice(0, 400));
  console.log('FLEET CONTACT', await addContact(REC.fleet, 'Test-SV-12289', 'PV Fleet Contact', null, false)); console.log('ASSET', await addAsset(REC.fleet, 'PV Fleet Contact', UNIT)); });
await step('wo', async () => { if (!REC.wo) { REC.wo = await W.newWO(REC.fleet + '/work-orders', 'Test-SV-12289 PV line', '100'); save(); } console.log('WO', REC.wo);
  const t = await W.finance(REC.wo); REC.number = (t.match(/Work Order (\S+)/) || [])[1]; save(); console.log('FINANCE BEFORE', t.slice(0, 500)); await dump('finance-before', true); });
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
console.log('RECORDS', JSON.stringify(REC)); await K0.r.browser.close(); process.exit(0);
