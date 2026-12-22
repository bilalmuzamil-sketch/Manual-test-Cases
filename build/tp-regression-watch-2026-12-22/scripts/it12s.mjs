import fs from 'fs'; import {boot} from './a.mjs'; import {EV} from './lib.mjs';
const s=await boot('b3c8c820-f815-4cf1-8938-10956c5ee71a');
const body={id:'00000000-0000-4000-8000-000000000012',name:'ZZAUTOTEST TP item12 old tab',categories:[],rules:[{type:'markup_for_interval',min_cost:1,max_cost:2500,markup:'800.00',margin:'88.89'}]};
const out={};
for(const u of ['/api/pricing-rules/change-matrix','/api/pricing-rules/matrix','/api/pricing-rules/remove-matrix']){ const r=await s.A('POST',u,u.endsWith('remove-matrix')?{id:body.id}:body); out[u]={status:r.status,body:r.j}; console.log(u,r.status,JSON.stringify(r.j).slice(0,300)); }
fs.writeFileSync(EV+'/stg-item12-old-endpoints.json',JSON.stringify(out,null,1));
const l=(await s.A('GET','/api/pricing/matrices?search=ZZAUTOTEST%20TP%20item12')).j; console.log('ZZ item12 matrices on staging after:',JSON.stringify(l.data?.collection?.length));
await s.close();
