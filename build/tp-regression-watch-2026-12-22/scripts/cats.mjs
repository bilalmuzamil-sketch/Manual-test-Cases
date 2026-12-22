import {boot} from './a.mjs'; import {PROD} from './lib.mjs';
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const c=(await s.A('GET','/api/inventory/categories')).j.data.collection; console.log('count',c.length, JSON.stringify(c.filter(x=>/uncateg/i.test(x.label))));
await s.close();
