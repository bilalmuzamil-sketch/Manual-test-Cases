// Read only: is BT-REL-11's invoice (S2-43583) waiting in QB Unexported, and what does Settings → QuickBooks show?
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p23'; const K = await start(OUT, '/reports'); const { page, T, dump, step, location, r, go, mclick } = K; const OUTR = {};
console.log('LOCATION', await K.ensureLoc());
await step('qbsettings', async () => { await go('/administration'); await page.locator('.q-item, a').filter({ hasText: /^\s*account_balance\s*QuickBooks\s*$/ }).first().click(); await page.waitForTimeout(5000); const t = T(await page.locator('main').innerText()); OUTR.qbSettings = t.slice(0, 600); console.log('QB SETTINGS', t.slice(0, 600)); await dump('quickbooks-settings', true); });
await step('unexported', async () => { await go('/reports'); await mclick(page.locator('.nav-left-section').getByText('QB Unexported', { exact: true }).first()); await page.waitForTimeout(7000); const tabs = (await page.locator('main .q-tab').allInnerTexts()).map(T); OUTR.tabs = tabs; console.log('TABS', JSON.stringify(tabs));
  const s = page.locator('main input:visible').first(); if (await s.count()) { await s.fill('S2-43583'); await page.waitForTimeout(5000); } const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(Boolean); OUTR.searchRows = rows.slice(0, 10); console.log('ROWS', JSON.stringify(rows.slice(0, 10))); await dump('qb-unexported-search-S2-43583', true); });
fs.writeFileSync('records-p23.json', JSON.stringify(OUTR, null, 1));
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
