// 10 Dec 2026 — qb1 READ ONLY: Work Orders page, Estimates tab, at the current location: is our S12289-20242 listed? Open it from the list.
import { start } from './lib.mjs';
const OUT = 'q31'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const items = async () => JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T));
await step('classification', async () => { await go('/workorders?tab=all'); await page.waitForTimeout(4000);
  await page.locator('main').getByText(/^\s*Classification\s*$/).first().click({ force: true }); await page.waitForTimeout(1500); console.log('CLASS OPTIONS', await items(), T((await page.locator('.q-menu:visible').allInnerTexts()).join('|')).slice(0, 300));
  const nc = page.locator('.q-menu:visible').getByText(/No Charge/i).first(); if (await nc.count()) { await nc.click({ force: true }); await page.waitForTimeout(3500); } await page.keyboard.press('Escape'); await page.waitForTimeout(2500);
  const rows = (await page.locator('main tbody tr').allInnerTexts()).map(x => T(x).slice(0, 140)).filter(Boolean); console.log('NC ROWS', rows.length, JSON.stringify(rows.slice(0, 5))); await dump('no-charge-list', true);
  const row = page.locator('main tbody tr:visible').filter({ hasText: /S\d+-\d+/ }).first(); if (await row.count()) { await row.locator('td').nth(2).click({ force: true }); await page.locator('main .q-tab').first().waitFor({ timeout: 30000 }).catch(() => {}); await page.waitForTimeout(4000);
    console.log('OPENED', page.url(), T(await page.locator('main').innerText()).slice(0, 250));
    const mvs = page.locator('main button:visible').filter({ hasText: /^more_vert$/ }); for (let i = 0; i < await mvs.count(); i++) { await mvs.nth(i).click({ force: true }); await page.waitForTimeout(900); const it = await items(); console.log('MENU', i, it); await page.keyboard.press('Escape'); await page.waitForTimeout(400); if (/Convert to/.test(it)) { await dump('no-charge-wo-menu'); break; } } } });
await r.browser?.close?.(); process.exit(0);
