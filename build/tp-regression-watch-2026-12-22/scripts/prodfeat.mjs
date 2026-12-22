import fs from 'fs';
const API='https://api.shopview.com', APP='https://app.shopview.com'; const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'};
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); const r0=await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); const ck=r0.headers.getSetCookie().map(c=>c.split(';')[0]).find(c=>/PHPSESSID/.test(c));
await fetch(API+'/api/iam/change-location',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({workplace_id:'555206ea-2a33-4ca1-a29a-5431b0f7648c',workplace_timezone:'Asia/Karachi'})});
for(const p of ['/api/pricing/tiers/options','/api/work-orders/view/d1303a47-97bd-4fd0-a5ac-33f478d0e88d']){ const r=await fetch(API+p,{headers:{...H,Cookie:ck}}); const t=await r.text(); console.log(r.status,p,t.length, (t.match(/"(bill_to[a-z_]*|billTo[A-Za-z]*|priced_by|pricedBy)"/g)||[]).slice(0,6).join(','), t.slice(0,120)); }
