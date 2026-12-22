import {boot} from './a.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c');
for(const u of ['/api/inventory/categories','/api/parts-catalogue/categories']){ const r=await s.A('GET',u); console.log(u,r.status,JSON.stringify(r.j).match(/.{0,80}ZZAUTOTEST TP tax exempt.{0,200}/)?.[0]); }
await s.close();
