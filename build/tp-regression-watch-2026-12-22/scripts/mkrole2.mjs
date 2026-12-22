import fs from 'fs';
const PROD=process.env.ENV==='prod'; const API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com', APP=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'}; let ck;
const cookie=r=>{const m=(r.headers.getSetCookie?.()||[]).map(c=>c.split(';')[0]).filter(c=>/PHPSESSID/.test(c)); if(m.length) ck=!ck?m[0]:(/PHPSESSID=/.test(ck)?ck.replace(/PHPSESSID=[^;]+/,m[0]):ck+'; '+m[0]);};
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); cookie(await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})})); }
else { const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); ck=Object.entries(c).filter(([n])=>n!=='PHPSESSID').map(([n,v])=>n+'='+(v.value??v)).join('; '); cookie(await fetch(API+'/api/quick-login',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({key:'admin'})})); }
const call=async(m,p,b)=>{const r=await fetch(API+p,{method:m,headers:{...H,Cookie:ck},body:b?JSON.stringify(b):undefined}); const t=await r.text(); let j; try{j=JSON.parse(t)}catch(e){j=t} return {st:r.status,j};};
const ORG=PROD?'72b2cc90-6964-4429-a207-76e55f946936':'d55bc308-e61a-438d-b5f1-c7a73c89d49f';
const rl=(await call('GET',`/api/organizations/${ORG}/roles?pagination[rowsPerPage]=500`)).j; const roles=rl.data?.collection||rl.data||rl; const adm=roles.find(r=>r.name==='Admin');
const cat=(await call('GET','/api/roles/'+adm.id)).j.data.fe_permissions; const id=c=>cat.find(x=>x.code===c)?.id;
const base=['reportsPageAccess','workOrdersView','customersView'];
const defs={A:{codes:base,sfd:false},B:{codes:base,sfd:true},C:{codes:[...base,'partSalesView'],sfd:false},D:{codes:[...base,'invoicingPaymentsView'],sfd:false},E:{codes:[...base,'invoicingPaymentsView'],sfd:true},F:{codes:[...base,'partSalesView'],sfd:true}};
for(const [k,d] of Object.entries(defs)){ const name='ZZAUTOTEST TP SBC '+k; if(roles.find(r=>r.name===name)){ console.log(k,'exists'); continue; }
  const r=await call('POST','/api/roles',{name,description:'item 9 check',fe_permissions:d.codes.map(id).filter(Boolean),organization:ORG,cross_toggles:{seeFinancialData:d.sfd,seeApArData:false,viewHistoryLogs:false}}); console.log(k,r.st,JSON.stringify(r.j).slice(0,150)); }
const rl2=(await call('GET',`/api/organizations/${ORG}/roles`)).j; for(const r of (rl2.data?.collection||rl2.data||rl2).filter(r=>/ZZAUTOTEST TP SBC/.test(r.name))) console.log(r.name,r.id);
