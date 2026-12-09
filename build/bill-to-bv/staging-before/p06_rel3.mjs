// BT-REL-3: pick both parts, complete, invoice today (not paid); read the Finance tab back.
import { start } from './lib.mjs';
import { P, recs, woFlow } from './common.mjs';
const OUT = 'p06'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const { REC, save } = recs(); const W = woFlow(K);
console.log('LOCATION', await location());
await page.goto(REC.rel3WO.url); await page.waitForTimeout(5000);
await step('pick', async () => { await W.pickAll(); await dump('after-pick', true); });
await step('complete', async () => { await page.reload(); await page.waitForTimeout(4000); await W.complete(); await dump('after-complete', true); });
await step('invoice', async () => { const t = await W.invoice(REC.rel3WO.url, null); Object.assign(REC.rel3WO, W.readInv(t)); save(); console.log('REL3', JSON.stringify(REC.rel3WO)); await dump('finance', true); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
