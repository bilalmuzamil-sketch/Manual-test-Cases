import fs from 'fs';
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const H={Accept:'application/json','Content-Type':'application/json',Origin:'https://app.shopview.com',Referer:'https://app.shopview.com/'};
const r=await fetch('https://api.shopview.com/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); const ck=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/)[0];
const A=async(m,p,b)=>{const x=await fetch('https://api.shopview.com'+p,{method:m,headers:{...H,Cookie:ck},body:b?JSON.stringify(b):undefined}); const t=await x.text(); try{return JSON.parse(t)}catch(e){return t}};
await A('POST','/api/iam/change-location',{workplace_id:'555206ea-2a33-4ca1-a29a-5431b0f7648c',workplace_timezone:'Asia/Karachi'});
const t=await A('GET','/api/taxes'); console.log(JSON.stringify(t).slice(0,300)); const c=Array.isArray(t.data)?t.data:(t.data?.collection||t.data?.taxes||[]); for(const x of c) console.log(x.id,x.name,'parts',x.isEnabledParts,'labor',x.isEnabledLabor,'ss',x.isEnabledShopSupplies,(x.rates||[]).map(r=>r.percentage).join('+'));
