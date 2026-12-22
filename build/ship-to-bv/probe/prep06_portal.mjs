// Ship To preparation, VIEW ONLY: avatar menu (top right) -> "Customer Portal" on the Ship To site; which address opens and what it shows.
import { boot } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const BR = process.env.BR || 'sv13430', OUT = `${process.env.OUT}/portal`; fs.mkdirSync(OUT, { recursive: true });
const { page } = await boot(BR, '/customers', 'admin'); page.setDefaultTimeout(12000); const ctx = page.context();
const T = s => (s || '').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
await page.waitForTimeout(2000);
await page.locator('header .q-avatar:visible, header button:visible').filter({ hasText: /^\s*AS\s*$/ }).last().click(); await page.waitForTimeout(1500);
console.log('MENU', T((await page.locator('.q-menu:visible').allInnerTexts()).join(' | ')).slice(0, 500)); await page.screenshot({ path: OUT + '/menu.png' });
const it = page.locator('.q-menu:visible').getByText(/Customer Portal/).first(); console.log('item', await it.count());
if (await it.count()) { const pop = ctx.waitForEvent('page', { timeout: 10000 }).catch(() => null); await it.click(); const p = (await pop) || page; await p.waitForTimeout(9000);
  console.log('PORTAL', p === page ? 'same tab' : 'new tab', p.url().split('?')[0], '|', T(await p.locator('body').innerText().catch(() => '')).slice(0, 700)); await p.screenshot({ path: OUT + '/portal.png' });
  const v = await p.evaluate(() => document.querySelector('meta[name="app-version"]')?.content || ''); console.log('version', v); }
await ctx.browser().close(); process.exit(0);
