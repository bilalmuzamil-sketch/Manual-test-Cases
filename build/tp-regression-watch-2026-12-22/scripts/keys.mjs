import {boot} from './a.mjs'; import {PROD} from './lib.mjs';
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a');
for(const wo of process.argv.slice(2)){ const ls=(await s.A('GET','/api/work-orders/lines/'+wo)).j.data.collection; const pr=ls.flatMap(l=>l.part_requests||[]).slice(-1)[0]; console.log(wo.slice(0,8), pr?Object.keys(pr).filter(k=>/pric|tier|source|snapshot/i.test(k)).map(k=>k+'='+JSON.stringify(pr[k])).join(' '):'none'); }
for(const u of ['/api/pricing/tiers','/api/tiers','/api/pricing-tiers','/api/settings/pricing/tiers']){ const r=await s.A('GET',u); console.log(u,r.status,JSON.stringify(r.j).slice(0,100)); }
await s.close();
