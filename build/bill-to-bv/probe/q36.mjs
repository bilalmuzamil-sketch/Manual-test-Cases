// 10 Dec 2026 — sv12289 (Bill To feature branch, shares qb1's database), OUR OWN records only (Rule 122). Proves the SETUP the portal
// tests name works on the QA site (Rule 115 amendment 4), it does not run their checks: a SELF-BILLED work order for our own customer
// "Test-SV-12289 PV Payer" (asset "Test-SV-12289 PV Payer Unit", one $100.00 line) -> Finance "Add Deposit" $25.00 -> "Collect In Portal"
// -> "Continue online" -> "Continue to checkout" -> pay with the public test card (QA lead, 10 Dec 2026) -> then complete, review and
// invoice it, so the payer's portal contact has an invoice of its own (the control for the Invoices list). Re-runnable: records-q36.json.
// Portal and checkout pages name the signed-in staff user and other customers: their text and screenshots go to the scratchpad only.
import { start, A } from './lib.mjs'; import { woFlow } from '../staging-before/common.mjs'; import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL || '<none>'; const CARD = process.env.TEST_CARD || '4242424242424242';
const PRIV2 = '/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/q36-private/';
const RF = 'records-q36.json'; const REC = fs.existsSync(RF) ? JSON.parse(fs.readFileSync(RF, 'utf8')) : {}; const save = () => fs.writeFileSync(RF, JSON.stringify(REC, null, 1));
const PAYER_URL = JSON.parse(fs.readFileSync('records-q33.json', 'utf8')).payer;
const OUT = 'q36'; const K0 = await start(OUT, '/customers'); const { page, dump, step, go } = K0;
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>').replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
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
const PUNIT = 'Test-SV-12289 PV Payer Unit';
console.log('SITE', A, 'VERSION', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null));
await step('asset', async () => { console.log('ASSET', await addAsset(PAYER_URL, 'PV Payer Contact', PUNIT)); });
await step('wo', async () => { if (!REC.wo) { REC.wo = await W.newWO(PAYER_URL + '/work-orders', 'Test-SV-12289 PV self-billed line', '100'); save(); } console.log('WO', REC.wo);
  const t = await W.finance(REC.wo); REC.number = (t.match(/Work Order (\S+)/) || [])[1]; save(); console.log('FINANCE BEFORE', t.slice(0, 400)); await dump('finance-before', true); });
let pg = null;
await step('deposit-window', async () => { if (REC.paid) { console.log('ALREADY PAID'); return; } const t = await W.finance(REC.wo); REC.number = (t.match(/Work Order (\S+)/) || [])[1]; save(); console.log('FINANCE', REC.number, t.slice(0, 300));
  await mclick(page.locator('main button:visible').filter({ hasText: /^\s*Add Deposit\s*$/ }).first()); await page.waitForTimeout(3000); const D = dlg();
  console.log('DEPOSIT WINDOW', T(await D.innerText()).slice(0, 500)); console.log('BUTTONS', JSON.stringify((await D.locator('button:visible').allInnerTexts()).map(T))); await dump('deposit-window');
  const amt = fld(D, /Deposit Amount|Amount/i).locator('input').first(); await amt.click(); await amt.press('Control+a'); await amt.type('25.00', { delay: 60 }); await page.keyboard.press('Tab'); await page.waitForTimeout(2500);
  const cip = D.locator('[data-test-id="button_collect_deposit_in_portal"]'); console.log('COLLECT IN PORTAL', await cip.count(), await cip.isEnabled().catch(() => null), T(await D.innerText()).slice(0, 400)); await dump('deposit-filled');
  [pg] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), mclick(cip.first())]); await page.waitForTimeout(8000);
  const P = pg || page; await P.waitForLoadState('load').catch(() => {}); await P.waitForTimeout(6000);
  console.log('PORTAL PAGE', pg ? 'new tab' : 'same tab', P.url().split('?')[0]); const PRIV = PRIV2; /* the portal Deposits list names other customers: kept out of the repo */
  fs.writeFileSync(PRIV + 'portal-page.txt', P.url().split('?')[0] + '\n' + T(await P.locator('body').innerText())); await P.screenshot({ path: PRIV + 'portal-page.png' });
  const CD = P.locator('[role=dialog]:visible').last(); console.log('COLLECT DEPOSIT WINDOW', T(await CD.innerText().catch(() => '')).slice(0, 600)); await CD.screenshot({ path: 'q36/collect-deposit-window.png' }).catch(() => {});
  await P.locator('button:visible').filter({ hasText: /^\s*Continue online\s*$/ }).first().click(); await P.waitForTimeout(9000);
  console.log('AFTER CONTINUE ONLINE', P.url().split('?')[0], T(await (P.locator('[role=dialog]:visible').last()).innerText().catch(() => '')).slice(0, 800)); pg = P; });
