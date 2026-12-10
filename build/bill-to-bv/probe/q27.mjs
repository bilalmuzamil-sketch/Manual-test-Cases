// 10 Dec 2026 — qb1 READ ONLY: (1) Settings -> Work Orders: "Internal Work Orders" switch state; (2) BT-S15-2's work order: its menus
// (is "Convert to No Charge" offered?); (3) Customers -> Maintenance reminders: a due service row's menu (is "Create work order" offered?). Menus closed with Escape.
import { start } from './lib.mjs';
const OUT = 'q27'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const items = async () => JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T));
const esc = async () => { for (let i = 0; i < 3; i++) { await page.keyboard.press('Escape').catch(() => {}); await page.waitForTimeout(400); } };
await step('setting', async () => { await go('/administration/settings'); await page.locator('main .q-tab', { hasText: /^\s*Work Orders\s*$/ }).first().click(); await page.waitForTimeout(3000);
  const tg = page.locator('main .q-toggle', { hasText: /Internal Work Orders/i }).first(); console.log('IWO TOGGLE', await tg.count() ? await tg.getAttribute('aria-checked') : 'not found', T(await page.locator('main').innerText()).slice(0, 500)); await dump('settings-work-orders', true); });
await step('wo-menus', async () => { await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); await page.locator('main input:visible').first().fill('BT-S15-2 Fleet'); await page.waitForTimeout(3500);
  await page.locator('main tbody tr', { hasText: 'BT-S15-2 Fleet' }).first().locator('td').first().click({ force: true }); await page.waitForTimeout(4500); await page.locator('main .q-tab', { hasText: /^\s*Work Orders/ }).first().click(); await page.waitForTimeout(3000);
  console.log('WO ROWS', JSON.stringify((await page.locator('main tbody tr').allInnerTexts()).map(x => T(x).slice(0, 90))));
  await page.locator('main tbody tr:visible').filter({ hasText: /[A-Z]\d/ }).first().locator('td').nth(1).click({ force: true }); await page.waitForTimeout(4500); console.log('WO', page.url());
  const mv = page.locator('main button:visible').filter({ hasText: /^more_vert$/ }); const n = await mv.count(); console.log('MORE N', n);
  for (let i = 0; i < n; i++) { await mv.nth(i).click({ force: true }); await page.waitForTimeout(1000); console.log('MENU', i, await items()); await esc(); } await dump('wo-page', true); });
await step('reminders', async () => { await go('/customers'); await page.locator('main .q-tab, main a, main button', { hasText: /^\s*Maintenance reminders\s*$/ }).first().click(); await page.waitForTimeout(4000);
  const cl = page.locator('main').getByText(/Clear all filters/i).first(); if (await cl.count()) { await cl.click(); await page.waitForTimeout(3500); }
  console.log('REMINDERS', T(await page.locator('main').innerText()).slice(0, 1200)); await dump('maintenance-reminders', true);
  const rows = page.locator('main tbody tr:visible').filter({ hasText: /Due|Overdue/ }); console.log('DUE ROWS', await rows.count());
  for (let i = 0; i < Math.min(await rows.count(), 6); i++) { const row = rows.nth(i); const b = row.locator('button').filter({ hasText: /more_vert|more_horiz/ }).last(); if (!(await b.count())) continue; await b.click({ force: true }); await page.waitForTimeout(1000);
    const it = await items(); console.log('ROW', i, T(await row.innerText()).slice(0, 120), 'MENU', it); await esc(); if (/Create work order/i.test(it)) { console.log('FOUND Create work order'); break; } } });
await r.browser?.close?.(); process.exit(0);
