import fs from 'fs';
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const H={Accept:'application/json','Content-Type':'application/json',Origin:'https://app.shopview.com',Referer:'https://app.shopview.com/'};
let r=await fetch('https://api.shopview.com/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); const ck=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/)[0];
const t=await fetch('https://api.shopview.com/api/token',{method:'POST',headers:{...H,Cookie:ck},body:'{}'}); const tj=await t.json(); const token=tj.data?.accessToken||tj.accessToken; console.log('token',t.status,!!token);
const pr=await fetch('https://app.shopview.com/',{}); 
for(const host of ['portal.shopview.com']){ const s=await fetch(`https://${host}/sso-login`,{method:'POST',headers:{Authorization:'Bearer '+token,Accept:'application/json','Content-Type':'application/json',Origin:'https://app.shopview.com'},body:JSON.stringify({returnJson:true,portalType:'customer'})});
 const body=await s.text(); const sc=s.headers.getSetCookie(); console.log(host,s.status,body.slice(0,200)); fs.writeFileSync('/tmp/orgb/portal-P.json',JSON.stringify({cookies:sc,body,host})); }
