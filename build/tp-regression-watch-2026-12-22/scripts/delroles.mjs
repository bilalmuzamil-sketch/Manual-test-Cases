import fs from 'fs';
const PROD=process.env.ENV==='prod'; const API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com', APP=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'}; let ck;
const cookie=r=>{const m=(r.headers.getSetCookie?.()||[]).map(c=>c.split(';')[0]).filter(c=>/PHPSESSID/.test(c)); if(m.length) ck=!ck?m[0]:(/PHPSESSID=/.test(ck)?ck.replace(/PHPSESSID=[^;]+/,m[0]):ck+'; '+m[0]);};
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); cookie(await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})})); }
else { const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); ck=Object.entries(c).filter(([n])=>n!=='PHPSESSID').map(([n,v])=>n+'='+v).join('; '); cookie(await fetch(API+'/api/quick-login',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({key:'admin'})})); }
const ORG=PROD?'72b2cc90-6964-4429-a207-76e55f946936':'d55bc308-e61a-438d-b5f1-c7a73c89d49f';
const rl=(await (await fetch(API+`/api/organizations/${ORG}/roles?pagination[rowsPerPage]=500`,{headers:{...H,Cookie:ck}})).json()); const mine=(rl.data?.collection||rl.data||rl).filter(r=>/^ZZAUTOTEST TP (SBC [A-F]|lines no money)$/.test(r.name));
for(const r of mine){ const d=await fetch(API+'/api/roles/'+r.id,{method:'DELETE',headers:{...H,Cookie:ck}}); console.log(r.name,'users',r.active_users_count??r.usersCount??'?','delete',d.status); }
