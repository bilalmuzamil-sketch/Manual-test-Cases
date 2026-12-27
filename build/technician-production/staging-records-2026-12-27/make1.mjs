// Sales by Technician, staging test S4-40 (PRD v40, S4-E5b): staff, customer, two work orders (one to run, one spare). Look for them first, so a second run makes nothing twice.
process.env.SEEDLOG='/home/user/Manual-test-Cases/build/technician-production/staging-records-2026-12-27/seedlog.jsonl';
import fs from 'fs';
const L=await import('/home/user/Manual-test-Cases/build/po-receiving/staging-seed-2026-12-25/tools/seedlib.mjs');
const {sess,call,must,HD}=L; const F='/home/user/Manual-test-Cases/build/technician-production/staging-records-2026-12-27/RECORDS.json';
const R=fs.existsSync(F)?JSON.parse(fs.readFileSync(F,'utf8')):{location:'Staging Heavy Duty - 9919',staff:{},wo:{}}; const save=()=>fs.writeFileSync(F,JSON.stringify(R,null,1));
console.log((await sess()).loc);
const TECH='af8d02b5-ecd1-4205-a82f-32a4d5bb1015', DEP='277aefa7-f8ad-4a1e-9fc1-0c5eff1c979d';
for(const n of ['Ana','Dan']) if(!R.staff[n]){ const email=`tp.s4.40.${n.toLowerCase()}.zzautotest@staging.shopview.local`;
  const find=async()=>((await call('GET','/api/staff?limit=100&search=TP-S4-40')).body?.data?.collection||[]).find(s=>s.email===email);
  let h=await find(); if(!h){ must(await call('POST','/api/iam/create',{first_name:'TP-S4-40',last_name:n,email,role_id:TECH,workplace_id:HD,billable:0,clockable:true,is_sales_rep:false,is_technician:false,departments:[DEP]}),'staff '+n); h=await find(); }
  R.staff[n]={staff_id:h.staff_id,user_id:h.id,role:h.role_label,clockable:h.clockable,departments:h.departments}; save(); }
for(const [k,line] of [['run','TP-S4-40 Line 1'],['spare','TP-S4-40 Spare Line 1']]) { if(!R.wo[k]){ const w=await L.workOrder('TP-S4-40 Customer'); R.wo[k]={id:w.id,number:w.number,line}; save(); } }
console.log(JSON.stringify(R));
