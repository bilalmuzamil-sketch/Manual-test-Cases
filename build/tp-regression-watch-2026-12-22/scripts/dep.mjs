import fs from 'fs';
const API='https://api.shopview.com', APP='https://app.shopview.com'; const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'}; let ck;
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); const r0=await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); ck=(r0.headers.getSetCookie().map(c=>c.split(';')[0]).find(c=>/PHPSESSID/.test(c)));
for(const p of ['/api/departments','/api/workplaces/departments','/api/organizations/departments','/api/departments/list','/api/staff/departments','/api/workplaces/b2fa63d5-02c8-46b1-95cf-ab44d96cdbbd/departments']){ const r=await fetch(API+p,{headers:{...H,Cookie:ck}}); console.log(r.status,p,(await r.text()).slice(0,300)); }
