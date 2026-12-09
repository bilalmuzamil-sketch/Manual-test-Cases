// Read-only: what state did BT-REL-9's work order reach after the duplicate-VIN warning was hit?
import { start } from './lib.mjs';
import { recs } from './common.mjs';
const K = await start('p13'); const { page, T, dump, r } = K; const { REC } = recs(); console.log('LOC', await K.ensureLoc());
for (const u of [REC.rel9Customer.url.replace(/\/work-orders.*/, '/work-orders'), REC.rel9Customer.url.replace(/\/work-orders.*/, '/assets'), REC.rel3Customer.url.replace(/\/work-orders.*/, '/assets')]) { await page.goto(u); await page.waitForTimeout(5000); const t = await dump('view', true); console.log(u, T(t).slice(0, 900)); }
await r.browser?.close?.(); process.exit(0);