await step('pay', async () => { if (REC.paid || !pg) return; const P = pg;
  const box = P.locator('button:visible').filter({ hasText: /^\s*Continue to checkout\s*$/ }).first();
  const win = box.locator('xpath=ancestor::*[.//text()[contains(.,"Back")]][1]/ancestor::*[3]'); console.log('CHECKOUT WINDOW', T(await win.innerText().catch(() => '')).slice(0, 700)); await win.screenshot({ path: 'q36/continue-online-window.png' }).catch(() => {});
  const [np] = await Promise.all([P.context().waitForEvent('page', { timeout: 15000 }).catch(() => null), box.click()]); await P.waitForTimeout(3000);
  if (np) { pg = np; } const Q = pg; await Q.waitForLoadState('load').catch(() => {}); await Q.waitForTimeout(8000); console.log('CHECKOUT PAGE', np ? 'new tab' : 'same tab', Q.url().split('/')[2] + (/cs_test_/.test(Q.url()) ? ' (test-mode session)' : ''), T(await Q.locator('body').innerText()).slice(0, 700)); await Q.screenshot({ path: PRIV2 + 'checkout-page.png' });
  { const P = Q;
  const frames = P.frames().map(f => f.url().split('?')[0]); console.log('FRAME HOSTS', JSON.stringify([...new Set(frames.map(u => u.split('/')[2]))]));
  const tryFill = async (sels, v) => { for (const f of P.frames()) for (const s of sels) { const l = f.locator(s).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { await l.click(); await l.pressSequentially(v, { delay: 40 }); return true; } } return false; };
  const btn = P.locator('button:visible').filter({ hasText: /card|online|pay/i }); console.log('PORTAL BUTTONS', JSON.stringify((await P.locator('button:visible').allInnerTexts()).map(T)));
  if (!(await tryFill(['#cardNumber', 'input[name=cardnumber]', 'input[name=number]', '#Field-numberInput', 'input[autocomplete="cc-number"]'], CARD))) { const b = P.locator('button:visible, [role=tab]:visible, label:visible').filter({ hasText: /card/i }).first(); if (await b.count()) { await b.click(); await P.waitForTimeout(4000); } }
  const n = await tryFill(['#cardNumber', 'input[name=cardnumber]', 'input[name=number]', '#Field-numberInput', 'input[autocomplete="cc-number"]'], CARD);
  const e = await tryFill(['#cardExpiry', 'input[name=exp-date]', 'input[name=expiry]', '#Field-expiryInput', 'input[autocomplete="cc-exp"]'], '1234');
  const c = await tryFill(['#cardCvc', 'input[name=cvc]', '#Field-cvcInput', 'input[autocomplete="cc-csc"]'], '123');
  const nm = await tryFill(['#billingName'], 'Test-SV-12289 PV Payer Contact'); console.log('NAME', nm);
  const z = await tryFill(['#billingPostalCode', 'input[name=postal]', 'input[name=postalCode]', '#Field-postalCodeInput', 'input[autocomplete="postal-code"]'], 'T2P1J9');
  const setIn = async (sels, v) => { for (const f of P.frames()) for (const s of sels) { const l = f.locator(s).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { await l.fill(''); await l.pressSequentially(v, { delay: 40 }); return true; } } return false; };
  console.log('NAME SET', await setIn(['input[placeholder="First and last name"]', '#billingName', 'input[autocomplete="cc-name"]', 'input[name=name]'], 'Test-SV-12289 PV Payer Contact'));
  console.log('ZIP SET', await setIn(['input[autocomplete="postal-code"]', '#billingPostalCode', 'input[name=postalCode]'], '12345')); /* billing country stays as offered (United States), so a 5-digit ZIP */
  if (/captcha/i.test(T(await P.locator('body').innerText()))) { console.log('CAPTCHA SHOWN — stopping, never bypassed'); return; }
  console.log('FILLED card', n, 'exp', e, 'cvc', c, 'zip', z); await P.screenshot({ path: PRIV2 + 'card-filled.png' });
  if (!n) { fs.writeFileSync(PRIV2 + 'no-card-field.txt', T(await P.locator('body').innerText())); return; }
  await P.waitForTimeout(2000); console.log('CHECKOUT BUTTONS', JSON.stringify(await P.locator('button').evaluateAll(bs => bs.map(b => ({ t: b.innerText.trim().slice(0, 30), tid: b.getAttribute('data-testid'), cls: (b.className || '').toString().slice(0, 40), dis: b.disabled, vis: !!b.offsetParent })))));
  let pay = null; for (const f of P.frames()) { const bs = f.locator('button, [role=button], input[type=submit]'); const n = await bs.count().catch(() => 0); const tx = n ? (await bs.allInnerTexts().catch(() => [])).map(T) : []; console.log('FRAME', f.url().split('/')[2], 'buttons', n, JSON.stringify(tx.slice(0, 12)));
    const i = tx.findIndex(x => /^Pay$/.test(x)); if (i >= 0 && !pay) pay = bs.nth(i); }
  if (!pay) pay = P.getByText('Pay', { exact: true }).last(); console.log('PAY BUTTON', T(await pay.innerText().catch(() => '')));
  const bb = await pay.boundingBox().catch(() => null); console.log('PAY BOX', JSON.stringify(bb)); if (bb) await P.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); else await pay.click({ timeout: 5000 }); await P.waitForTimeout(15000); const after = T(await P.locator('body').innerText()); console.log('AFTER PAY', P.url().split('/')[2], after.replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>').slice(0, 700));
  fs.writeFileSync(PRIV2 + 'after-pay.txt', P.url().split('/')[2] + '\n' + after.replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>')); await P.screenshot({ path: PRIV2 + 'after-pay.png' }); REC.paidAt = new Date().toISOString(); REC.paid = /success|paid|thank|received|recorded|complete/i.test(after); save(); } });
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
await step('read-back', async () => { const t = await W.finance(REC.wo); console.log('FINANCE AFTER', t.slice(0, 700)); await dump('finance-after', true); });
console.log('RECORDS', JSON.stringify(REC)); await K0.r.browser.close(); process.exit(0);
