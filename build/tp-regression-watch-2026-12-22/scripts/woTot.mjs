import {boot} from './a.mjs';
const s=await boot('b3c8c820-f815-4cf1-8938-10956c5ee71a');
const r=await s.A('GET','/api/work-orders/view/669d2b18-f535-4467-ab54-ebbe81343b43'); const w=r.j.data.work_order;
console.log(JSON.stringify(Object.fromEntries(Object.entries(w).filter(([k])=>/tax|total|subtotal|parts|labou?r/i.test(k)&&typeof w[k]!=='object'))).slice(0,700));
await s.close();
