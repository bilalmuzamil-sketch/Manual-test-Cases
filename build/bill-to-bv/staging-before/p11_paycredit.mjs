// BT-REL-10: partial payment on 10-1; work order 10-2 with a part, invoiced, then a credit from its invoice. Sales By Customer for today.
import { start } from './lib.mjs';
import { P, recs, kit, woFlow } from './common.mjs';
const OUT = 'p11'; const K = await start(OUT); const { page, T, dump, step, dlg, mclick, fld, pick, location, r, okNotes } = K; const { REC, save } = recs(); const { ensureAsset } = kit(K, REC, save); const W = woFlow(K);
console.log('LOCATION', await K.ensureLoc());
const btns = async root => JSON.stringify((await root.locator('button:visible').allInnerTexts()).map(T));
await step('pay', async () => { if (REC.rel10WO1.payment) return; await W.finance(REC.rel10WO1.url); await mclick(page.locator('main button:visible').filter({ hasText: /^\s*New Payment\s*$/ }).first()); await page.waitForTimeout(3000);
  const D = dlg(); console.log('PAY LABELS', JSON.stringify(await D.locator('.q-field__label').allTextContents())); console.log('PAY BTNS', await btns(D)); await dump('pay-dialog');
  const pm = fld(D, /Payment Method/i); await mclick(pm); await page.waitForTimeout(1000); const opts = (await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T); console.log('METHODS', JSON.stringify(opts)); await pick(opts.find(o => /^Cash$/i.test(o)) || opts[0]);
  const amt = D.locator('tbody input:visible').first(); console.log('AMT before', await amt.inputValue()); await amt.click(); await amt.press('Control+a'); await amt.type('50', { delay: 60 }); await page.keyboard.press('Tab'); await page.waitForTimeout(1000);
  const ref = fld(D, /Reference/i); if (await ref.count()) await ref.locator('input').fill('Test-SV-12289 BT-REL-10-1');
  await dump('pay-filled'); await mclick(D.locator('button:visible').filter({ hasText: /Make Payment/ }).first()); await page.waitForTimeout(5000); await dump('after-pay', true);
  const t = await W.finance(REC.rel10WO1.url); REC.rel10WO1.payment = '50.00'; REC.rel10WO1.financeText = t.slice(0, 2500); save(); await dump('rel10-1-finance', true); });
await step('wo2', async () => { if (REC.rel10WO2?.invoiced === true) return; const cu = REC.rel10Customer.url; await ensureAsset(cu); await K.ensureLoc();
  if (!REC.rel10WO2?.url) { REC.rel10WO2 = { url: await W.newWO(cu, P + 'BT-REL-10-2 parts') }; save(); await page.goto(REC.rel10WO2.url); await page.waitForTimeout(4000); await W.addPart('1616-16-16', '80'); }
  await page.goto(REC.rel10WO2.url); await page.waitForTimeout(4000); await W.pickAll(); await page.reload(); await page.waitForTimeout(4000); if (!/Closed |Create Invoice/.test(T(await page.locator('main').innerText()))) await W.complete();
  const t = await W.invoice(REC.rel10WO2.url, null); Object.assign(REC.rel10WO2, W.readInv(t), { invoiced: true }); save(); console.log('WO2', JSON.stringify(REC.rel10WO2)); await dump('rel10-2-invoiced', true); });
await step('credit', async () => { if (REC.rel10WO2.credit) return; await W.finance(REC.rel10WO2.url); const kebs = page.locator('main button:visible, main i').filter({ hasText: /^more_vert$/ }); console.log('KEBABS', await kebs.count());
  for (let i = 0; i < await kebs.count(); i++) { await mclick(kebs.nth(i)); await page.waitForTimeout(1000); const it = (await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T); console.log('MENU', i, JSON.stringify(it)); if (it.some(x => /Issue Credit/.test(x))) { await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Issue Credit' }).first().click(); break; } await page.keyboard.press('Escape'); await page.waitForTimeout(500); }
  await page.waitForTimeout(3000); const D = dlg(); console.log('CREDIT TEXT', T(await D.innerText()).slice(0, 800)); console.log('CREDIT BTNS', await btns(D)); await dump('credit-dialog');
  const cb = D.locator('.q-checkbox:visible'); console.log('CHECKBOXES', await cb.count()); if (await cb.count()) await mclick(cb.last()); await page.waitForTimeout(800);
  const oc = fld(D, /Outcome/i); if (await oc.count()) { await mclick(oc); await page.waitForTimeout(800); console.log('OUTCOMES', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T))); await pick('Store Credit'); } else { const sc = D.getByText('Store Credit', { exact: true }); if (await sc.count()) await mclick(sc.first()); }
  await dump('credit-filled'); console.log('CREDIT BTNS2', await btns(D)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
