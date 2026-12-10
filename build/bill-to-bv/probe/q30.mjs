// 10 Dec 2026 — qb1 READ ONLY: our asset's Maintenance tab and Work Orders tab (is S12289-20242 still there?), and a global search for it.
import { start } from './lib.mjs';
const OUT = 'q30'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const ASSET = '/customers/vehicle/b94980d6-c31e-4a7a-864f-b839dd1cfd4d/work-orders?companyId=f54f1659-49e6-49c7-8b5d-dfccba4cc479';
await step('asset', async () => { await go(ASSET); await page.waitForTimeout(5000); const t = T(await page.locator('main').last().innerText()); console.log('ASSET WO TAB', t.slice(t.indexOf('Work Orders'), t.indexOf('Work Orders') + 500));
  await page.locator('main .q-tab', { hasText: /^\s*Maintenance/ }).first().click(); await page.waitForTimeout(4000); const m = T(await page.locator('main').last().innerText()); console.log('MAINT', m.slice(m.indexOf('Schedules'), m.indexOf('Schedules') + 400)); await dump('maint', true); });
await step('search', async () => { await go('/workorders?tab=all'); await page.waitForTimeout(4000); const s = page.locator('main input:visible').first(); if (await s.count()) { await s.fill('S12289-20242'); await page.waitForTimeout(4000); }
  console.log('WO SEARCH', JSON.stringify((await page.locator('main tbody tr').allInnerTexts()).map(x => T(x).slice(0, 150)))); await dump('wo-search', true); });
await r.browser?.close?.(); process.exit(0);
