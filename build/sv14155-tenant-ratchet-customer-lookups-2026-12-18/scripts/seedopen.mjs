// open (approved) WO with a $amt fixed line for customer in pick.json. arg: amt
import fs from 'fs';
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const HD='b3c8c820-f815-4cf1-8938-10956c5ee71a'; const {sessCookie:c}=await login('admin'); await changeLocation(c,HD);
const pick=JSON.parse(fs.readFileSync('../ev/pick.json','utf8')); const amt=Number(process.argv[2]||200); const d=new Date().toISOString().slice(0,10);
const cr=await api(c,'POST','/api/work-orders/create',{company_id:pick.comp,vehicle_id:pick.veh,workplace_id:HD,start_date:d,is_vehicle_here:true}); const id=cr.body.data.work_order_id;
await api(c,'POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:pick.contact});
const ln=await api(c,'POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14155 deposit line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:amt,fixed_line_labor_price:amt,fixed_line_parts_price:0,description:'ZZAUTOTEST'});
await api(c,'POST','/api/work-orders/change-mileage',{work_order_id:id,mileage:'12345'}); await api(c,'POST','/api/work-orders/change-engine-hours',{work_order_id:id,engine_hours:'120'});
const w=(await api(c,'GET','/api/work-orders/view/'+id)).body.data.work_order; const row={id,number:w.number,status:w.status_value,amt,line_id:ln.body?.data?.line_id,open:true}; console.log('MADE',JSON.stringify(row));
const f='../ev/seeded.json'; const all=JSON.parse(fs.readFileSync(f,'utf8')); all.push(row); fs.writeFileSync(f,JSON.stringify(all,null,1));
