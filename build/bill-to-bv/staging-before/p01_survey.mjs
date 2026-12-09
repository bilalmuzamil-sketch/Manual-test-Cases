// Read-only survey of staging for the Bill To release-day "before" values (9 Dec 2026).
import { start, A } from './lib.mjs';
const OUT = 'p01'; const K = await start(OUT, '/workorders'); const { r, page, T, dump, step, go, dlg, mclick, fld, location } = K;
const api = async p => { const x = await r.ctx.request.get('https://api.staging.shopview.com' + p).catch(e => ({ status: () => 'ERR', text: async () => String(e) })); return [x.status(), (await x.text()).slice(0, 600)]; };
console.log('MARKER', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null), '| LOCATION', await location());
console.log('IBS', JSON.stringify(await api('/api/ibs/settings')));
console.log('USER', JSON.stringify(r.user && { org: r.user.organization_id, wp: r.user.workplace_id, tz: r.user.timezone }).slice(0, 300));
await step('invdesign', async () => { await go('/administration/invoice-details'); await dump('invoice-details', true); });
await step('reports', async () => { await go('/reports'); const t = await dump('reports', true); console.log('REPORTS', T(t).slice(0, 1500)); console.log('BTNS', JSON.stringify((await page.locator('main button:visible').allInnerTexts()).map(T))); });
await step('export', async () => { await mclick(page.locator('main button:visible', { hasText: /Export/ }).first()); await page.waitForTimeout(2000); console.log('EXPORT LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents())); await dump('export-dialog'); await page.keyboard.press('Escape'); });
await step('cust', async () => { await go('/customers'); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill('Test-SV-11638 Customer A'); await page.waitForTimeout(3500);
  await page.locator('main').getByText('Test-SV-11638 Customer A', { exact: true }).first().click(); await page.waitForTimeout(3500); const t = await dump('custA', true); console.log('CUST TABS', JSON.stringify((await page.locator('main .q-tab').allInnerTexts()).map(T)));
  await mclick(page.locator('main button:visible, main i').filter({ hasText: /^edit_note$/ }).first()); await page.waitForTimeout(2500); console.log('EDITCUST LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents())); await dump('editcust'); await page.keyboard.press('Escape'); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
