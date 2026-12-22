import fs from 'fs';
const API='https://api.shopview.com', APP='https://app.shopview.com'; const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'};
const [u,pw]=fs.readFileSync('/tmp/prod/creds.tptech','utf8').trim().split('\n');
const r=await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); console.log('login',r.status,(await r.text()).slice(0,200));
const ck=r.headers.getSetCookie().map(x=>x.split(';')[0]).find(x=>/PHPSESSID/.test(x)); if(ck){ const w=await (await fetch(API+'/api/staff/my-workplaces',{headers:{...H,Cookie:ck}})).text(); console.log('workplaces',w.slice(0,300)); }
