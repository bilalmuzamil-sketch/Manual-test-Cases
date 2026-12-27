// Lines (Estimated time 2.00 h, labor $200.00 fixed, approved) assigned to Ana first, then Dan, as the New Line dialog does (line, then its technician list). Skips a work order that has its line.
import fs from 'fs';
const {sess,call,must}=await import('/home/user/Manual-test-Cases/build/po-receiving/staging-seed-2026-12-25/tools/sv.mjs');
const F='RECORDS.json',R=JSON.parse(fs.readFileSync(F)); await sess(); const A=R.staff.Ana.staff_id,D=R.staff.Dan.staff_id;
for(const w of Object.values(R.wo)){
  if(!w.line_id){ const b=must(await call('POST','/api/work-orders/lines/create',{work_order_id:w.id,line_name:w.line,description:'',status:'authorized',is_authorized_to_repair:true,is_diagnosis:false,is_parts_required_are_authorized:true,time_estimate:'120',tech_time:'0',fixed_price:'200',tech_assigned_id:A,assigned_techs:[A,D]}),'line'); w.line_id=b.data.line_id; fs.writeFileSync(F,JSON.stringify(R,null,1)); }
  const p=await call('PUT',`/api/work-orders/lines/${w.line_id}/technicians`,{staffIds:[A,D]}); console.log(w.number,'technicians',p.status,JSON.stringify(p.body).slice(0,300));
  console.log(JSON.stringify((await call('GET',`/api/work-orders/${w.id}/line-technicians`)).body).slice(0,700));
  const v=(await call('GET','/api/work-orders/view/'+w.id)).body.data, l=(v.lines||v.work_order?.lines||[])[0]||{}; console.log(Object.keys(v).join(), JSON.stringify(Object.fromEntries(Object.entries(l).filter(([k])=>/name|status|estimate|price|total|assigned|labou?r/.test(k)))).slice(0,900));
}
