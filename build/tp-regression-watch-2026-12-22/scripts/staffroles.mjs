import fs from 'fs';
const PROD=process.env.ENV==='prod'; const API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com'; const APP=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
let ck;
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'};
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); const r=await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); ck=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/)[0]; }
else { const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); ck=c.map(x=>x.name+'='+x.value).join('; '); const r=await fetch(API+'/api/quick-login',{method:'POST',headers:{...H,Cookie:ck},body:JSON.stringify({key:'admin'})}); const sc=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/); if(sc) ck=ck.replace(/PHPSESSID=[^;]+/,'')+'; '+sc[0]; }
const g=async u=>(await fetch(API+u,{headers:{...H,Cookie:ck}})).json();
const st=await g('/api/staff?limit=300'); const rows=(st.data?.collection||st.data||[]);
const by={}; for(const x of rows){ const k=x.role_label||x.role?.name||'?'; (by[k]=by[k]||[]).push((x.first_name||'')+' '+(x.last_name||'')+' <'+(x.email||'')+'> id='+x.id+' user='+(x.user_id||x.user?.id||'')); }
for(const [k,v] of Object.entries(by)) console.log(k, v.length, '|', v.slice(0,2).join(' ; '));
const org=(await g('/api/auth/me')).data; 
console.log(Object.keys(rows[0]).join(','));
const techs=rows.filter(x=>(x.role_label||'')==='Technician'); console.log(JSON.stringify(techs.slice(0,3).map(x=>({id:x.id,uid:x.user_id??x.userId??x.user,email:x.email,status:x.status,inv:x.invitation_status??x.is_active}))));
const role=(await g('/api/organizations/'+(org?.organization?.id||org?.organization_id||'')+'/roles')); console.log('roles', JSON.stringify((role.data||[]).map?.(r=>r.name+':'+r.id)).slice(0,600));
