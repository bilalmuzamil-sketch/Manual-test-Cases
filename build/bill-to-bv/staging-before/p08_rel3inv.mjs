// BT-REL-3: invoice today (nothing paid); read the Finance tab back and save the invoice PDF.
import { start } from './lib.mjs';
import { recs, woFlow } from './common.mjs';
import fs from 'fs';
const OUT = 'p08'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const { REC, save } = recs(); const W = woFlow(K);
console.log('LOCATION', await location());
await step('invoice', async () => { const t = await W.invoice(REC.rel3WO.url, null); Object.assign(REC.rel3WO, W.readInv(t)); save(); console.log('REL3', JSON.stringify(REC.rel3WO)); await dump('finance', true); });
await step('pdf', async () => { const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 30000 }), page.locator('main button:visible, main i').filter({ hasText: /^get_app$/ }).first().click()]); console.log('PDF NAME', dl.suggestedFilename()); fs.mkdirSync('pdf', { recursive: true }); await dl.saveAs('pdf/BT-REL-3-invoice-before.pdf'); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
