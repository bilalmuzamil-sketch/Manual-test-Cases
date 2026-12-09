// Read only: Work Orders page view switch (Board View / Tech View), an asset's Maintenance tab buttons.
import { start } from './lib.mjs';
const OUT = 'q16'; const { page, dump, step, go, r } = await start(OUT, '/workorders');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
await step('views', async () => { await go('/workorders?tab=work_orders'); await page.waitForTimeout(2500); await dump('wo-page', true);
  const ar = await page.locator('main [aria-label]:visible').evaluateAll(es => es.map(e => e.getAttribute('aria-label'))); console.log('WO ARIA', JSON.stringify([...new Set(ar)].slice(0, 40)));
  const tips = []; for (const b of await page.locator('main button:visible').all()) { await b.hover({ force: true }).catch(() => {}); await page.waitForTimeout(500); const t = await page.locator('.q-tooltip:visible').allInnerTexts(); if (t.length) tips.push(T(await b.innerText()) + '=>' + t.join('|')); } console.log('WO TIPS', JSON.stringify(tips)); });
await step('maint', async () => { await go('/customers/vehicle/01e3f81a-a922-45ae-9778-17a0e9ffaa30/maintenance?companyId=f51d990c-2cbf-41fe-bd97-317696504074'); await page.waitForTimeout(3000); const t = await dump('asset-maintenance', true); console.log('MAINT', T(t).slice(T(t).indexOf('Maintenance'), T(t).indexOf('Maintenance') + 500)); console.log('MBTN', JSON.stringify([...new Set((await page.locator('main button:visible').allInnerTexts()).map(T))])); });
await r.browser.close();
