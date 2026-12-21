import {start,PROD} from './lib.mjs';
export async function boot(wp){ const s=await start('/tmp/qabt',{width:1600,height:1100},2);
 const base=PROD?'https://api.shopview.com':'https://api.staging.shopview.com';
 s.A=async(m,p,b)=>s.page.evaluate(async([m,p,b,base])=>{const x=await fetch(base+p,{method:m,credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:m==='GET'?undefined:JSON.stringify(b||{})});const t=await x.text();let j;try{j=JSON.parse(t)}catch(e){j=t};return {status:x.status,j};},[m,p,b,base]);
 if(wp){ const tz={'555206ea-2a33-4ca1-a29a-5431b0f7648c':'Asia/Karachi'}[wp]||'America/Edmonton'; const r=await s.A('POST','/api/iam/change-location',{workplace_id:wp,workplace_timezone:tz}); await s.page.evaluate(([wp,tz])=>{localStorage.setItem('location',wp);localStorage.setItem('timezone',tz);},[wp,tz]); console.log('loc',r.status); }
 return s; }
