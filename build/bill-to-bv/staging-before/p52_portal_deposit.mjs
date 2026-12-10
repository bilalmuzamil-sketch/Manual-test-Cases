// 10 Dec 2026 — staging, OUR OWN records only (Rule 122): proves the payment provider's public test card on the portal deposit route.
// Customer "Test-SV-12289 Portal Payer" (made in p47) gets an asset "Test-SV-12289 Portal Unit" and an Approved work order with one
// $100.00 line; Finance tab -> "Add Deposit" -> "Create Deposit" window, $25.00 -> "Collect in Portal" -> the portal page that opens ->
// pay with the public test card (QA lead, 10 Dec 2026: 4242 4242 4242 4242, any future date, any 3-digit CVC) -> back to the work order
// and the customer's Deposits tab. Re-runnable: records-p52.json keeps the work order; it never pays twice.
import { start } from './lib.mjs'; import { woFlow } from './common.mjs'; import fs from 'fs';
const CARD = process.env.TEST_CARD || '4242424242424242'; const RF = 'records-p52.json'; const PRIV2 = '/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/p52-private/'; /* checkout screenshots show the shared admin's email */
const REC = fs.existsSync(RF) ? JSON.parse(fs.readFileSync(RF, 'utf8')) : {}; const save = () => fs.writeFileSync(RF, JSON.stringify(REC, null, 1));
const K = await start('p52'); const { page, T, dump, step, dlg, mclick, fld, r, okNotes } = K; const W = woFlow(K);
const CU = 'https://app.staging.shopview.com/customers/6076b926-41d4-4301-9eea-5de6a0d33ab8'; const UNIT = 'Test-SV-12289 Portal Unit';
console.log('LOCATION', await K.ensureLoc());
const tab = async re => { await page.goto(CU + '/work-orders'); await page.waitForTimeout(3500); await page.locator('main .q-tab', { hasText: re }).first().click(); await page.waitForTimeout(3500); return T(await page.locator('main').innerText()); };
await step('asset', async () => { let t = await tab(/^\s*Assets/); if (t.toUpperCase().includes(UNIT.toUpperCase())) { console.log('ASSET EXISTS'); return; }
  await mclick(page.locator('main button:visible', { hasText: 'New Asset' }).first()); await page.waitForTimeout(2500); const D = dlg();
  await fld(D, /^Contact/).click(); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Portal Contact' }).first().click(); await page.waitForTimeout(600);
  const vin = fld(D, /^VIN/).locator('input').first(); await vin.click(); await page.keyboard.type('TSV12289' + String(Date.now()).slice(-9), { delay: 30 }); await page.keyboard.press('Tab'); await page.waitForTimeout(2500);
  if (await page.locator('.q-dialog:visible').filter({ hasText: 'already exists' }).count()) throw new Error('duplicate serial window - stopped');
  await mclick(fld(D, /^Make/)); await page.waitForTimeout(1500); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(800); await fld(D, /^Unit/).locator('input').first().fill(UNIT);
  const y = fld(D, /^Year/).locator('input').first(); if (await y.count() && !(await y.inputValue())) await y.fill('2020');
  await D.locator('button:visible', { hasText: /^(Save|Save & Close|Create)$/ }).first().click(); await page.waitForTimeout(4000); t = await tab(/^\s*Assets/); console.log('ASSET MADE', t.toUpperCase().includes(UNIT.toUpperCase())); });
await step('wo', async () => { if (REC.wo) { console.log('WO EXISTS', REC.wo); return; } REC.wo = await W.newWO(CU + '/work-orders', 'Test-SV-12289 portal deposit line', '100'); save(); console.log('WO MADE', REC.wo); });
let pg = null;
await step('deposit-window', async () => { if (REC.paid) { console.log('ALREADY PAID'); return; } const t = await W.finance(REC.wo); REC.number = (t.match(/Work Order (\S+)/) || [])[1]; save(); console.log('FINANCE', REC.number, t.slice(0, 300));
  await mclick(page.locator('main button:visible').filter({ hasText: /^\s*Add Deposit\s*$/ }).first()); await page.waitForTimeout(3000); const D = dlg();
  console.log('DEPOSIT WINDOW', T(await D.innerText()).slice(0, 500)); console.log('BUTTONS', JSON.stringify((await D.locator('button:visible').allInnerTexts()).map(T))); await dump('deposit-window');
  const amt = fld(D, /Deposit Amount|Amount/i).locator('input').first(); await amt.click(); await amt.press('Control+a'); await amt.type('25.00', { delay: 60 }); await page.keyboard.press('Tab'); await page.waitForTimeout(2500);
  const cip = D.locator('[data-test-id="button_collect_deposit_in_portal"]'); console.log('COLLECT IN PORTAL', await cip.count(), await cip.isEnabled().catch(() => null), T(await D.innerText()).slice(0, 400)); await dump('deposit-filled');
  [pg] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), mclick(cip.first())]); await page.waitForTimeout(8000);
  const P = pg || page; await P.waitForLoadState('load').catch(() => {}); await P.waitForTimeout(6000);
  console.log('PORTAL PAGE', pg ? 'new tab' : 'same tab', P.url().split('?')[0]); const PRIV = '/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/p52-private/'; /* the portal Deposits list names other customers: kept out of the repo */
  fs.writeFileSync(PRIV + 'portal-page.txt', P.url().split('?')[0] + '\n' + T(await P.locator('body').innerText())); await P.screenshot({ path: PRIV + 'portal-page.png' });
  const CD = P.locator('[role=dialog]:visible').last(); console.log('COLLECT DEPOSIT WINDOW', T(await CD.innerText().catch(() => '')).slice(0, 600)); await CD.screenshot({ path: 'p52/collect-deposit-window.png' }).catch(() => {});
  await P.locator('button:visible').filter({ hasText: /^\s*Continue online\s*$/ }).first().click(); await P.waitForTimeout(9000);
  console.log('AFTER CONTINUE ONLINE', P.url().split('?')[0], T(await (P.locator('[role=dialog]:visible').last()).innerText().catch(() => '')).slice(0, 800)); pg = P; });
