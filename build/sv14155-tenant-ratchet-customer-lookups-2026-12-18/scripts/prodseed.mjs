// production seed (test org): one invoiced WO with a $100 fixed line for a customer with contact+vehicle
import fs from 'fs'; import {login,api} from './prodapi.mjs';
await login(); const S=x=>JSON.stringify(x).slice(0,240);
const ws=(await api('GET','/api/staff/my-workplaces')).body.data.collection; const wp=ws.find(w=>w.is_default)||ws[0]; console.log('wp',wp.name,wp.id,wp.timezone);
const cs=(await api('GET','/api/customers/only-with-contacts?pagination[page]=1&pagination[rowsPerPage]=40')).body; const list=cs.data?.collection||cs.data||[];
let pick=null; for(const c0 of list){ const id=c0.id||c0.value,name=c0.name||c0.label; if(!/ZZ|QA|Test/i.test(name)) continue; const v=(await api('GET','/api/vehicles?company_id='+id)).body.data; const vl=v?.collection||v?.vehicles||v||[]; const ct=(await api('GET',`/api/customers/${id}/contacts?pagination[page]=1&pagination[rowsPerPage]=5`)).body.data; const cl=ct?.collection||ct?.contacts||ct||[]; if(vl.length&&cl.length){pick={comp:id,name,veh:vl[0].id,contact:cl[0].id};break;} }
console.log('pick',S(pick)); const d=new Date().toISOString().slice(0,10);
const cr=await api('POST','/api/work-orders/create',{company_id:pick.comp,vehicle_id:pick.veh,workplace_id:wp.id,start_date:d,is_vehicle_here:true}); const id=cr.body.data.work_order_id;
await api('POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:pick.contact});
const ln=await api('POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14155 line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0,description:'ZZAUTOTEST'}); const lineId=ln.body.data?.line_id; console.log('line',ln.status);
await api('POST','/api/work-orders/change-mileage',{work_order_id:id,mileage:'12345'}); await api('POST','/api/work-orders/change-engine-hours',{work_order_id:id,engine_hours:'120'});
await api('POST','/api/work-orders/lines/change-story',{line_id:lineId,tech_story:'ZZAUTOTEST work done',work_order_id:id}); await api('POST','/api/work-orders/lines/change-status',{line_id:lineId,status:'complete',workOrderId:id});
let w=(await api('GET','/api/work-orders/view/'+id)).body.data.work_order; if(w.status_value!=='complete'){ for(const st of ['approved','in_progress','ready_for_review','complete']) await api('POST','/api/work-orders/change-status',{id,status:st}); w=(await api('GET','/api/work-orders/view/'+id)).body.data.work_order; }
const iv=await api('POST','/api/invoices/create',{work_order_id:id,issue_date:d,due_date:d}); console.log('inv',iv.status,S(iv.body));
w=(await api('GET','/api/work-orders/view/'+id)).body.data.work_order; const row={env:'prod',id,number:w.number,status:w.status_value,cust:pick,acct:iv.body.data?.customer_account_id,wp:wp.id}; console.log('MADE',S(row)); fs.writeFileSync('../ev/prod-seed.json',JSON.stringify(row,null,1));
