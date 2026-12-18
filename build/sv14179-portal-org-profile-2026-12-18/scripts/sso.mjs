// node sso.mjs <orgTag> ; orgTag=A uses staging admin quick-login session, B uses /tmp/orgb/cookie
import fs from 'fs';
const tag=process.argv[2]; const sso=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')).sv_sso_session;
let ck;
if(tag==='B') ck=fs.readFileSync('/tmp/orgb/cookie','utf8').trim();
else { const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); ck=(c.match(/PHPSESSID=[^;]+/)||[c])[0]; }
const H={Cookie:`sv_sso_session=${sso}; ${ck}`,Accept:'application/json','Content-Type':'application/json',Origin:'https://app.staging.shopview.com',Referer:'https://app.staging.shopview.com/'};
const t=await fetch('https://api.staging.shopview.com/api/token',{method:'POST',headers:H,body:'{}'}); const tj=await t.json(); const token=tj.token||tj.data?.token||tj.data?.accessToken||tj.accessToken; console.log('token',t.status,!!token,Object.keys(tj.data||tj));
const r=await fetch('https://staging.portal.shopview.com/sso-login',{method:'POST',headers:{Authorization:'Bearer '+token,Accept:'application/json','Content-Type':'application/json',Origin:'https://app.staging.shopview.com'},body:JSON.stringify({returnJson:true,portalType:'customer'})});
const body=await r.text(); const sc=r.headers.getSetCookie?r.headers.getSetCookie():[r.headers.get('set-cookie')];
console.log('sso',r.status,body.slice(0,300)); fs.writeFileSync(`/tmp/orgb/portal-${tag}.json`,JSON.stringify({cookies:sc,body}));
console.log('cookies',sc.map(x=>x.split('=')[0]).join(','));
