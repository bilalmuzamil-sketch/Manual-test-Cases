import fs from 'fs';
const PROD=process.env.ENV==='prod'; const API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com', APP=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'}; let ck;
const cookie=r=>{const m=(r.headers.getSetCookie?.()||[]).map(c=>c.split(';')[0]).filter(c=>/PHPSESSID/.test(c)); if(m.length) ck=!ck?m[0]:(/PHPSESSID=/.test(ck)?ck.replace(/PHPSESSID=[^;]+/,m[0]):ck+'; '+m[0]);};
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); cookie(await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})})); }
else { const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); ck=Object.entries(c).map(([n,v])=>n+'='+(v.value??v)).join('; '); cookie(await fetch(API+'/api/quick-login',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({key:'admin'})})); }
const call=async(m,p,b)=>{const r=await fetch(API+p,{method:m,headers:{...H,Cookie:ck},body:b?JSON.stringify(b):undefined}); const t=await r.text(); let j; try{j=JSON.parse(t)}catch(e){j=t} return {st:r.status,j};};
const ORG=PROD?'72b2cc90-6964-4429-a207-76e55f946936':'d55bc308-e61a-438d-b5f1-c7a73c89d49f';
const roles=(await call('GET',`/api/organizations/${ORG}/roles?pagination[rowsPerPage]=500`)).j; const rl=roles.data?.collection||roles.data||roles;
const custom=rl.find(r=>r.name===(process.env.ROLE||'ZZAUTOTEST TP lines no money')); const techRole=PROD?'31e70dbe-8d9f-485b-9e32-457acd069743':'af8d02b5-ecd1-4205-a82f-32a4d5bb1015';
const email=process.env.EMAIL||(PROD?'bilal.muzamil+tptech1222@shopview.com':'tech@shopview.com');
const st=(await call('GET','/api/staff?search='+encodeURIComponent(email))).j.data.collection.find(x=>x.email===email);
const target=process.argv[2]==='restore'?techRole:custom.id; console.log('custom role',custom?.id,'staff',st.staff_id,'current',st.role_label,'-> target',target);
const body={first_name:st.first_name,last_name:st.last_name,email:st.email,workplace_id:process.env.WPID||st.workplace_id,role_id:target,job_title:st.job_title,salary_type:st.salary_type,salary:st.salary,billable:st.billable,clockable:st.clockable};
const r=await call('POST',`/api/staff/${st.staff_id}/change`,body); console.log('change',r.st,JSON.stringify(r.j).slice(0,200));
const back=(await call('GET','/api/staff?search='+encodeURIComponent(email))).j.data.collection.find(x=>x.email===email); console.log('now',back.role_label);
