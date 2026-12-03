// Prepaid customer: work order invoiced with Invoice Date Oct 5, 2026 (the "before" due date), and work order 1 complete, not invoiced.
import { start } from './lib.mjs';
import { woKit } from './wolib.mjs';
import fs from 'fs';
const OUT = 'b08b'; const K = await start(OUT); const { r, page, T, step, location } = K; const { makeWO } = woKit(K);
const REC = JSON.parse(fs.readFileSync('records.json')); const save = () => fs.writeFileSync('records.json', JSON.stringify(REC, null, 1));
console.log('LOCATION', await location());
await step('invoiced', async () => { if (REC.prepaidInvoice?.invoiced) return; REC.prepaidInvoice = await makeWO(REC.prepaidCustomer.url, '200', '10/05/2026'); save(); console.log('PREPAID INVOICE', JSON.stringify(REC.prepaidInvoice)); });
await step('wo1', async () => { if (REC.prepaidWO1?.number) return; REC.prepaidWO1 = await makeWO(REC.prepaidCustomer.url, '150', null); save(); console.log('PREPAID WO1', JSON.stringify(REC.prepaidWO1)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
