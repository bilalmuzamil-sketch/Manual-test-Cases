import fs from 'fs';
const rd=f=>fs.readFileSync('/tmp/qa-cookies/'+f,'utf8').trim();
const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); const cf='cf_clearance='+c.cf_clearance;
const g=(t,k)=>{const m=t.match(new RegExp(k+'=([^;\\s]+)'));return m?k+'='+m[1]:null};
const UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const S={'helper cookies.json':Object.entries(c).map(([k,v])=>k+'='+v)};
for(const f of fs.readdirSync('/tmp/qa-cookies').filter(f=>f.startsWith('staging'))){const t=rd(f);S[f]=[g(t,'sv_sso_session'),g(t,'PHPSESSID'),g(t,'cf_clearance')||cf].filter(Boolean);}
const t25=rd('staging-2026-12-25-sso.txt'),p25=rd('staging-2026-12-25-php.txt');S['25 sso+php']=[g(t25,'sv_sso_session'),g(p25,'PHPSESSID'),cf];
for(const [n,p] of Object.entries(S)){ const H={Cookie:p.join('; '),'User-Agent':UA,Accept:'application/json',Origin:'https://app.staging.shopview.com',Referer:'https://app.staging.shopview.com/','Content-Type':'application/json'};
 const r=await fetch('https://api.staging.shopview.com/api/quick-login',{method:'POST',redirect:'manual',headers:H,body:'{"key":"admin"}'}); const b=(await r.text()).replace(/[A-Za-z0-9_-]{32,}/g,'<…>').slice(0,160);
 const r2=await fetch('https://api.staging.shopview.com/api/auth/me/fe-permissions',{headers:H,redirect:'manual'});
 console.log(n,'| quick-login',r.status,b,'| session',r2.status,(await r2.text()).replace(/[A-Za-z0-9_-]{32,}/g,'<…>').slice(0,100)); }
