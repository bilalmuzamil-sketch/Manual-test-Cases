import {boot} from './a.mjs';
const s=await boot(process.argv[2]);
const r=await s.A('GET','/api/work-orders?pagination[page]=1&pagination[rowsPerPage]=40&search=&showMyWorkOrders=0');
const w=r.j.data.work_orders; console.log(Object.keys(w[0]).join(','));
console.log(JSON.stringify(w[0]).slice(0,2500));
await s.close();
