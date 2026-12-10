// 10 Dec 2026 — qb1 instrument check for q25 (Rule 104): does Delete in Edit Customer open the Confirmation window (a) on the long-name payer and
// (b) on "BT-S12-10 Short Branch" (positive control)? Each Confirmation is CANCELLED; nothing is deleted. Also reads the Name field and any error under it.
import { start } from './lib.mjs';
const OUT = 'q26'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const pop = async () => T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 900);
page.on('dialog', async d => { console.log('NATIVE DIALOG', d.type(), d.message()); await d.dismiss(); });
for (const NAME of ['BT-S12-10 Short Branch', 'BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest']) await step(NAME.slice(0, 20), async () => {
  await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); await page.locator('main input:visible').first().fill(NAME); await page.waitForTimeout(3500);
  await page.locator('main tbody tr', { hasText: NAME }).first().locator('td').first().click({ force: true }); await page.waitForTimeout(4500);
  await page.locator('main').getByText('edit_note', { exact: true }).first().click({ force: true }); await page.waitForTimeout(3000);
  const ed = page.locator('.q-dialog:visible').filter({ hasText: 'Edit Customer' }); const nm = ed.locator('input').first(); console.log('NAME VALUE', JSON.stringify(await nm.inputValue()), 'len', (await nm.inputValue()).length, 'maxlength', await nm.getAttribute('maxlength'));
  const reqs = []; page.on('request', q => { if (q.method() !== 'GET') reqs.push(q.method() + ' ' + q.url().split('?')[0]); });
  const t0 = Date.now(); const ld = await page.locator('.q-dialog:visible .q-inner-loading').first().waitFor({ state: 'hidden', timeout: 40000 }).then(() => 'cleared').catch(() => 'STILL LOADING'); console.log('SPINNER', ld, Date.now() - t0, 'ms'); const db = ed.locator('button').filter({ hasText: /^\s*delete\s*$/i }).first(); const bb = await db.boundingBox(); console.log('BOX', JSON.stringify(bb)); const top = await page.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y); return e ? e.outerHTML.slice(0, 200) : null; }, [bb.x + bb.width / 2, bb.y + bb.height / 2]); console.log('TOP ELEMENT', top); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.waitForTimeout(4000);
  console.log('AFTER DELETE', NAME.slice(0, 20), await pop()); console.log('WRITES', JSON.stringify(reqs)); console.log('ERRORS', JSON.stringify((await ed.locator('.q-field--error, .q-field__messages').allInnerTexts()).map(T).filter(Boolean)));
  await ed.locator('input').first().scrollIntoViewIfNeeded(); await dump('after-delete-' + NAME.slice(0, 12).replace(/\W/g, ''));
  const conf = page.locator('.q-dialog:visible').filter({ hasText: /Are you sure|Confirmation/ }); if (await conf.count()) { await conf.last().locator('button').filter({ hasText: /^\s*cancel\s*$/i }).last().click(); await page.waitForTimeout(1200); console.log('CONFIRMATION CANCELLED'); }
  for (let i = 0; i < 3 && await page.locator('.q-dialog:visible').count(); i++) { await page.keyboard.press('Escape'); await page.waitForTimeout(800); } });
await r.browser?.close?.(); process.exit(0);
