import fs from 'fs';
const {sess,call}=await import('/home/user/Manual-test-Cases/build/po-receiving/staging-seed-2026-12-25/tools/sv.mjs');
const R=JSON.parse(fs.readFileSync('RECORDS.json')); await sess(); const D=R.staff.Dan;
const l=async()=>((await call('GET','/api/staff?limit=100&search=TP-S4-40')).body?.data?.collection||[]).map(s=>[s.first_name,s.last_name,s.staff_id]);
const before=await l(); console.log(before); const hit=before.find(x=>x[2]===D.staff_id&&x[0]==='TP-S4-40'&&x[1]==='Dan');
if(hit){ const r=await call('DELETE','/api/staff/'+D.staff_id); console.log('delete',r.status,JSON.stringify(r.body)); if(r.status<300){D.deleted_utc=new Date().toISOString(); fs.writeFileSync('RECORDS.json',JSON.stringify(R,null,1));} }
console.log(await l());
for(const w of Object.values(R.wo)) console.log(w.number,JSON.stringify((await call('GET',`/api/work-orders/${w.id}/line-technicians`)).body));
