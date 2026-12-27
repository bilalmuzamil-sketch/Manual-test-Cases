// S4-E5b, one technician only: "TP-S4-41 Dan" is the only technician on two lines (run + spare), nobody clocks, then Dan's staff record is deleted while both lines are open.
process.env.SEEDLOG=process.cwd()+'/seedlog.jsonl'; import fs from 'fs';
const L=await import('/home/user/Manual-test-Cases/build/po-receiving/staging-seed-2026-12-25/tools/seedlib.mjs'); const {sess,call,must,HD}=L;
const F='RECORDS-S4-41.json',R=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{location:'Staging Heavy Duty - 9919',staff:{},wo:{}}; const save=()=>fs.writeFileSync(F,JSON.stringify(R,null,1)); await sess();
const list=async()=>((await call('GET','/api/staff?limit=100&search=TP-S4-41')).body?.data?.collection||[]);
const email='tp.s4.41.dan.zzautotest@staging.shopview.local', step=process.argv[2];
if(step==='make'){
 if(!R.staff.Dan){ let h=(await list()).find(s=>s.email===email); if(!h){ must(await call('POST','/api/iam/create',{first_name:'TP-S4-41',last_name:'Dan',email,role_id:'af8d02b5-ecd1-4205-a82f-32a4d5bb1015',workplace_id:HD,billable:0,clockable:true,is_sales_rep:false,is_technician:false,departments:['277aefa7-f8ad-4a1e-9fc1-0c5eff1c979d']}),'staff'); h=(await list()).find(s=>s.email===email);} R.staff.Dan={staff_id:h.staff_id}; save(); }
 const D=R.staff.Dan.staff_id;
 for(const [k,line] of [['run','TP-S4-41 Line 1'],['spare','TP-S4-41 Spare Line 1'],['tryout','TP-S4-41 Tryout Line 1']]) if(!R.wo[k]){ const w=await L.workOrder('TP-S4-41 Customer');
  const b=must(await call('POST','/api/work-orders/lines/create',{work_order_id:w.id,line_name:line,description:'',status:'authorized',is_authorized_to_repair:true,is_diagnosis:false,is_parts_required_are_authorized:true,time_estimate:'120',tech_time:'0',fixed_price:'200',tech_assigned_id:D,assigned_techs:[D]}),'line');
  must(await call('PUT',`/api/work-orders/lines/${b.data.line_id}/technicians`,{staffIds:[D]}),'technicians'); R.wo[k]={id:w.id,number:w.number,line,line_id:b.data.line_id}; save(); } }
if(step==='delete'){ const D=R.staff.Dan, h=(await list()).find(s=>s.staff_id===D.staff_id&&s.last_name==='Dan'); if(h){ const r=await call('DELETE','/api/staff/'+D.staff_id); console.log('delete',r.status,JSON.stringify(r.body)); if(r.status<300){D.deleted_utc=new Date().toISOString(); save();} } }
for(const w of Object.values(R.wo)) console.log(w.number,w.line,JSON.stringify((await call('GET',`/api/work-orders/${w.id}/line-technicians`)).body.data.lineTechnicians));
