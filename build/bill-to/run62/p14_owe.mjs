// p14_owe.mjs — 9 Dec 2026: prove on qb1 (a) a customer on "Net 30" with a $500 limit can be made by the Edit Customer call, (b) owe() leaves exactly $600.00 unpaid.
import { session, customer, setCustomer, owe, EXEMPT } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const o = {}; const c = await customer(a, 'BT-P14 Probe'); o.c = c.status;
o.set = await setCustomer(a, c.id, 'BT-P14 Probe', { credit_term: 'Net 30', credit_limit: 500, shop_supplies_charge: 0 }, EXEMPT);
const v = await a.call('/api/customers/view/' + c.id); o.view = JSON.stringify(v.j).match(/"credit_(term|limit)[^,]*,?/g);
o.owe = await owe(a, c.id, '600.00'); fs.mkdirSync('p14', { recursive: true }); fs.writeFileSync('p14/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1));
