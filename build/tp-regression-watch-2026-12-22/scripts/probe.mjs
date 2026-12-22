import {boot} from './a.mjs'; import {PROD} from './lib.mjs';
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a');
for(const u of process.argv.slice(2)){ const r=await s.A('GET',u); console.log(r.status,u,JSON.stringify(r.j).slice(0,+(process.env.N||350))); }
await s.close();
