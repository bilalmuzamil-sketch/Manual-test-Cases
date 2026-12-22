import {boot} from './a.mjs'; import {PROD} from './lib.mjs';
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a');
for(const n of ['Uncategorized','uncategorized','Uncategorized ']){ const r=await s.A('POST','/api/parts-catalogue/add-category',{name:n,isTaxExempt:false}); console.log(JSON.stringify(n),r.status,JSON.stringify(r.j).slice(0,200)); }
const c=(await s.A('GET','/api/inventory/categories')).j.data.collection; console.log(JSON.stringify(c.filter(x=>/uncateg/i.test(x.label))));
await s.close();
