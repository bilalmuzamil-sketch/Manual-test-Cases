import fs from 'fs';
const API='https://api.shopview.com', APP='https://app.shopview.com';
const H={Accept:'application/json','Content-Type':'application/json',Origin:APP,Referer:APP+'/'};
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); const r=await fetch(API+'/api/login',{method:'POST',headers:H,body:JSON.stringify({username:u,password:pw})}); const ck=(r.headers.get('set-cookie')||'').match(/PHPSESSID=[^;]+/)[0];
const g=async u=>(await fetch(API+u,{headers:{...H,Cookie:ck}})).json();
const rows=(await g('/api/staff?limit=300')).data.collection||[];
const t=rows.filter(x=>x.role_label==='Technician'&&x.confirmed_invitation_on&&x.is_active); console.log('techs confirmed',t.length, JSON.stringify(t.slice(0,6).map(x=>[x.first_name+' '+x.last_name,x.email,x.id,x.defaultWorkplaceName,x.role_id])));
const rid=(t[0]||rows.find(x=>x.role_label==='Technician')).role_id; const role=await g('/api/roles/'+rid); const d=role.data||role; 
const perms=JSON.stringify(d).match(/"(seeFinancialData|workOrderLinesCreateAndEdit|workOrdersCreateAndEdit|workOrdersView)"[^,}]*/g); console.log('role',d.name||'', rid, perms);
