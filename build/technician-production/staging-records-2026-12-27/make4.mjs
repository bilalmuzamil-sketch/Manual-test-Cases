// S4-E5b, lines FINISHED before the release (S4-42 shared, S4-43 only the deleted technician). node make4.mjs make | delete. Finishing the lines is done on screen by finish.mjs in between.
process.env.SEEDLOG=process.cwd()+'/seedlog.jsonl'; import fs from 'fs';
const L=await import('/home/user/Manual-test-Cases/build/po-receiving/staging-seed-2026-12-25/tools/seedlib.mjs'); const {sess,call,must,HD}=L;
const F='RECORDS-S4-42-43.json',R=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{location:'Staging Heavy Duty - 9919',staff:{},wo:{}}; const save=()=>fs.writeFileSync(F,JSON.stringify(R,null,1)); await sess();
const step=process.argv[2], list=async k=>((await call('GET','/api/staff?limit=100&search='+k)).body?.data?.collection||[]);
for(const [k,names] of [['TP-S4-42',['Ana','Dan']],['TP-S4-43',['Dan']]]){
 if(step==='make'){
  for(const n of names) if(!R.staff[k+' '+n]){ const email=`${k.toLowerCase().replace(/-/g,'.')}.${n.toLowerCase()}.zzautotest@staging.shopview.local`; let h=(await list(k)).find(s=>s.email===email);
   if(!h){ must(await call('POST','/api/iam/create',{first_name:k,last_name:n,email,role_id:'af8d02b5-ecd1-4205-a82f-32a4d5bb1015',workplace_id:HD,billable:0,clockable:true,is_sales_rep:false,is_technician:false,departments:['277aefa7-f8ad-4a1e-9fc1-0c5eff1c979d']}),'staff'); h=(await list(k)).find(s=>s.email===email); } R.staff[k+' '+n]={staff_id:h.staff_id}; save(); }
  const T=names.map(n=>R.staff[k+' '+n].staff_id);
  if(!R.wo[k]){ const w=await L.workOrder(k+' Customer'); R.wo[k]={id:w.id,number:w.number,line:k+' Line 1'}; save(); }
  const w=R.wo[k]; if(!w.line_id){ const b=must(await call('POST','/api/work-orders/lines/create',{work_order_id:w.id,line_name:w.line,description:'',status:'authorized',is_authorized_to_repair:true,is_diagnosis:false,is_parts_required_are_authorized:true,time_estimate:'120',tech_time:'0',fixed_price:'200',tech_assigned_id:T[0],assigned_techs:T}),'line'); w.line_id=b.data.line_id; save();
   must(await call('PUT',`/api/work-orders/lines/${w.line_id}/technicians`,{staffIds:T}),'technicians'); must(await call('POST','/api/work-orders/change-required-data',{work_order_id:w.id,data:{vin:k+'-VIN'}}),'vin'); } }
 if(step==='delete'){ const D=R.staff[k+' Dan'], h=(await list(k)).find(s=>s.staff_id===D.staff_id&&s.first_name===k&&s.last_name==='Dan'); if(h&&!D.deleted_utc){ const r=await call('DELETE','/api/staff/'+D.staff_id); console.log('delete',k,r.status); if(r.status<300){D.deleted_utc=new Date().toISOString(); save();} } }
 const w=R.wo[k]; console.log(w.number,w.line,JSON.stringify((await call('GET',`/api/work-orders/${w.id}/line-technicians`)).body.data.lineTechnicians));
}
