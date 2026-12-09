// Look for a past day on which the organization has no invoices (Customer Invoice export answers "Empty export").
import { start } from './lib.mjs';
import { exportInvoices } from './common.mjs';
const OUT = 'p09'; const K = await start(OUT, '/reports'); const { location, r, dump, step } = K;
console.log('LOCATION', await location());
for (const d of ['01/04/2021', '03/03/2022', '12/09/2026']) await step('exp' + d, async () => { const o = await exportInvoices(K, d, d, null); console.log('EXPORT', JSON.stringify(o)); await dump('exp-' + d.replace(/\//g, '-')); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