await step('pay', async () => { if (REC.paid || !pg) return; const P = pg;
  const box = P.locator('button:visible').filter({ hasText: /^\s*Continue to checkout\s*$/ }).first();
  const win = box.locator('xpath=ancestor::*[.//text()[contains(.,"Back")]][1]/ancestor::*[3]'); console.log('CHECKOUT WINDOW', T(await win.innerText().catch(() => '')).slice(0, 700)); await win.screenshot({ path: 'p52/continue-online-window.png' }).catch(() => {});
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
  const nm = await tryFill(['#billingName'], 'Test-SV-12289 Portal Contact'); console.log('NAME', nm);
  const z = await tryFill(['#billingPostalCode', 'input[name=postal]', 'input[name=postalCode]', '#Field-postalCodeInput', 'input[autocomplete="postal-code"]'], 'T2P1J9');
  const setIn = async (sels, v) => { for (const f of P.frames()) for (const s of sels) { const l = f.locator(s).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { await l.fill(''); await l.pressSequentially(v, { delay: 40 }); return true; } } return false; };
  console.log('NAME SET', await setIn(['input[placeholder="First and last name"]', '#billingName', 'input[autocomplete="cc-name"]', 'input[name=name]'], 'Test-SV-12289 Portal Contact'));
  console.log('ZIP SET', await setIn(['input[autocomplete="postal-code"]', '#billingPostalCode', 'input[name=postalCode]'], '12345')); /* billing country stays as offered (United States), so a 5-digit ZIP */
  if (/captcha/i.test(T(await P.locator('body').innerText()))) { console.log('CAPTCHA SHOWN — stopping, never bypassed'); return; }
  console.log('FILLED card', n, 'exp', e, 'cvc', c, 'zip', z); await P.screenshot({ path: PRIV2 + 'card-filled.png' });
  if (!n) { fs.writeFileSync('/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/p52-private/no-card-field.txt', T(await P.locator('body').innerText())); return; }
  await P.waitForTimeout(2000); console.log('CHECKOUT BUTTONS', JSON.stringify(await P.locator('button').evaluateAll(bs => bs.map(b => ({ t: b.innerText.trim().slice(0, 30), tid: b.getAttribute('data-testid'), cls: (b.className || '').toString().slice(0, 40), dis: b.disabled, vis: !!b.offsetParent })))));
  let pay = null; for (const f of P.frames()) { const bs = f.locator('button, [role=button], input[type=submit]'); const n = await bs.count().catch(() => 0); const tx = n ? (await bs.allInnerTexts().catch(() => [])).map(T) : []; console.log('FRAME', f.url().split('/')[2], 'buttons', n, JSON.stringify(tx.slice(0, 12)));
    const i = tx.findIndex(x => /^Pay$/.test(x)); if (i >= 0 && !pay) pay = bs.nth(i); }
  if (!pay) pay = P.getByText('Pay', { exact: true }).last(); console.log('PAY BUTTON', T(await pay.innerText().catch(() => '')));
  const bb = await pay.boundingBox().catch(() => null); console.log('PAY BOX', JSON.stringify(bb)); if (bb) await P.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); else await pay.click({ timeout: 5000 }); await P.waitForTimeout(15000); const after = T(await P.locator('body').innerText()); console.log('AFTER PAY', P.url().split('/')[2], after.replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>').slice(0, 700));
  fs.writeFileSync(PRIV2 + 'after-pay.txt', P.url().split('/')[2] + '\n' + after.replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>')); await P.screenshot({ path: PRIV2 + 'after-pay.png' }); REC.paidAt = new Date().toISOString(); REC.paid = /success|paid|thank|received|recorded|complete/i.test(after); save(); } });
await step('read-back', async () => { if (!REC.wo) return; const t = await W.finance(REC.wo); console.log('FINANCE AFTER', t.slice(0, 600)); await dump('finance-after', true);
  const d = await tab(/^\s*Deposits/); console.log('CUSTOMER DEPOSITS', d.slice(0, 600)); await dump('customer-deposits', true); });
console.log('LOCATION END', await K.location()); await r.browser?.close?.(); process.exit(0);
