// BT-REL-3: complete the line through the Tech stories window; read its buttons.
import { start } from './lib.mjs';
import { recs } from './common.mjs';
const OUT = 'p07'; const K = await start(OUT); const { page, T, dump, step, dlg, mclick, fld, location, r } = K; const { REC } = recs();
await page.goto(REC.rel3WO.url); await page.waitForTimeout(5000);
await mclick(page.locator('main button:visible', { hasText: /^Complete$/ }).first()); await page.waitForTimeout(3000);
for (let i = 0; i < 5 && await dlg().count(); i++) { const D = dlg(); console.log('DLG', i, T(await D.innerText()).slice(0, 300)); console.log('BTNS', JSON.stringify(await D.locator('button').evaluateAll(es => es.map(e => [e.innerText.trim(), e.offsetParent !== null, e.disabled, e.getAttribute('data-test-id')]))));
  const ta = D.locator('textarea:visible'); if (await ta.count() && !(await ta.first().inputValue())) { await ta.first().click(); await page.keyboard.type('Test-SV-12289 tech story for the release-day before values', { delay: 20 }); await page.keyboard.press('Tab'); await page.waitForTimeout(1500); console.log('BTNS2', JSON.stringify(await D.locator('button').evaluateAll(es => es.map(e => [e.innerText.trim(), e.offsetParent !== null, e.disabled])))); }
  const v = fld(D, /^VIN/); if (await v.count() && !(await v.locator('input').inputValue())) await v.locator('input').fill('TESTSV12289VIN01');
  await dump('dlg-' + i); const b = D.locator('button:visible').filter({ hasText: /Finish Work Order|Save|Next|Continue|Submit|Done|Complete/ }); console.log('CAND', JSON.stringify((await b.allInnerTexts()).map(T))); if (!(await b.count())) break; await mclick(b.last()); await page.waitForTimeout(3500); }
await dump('after', true);
await r.browser?.close?.(); process.exit(0);
