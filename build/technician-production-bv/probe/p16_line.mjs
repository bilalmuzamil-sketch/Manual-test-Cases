// Our work order: add a line by hand (title, technician Ana, labor rate, Estimated Time, Line Approved), look at the line's own controls.
import { open, T } from './common.mjs'; import fs from 'fs'; const k = await open('p16', '/workorders'), { page, step, log, done } = k; const S = JSON.parse(fs.readFileSync(process.env.OUT + '/../seed.json'));
const dlg = () => page.locator('.q-dialog:visible').last(), f = l => dlg().locator('.q-field').filter({ hasText: l }).first();
await step('page', async () => { await page.goto(`https://${process.env.BR}.qa.shopview.com/workorders/${S.wo}/lines`); await page.waitForTimeout(5000); });
await step('add', async () => { await page.locator('button:visible').filter({ hasText: /new line/i }).first().click(); await page.waitForTimeout(1500);
  await f('Title').locator('input,textarea').first().fill('Test-SV-13755 Brake job'); await page.keyboard.press('Tab');
  await f('Add Technician').locator('input').first().click(); await page.waitForTimeout(400); await page.keyboard.type('Test-SV'); await page.waitForTimeout(1500); log('TECHS', await k.popt(400)); await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Ana' }).first().click(); await page.waitForTimeout(500); await dlg().getByText('New Line').first().click();
  await f('Labor Rate').click(); await page.waitForTimeout(900); const o = page.locator('.q-menu:visible .q-item'); log('RATES', await o.count(), T(await o.first().innerText())); await o.first().click(); await page.waitForTimeout(400);
  await f('Estimated Time').locator('input').fill('2'); await dlg().locator('.q-checkbox').filter({ hasText: 'Line Approved' }).click(); await k.shot('filled'); log('F', await k.fields());
  await dlg().locator('button').filter({ hasText: 'Save & Close' }).click(); await page.waitForTimeout(4000); log('AFTER', await k.popt(300)); });
await step('look', async () => { await k.shot('lines'); log('BODY', T(await page.locator('main, .q-page-container').first().innerText()).slice(0, 1500)); log('B', await page.locator('main button, .q-page-container button').evaluateAll(a => a.filter(x => x.offsetParent).map(x => (x.innerText || '').replace(/\s+/g, ' ').slice(0, 25) + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.getAttribute('data-test-id') || '')).slice(0, 60))); });
await done();
