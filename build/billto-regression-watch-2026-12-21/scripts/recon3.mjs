import {boot} from './a.mjs';
const s=await boot(process.argv[2]);
const v=await s.A('GET','/api/vehicles?limit=5'); console.log(JSON.stringify((v.j.data.collection||v.j.data)[0]).slice(0,900));
const p=await s.A('GET','/api/inventory/parts?limit=3&search=99690'); console.log(JSON.stringify(p.j.data.collection[0]).slice(0,1200));
const c=await s.A('GET','/api/customers?limit=3&search=QA11885'); console.log(c.status, JSON.stringify(c.j).slice(0,1200));
const cat=await s.A('GET','/api/inventory/categories'); console.log(JSON.stringify(cat.j).slice(0,300));
await s.close();
