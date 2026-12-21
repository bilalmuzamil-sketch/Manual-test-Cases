import {start,PROD} from './lib.mjs';
const s=await start('/tmp/qabt',{width:1400,height:900},1);
const A=async(m,p,b)=>{const r=await s.page.evaluate(async([m,p,b,base])=>{const x=await fetch(base+p,{method:m,credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:m==='GET'?undefined:JSON.stringify(b||{})});const t=await x.text();let j;try{j=JSON.parse(t)}catch(e){j=t};return {status:x.status,j};},[m,p,b,PROD?'https://api.shopview.com':'https://api.staging.shopview.com']);return r;};
const w=await A('GET','/api/staff/my-workplaces'); console.log((w.j.data.collection||[]).map(x=>[x.id,x.name,x.timezone,x.remit_to===x.id?'self':x.remit_to]).map(x=>x.join(' ')).join('\n'));
const me=await A('GET','/api/auth/me'); console.log('me',me.status, JSON.stringify(me.j).slice(0,200));
await s.close();
