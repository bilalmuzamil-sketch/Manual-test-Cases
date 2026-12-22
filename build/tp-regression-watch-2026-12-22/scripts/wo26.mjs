import {boot} from './a.mjs';
const s=await boot('b3c8c820-f815-4cf1-8938-10956c5ee71a');
let c=[]; for(const [wp,tz] of [['b3c8c820-f815-4cf1-8938-10956c5ee71a','America/Edmonton'],['f8a8b802-7780-4b16-bf10-343caeb616b2','America/Edmonton'],['d5366a95-582d-4a06-96e2-20f8cb937866','America/Edmonton']]){ await s.A('POST','/api/iam/change-location',{workplace_id:wp,workplace_timezone:tz}); for(const q of ['S2-48426','48426']){ const l=(await s.A('GET','/api/work-orders?search='+q+'&tab=all')).j; const w=l.data?.work_orders||[]; if(w.length){c=w; console.log('found at',wp,q); break;} } if(c.length) break; } console.log('n',c.length, c[0]?Object.keys(c[0]).join(',').slice(0,400):JSON.stringify(l).slice(0,200));
const hit=c.find(x=>JSON.stringify(x).includes('48426')); if(!hit){await s.close(); process.exit(0);}
const id=hit.id||hit.work_order_id; const w=(await s.A('GET','/api/work-orders/view/'+id)).j.data.work_order;
const pick={}; for(const [k,v] of Object.entries(w)) if(/compan|bill|payer|status|number/i.test(k)) pick[k]=typeof v==='object'&&v?JSON.stringify(v).slice(0,120):v; console.log(JSON.stringify(pick).slice(0,1200));
await s.close();
