// Read only: has Bill To reached staging (build v26.48.3-12d4bd9)? Look for "Bill Invoices To" on a customer page and "Bill To" on a work order card.
import { start } from './lib.mjs';
const OUT = process.env.OUT || "p26"; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const REC = JSON.parse((await import('fs')).readFileSync('records.json'));
await step('check', async () => { await page.goto(REC.rel5New.url); await page.waitForTimeout(4000); const t = T(await page.locator('main').innerText()); console.log('VERSION', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null)); console.log('CUSTOMER HAS Bill Invoices To:', /Bill Invoices To/.test(t), '| Pays for:', /Pays for/i.test(t)); await dump('customer', true);
  await page.goto(REC.rel5bNewWO.url); await page.waitForTimeout(4000); const w = T(await page.locator('main').innerText()); console.log('WO CARD HAS Bill To:', /Bill To/.test(w)); await dump('wo', true); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
