// create custom role "lines, no money, no tech view" and print ids; ENV=prod|stg
import fs from 'fs';
const PROD=process.env.ENV==='prod'; const API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com', APP=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'}; let ck;
const cookie=r=>{const m=(r.headers.getSetCookie?.()||[]).map(c=>c.split(';')[0]).filter(c=>/PHPSESSID/.test(c)); if(m.length) ck=!ck?m[0]:(/PHPSESSID=/.test(ck)?ck.replace(/PHPSESSID=[^;]+/,m[0]):ck+'; '+m[0]);};
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); cookie(await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})})); }
else { const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); ck=Object.entries(c).map(([n,v])=>n+'='+(v.value??v)).join('; '); cookie(await fetch(API+'/api/quick-login',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({key:'admin'})})); }
const call=async(m,p,b)=>{const r=await fetch(API+p,{method:m,headers:{...H,Cookie:ck},body:b?JSON.stringify(b):undefined}); const t=await r.text(); let j; try{j=JSON.parse(t)}catch(e){j=t} return {st:r.status,j};};
const tech=PROD?'31e70dbe-8d9f-485b-9e32-457acd069743':'af8d02b5-ecd1-4205-a82f-32a4d5bb1015';
const r=(await call('GET','/api/roles/'+tech)).j; const d=r.data||r; console.log('keys',Object.keys(d).join(','));
const fp=d.fe_permissions||[]; console.log('perm shape',JSON.stringify(fp[0]));
if(process.argv[2]==='probe'){ const x=await call('POST','/api/roles',{}); console.log('empty post',x.st,JSON.stringify(x.j).slice(0,400)); }
if(process.argv[2]==='create'){
  const keep=fp.filter(x=>['customersView','workOrdersView','workOrderLinesCreateAndEdit','woPickParts'].includes(x.code)).map(x=>x.id);
  const me=(await call('GET','/api/auth/me')).j; const org=(await call('GET','/api/staff/my-workplaces')).j;
  const orgId=JSON.stringify(me).match(/organization[^"]*"\s*:\s*\{?"?(?:id"?\s*:\s*")?([0-9a-f-]{36})/)?.[1] || process.env.ORG;
  console.log('org',orgId,'view_mode tech role',d.view_mode, JSON.stringify(d.cross_toggles));
  const body={name:'ZZAUTOTEST TP lines no money',description:'item 4 check',fe_permissions:keep,organization:orgId,cross_toggles:{seeFinancialData:false,seeApArData:false,viewHistoryLogs:false}};
  const x=await call('POST','/api/roles',body); console.log('create',x.st,JSON.stringify(x.j).slice(0,300));
}
