// Our completed line on S13755-19858: change Tech Time to 1.75 and Save & Close; Status to Authorized, Save & Close; Status to Complete, Save & Close. What each press asks.
import { open, T } from './common.mjs'; import { S } from './fin.mjs'; const k = await open('p86', '/workorders'), { page, step, log, done } = k; const dlg = () => page.locator('.q-dialog:visible').last();
page.on('response', async r => { if (r.request().method() !== 'GET' && /\/api\/(work-orders|lines|services)/.test(r.url())) log('CALL', r.url().split('/api/')[1].slice(0, 80), r.status(), r.status() > 299 ? (await r.text().catch(() => '')).slice(0, 250) : ''); });
const row = async () => T(await page.locator('tbody tr:visible').filter({ hasText: 'Brake job' }).first().innerText());
const go = async () => { await page.getByText('Test-SV-13755 Brake job').filter({ visible: true }).last().click(); await page.waitForTimeout(3500); };
const status = async v => { await dlg().locator('.q-field').filter({ hasText: 'Status' }).first().click(); await page.waitForTimeout(1000); log('CHOICES', (await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T)); await page.locator('.q-menu:visible .q-item').filter({ hasText: v }).last().click(); await page.waitForTimeout(700); };
const sv = async () => { await dlg().locator('button').filter({ hasText: 'Save & Close' }).click(); await page.waitForTimeout(4500); log('ASKS', await k.popt(300)); };
await step('open', async () => { await page.goto(`https://${process.env.BR}.qa.shopview.com/workorders/${S.wo || S.wo1}/lines`); await page.waitForTimeout(7000); log(await row()); });
await step('tech', async () => { await go(); log(await k.fields()); const t = dlg().locator('.q-field').filter({ hasText: 'Tech Time' }).first().locator('input'); log('EDITABLE', await t.isEditable()); await t.fill('1.75'); await sv(); log(await row()); });
await step('auth', async () => { await go(); await status('Authorized'); await sv(); await k.shot('auth'); log(await row()); });
await step('complete', async () => { await go(); await status('Complete'); await sv(); await k.shot('complete'); log(await row()); });
await done();
