import {boot} from './a.mjs';
const s=await boot(process.argv[2]);
const v=await s.A('GET','/api/vehicles?limit=300'); const vs=(v.j.data?.collection||v.j.data?.vehicles||v.j.data||[]);
console.log('veh',v.status,Array.isArray(vs)?vs.length:Object.keys(v.j.data||{}));
const good=(Array.isArray(vs)?vs:[]).filter(x=>(x.vin||'').length===17).slice(0,8).map(x=>[x.id,x.vin,x.company_id||x.company?.id,x.company_name||x.company?.name].join(' '));
console.log(good.join('\n'));
const p=await s.A('GET','/api/inventory/parts?limit=200&search='); const ps=p.j.data?.collection||[];
console.log('parts',p.status,ps.length); console.log(ps.filter(x=>Number(x.quantity)>=2&&Number(x.sell_price||x.price)>0).slice(0,8).map(x=>[x.id,x.part_number,x.description,x.quantity,x.sell_price,x.cost,x.part_category_id||x.category_id].join(' | ')).join('\n'));
await s.close();
