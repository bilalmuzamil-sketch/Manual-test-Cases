import fs from 'fs';
const PROD=process.env.ENV==='prod'; const API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com', APP=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'}; let ck;
const cookie=r=>{const m=(r.headers.getSetCookie?.()||[]).map(c=>c.split(';')[0]).filter(c=>/PHPSESSID/.test(c)); if(m.length) ck=!ck?m[0]:(/PHPSESSID=/.test(ck)?ck.replace(/PHPSESSID=[^;]+/,m[0]):ck+'; '+m[0]);};
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); cookie(await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})})); }
else { const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); ck=Object.entries(c).map(([n,v])=>n+'='+(v.value??v)).join('; '); cookie(await fetch(API+'/api/quick-login',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({key:'admin'})})); }
const EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; const {woId}=JSON.parse(fs.readFileSync(EV+`/${PROD?'prod':'stg'}-item4-custom.json`,'utf8'));
if(PROD) await fetch(API+'/api/iam/change-location',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({workplace_id:'b2fa63d5-02c8-46b1-95cf-ab44d96cdbbd',workplace_timezone:'Africa/Abidjan'})});
const l=(await (await fetch(API+'/api/work-orders/lines/'+woId,{headers:{...H,Cookie:ck}})).json()).data.collection[0];
const pick=Object.fromEntries(Object.entries(l).filter(([k])=>/fixed|labou?r_(price|cost)|parts_(price|cost)|total|line_name/.test(k)));
console.log(JSON.stringify(pick));
