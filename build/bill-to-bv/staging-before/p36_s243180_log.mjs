// Read only: the Work Order Log (menu -> "Audit Log") and Finance tab of staging work order S2-43180 (Credit Terms test record, Prepaid customer),
// to see who invoiced / reversed it and when (ChatGPT's QuickBooks after-check saw S2-43180 created, deleted and re-created on Dec 7).
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p36'; const K = await start(OUT, '/workorders'); const { page, T, dump, step, go, location, r } = K;
await step('log', async () => { await go('/workorders/4ba6fa63-3ccf-4d4b-847d-2869af87b35b/finance'); await page.waitForTimeout(4000); const f = T(await page.locator('main').last().innerText()); console.log('FINANCE', f.slice(0, 900)); await dump('finance', true);
  await page.locator('main button:visible').filter({ hasText: /^more_vert$/ }).first().click({ force: true }); await page.waitForTimeout(1000);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Audit Log/ }).first().click({ force: true }); await page.waitForTimeout(4000);
  const d = page.locator('.q-dialog:visible').last(); for (let i = 0; i < 8; i++) { await d.locator('.scroll, .q-table__middle').first().evaluate(e => e.scrollTop = e.scrollHeight).catch(() => {}); await page.waitForTimeout(600); }
  const t = T(await d.innerText()); fs.writeFileSync(OUT + '/work-order-log.txt', t); console.log('LOG', t.slice(0, 3500)); await dump('work-order-log'); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
