import {login,api} from './prodapi.mjs';
await login();
const v=await api('GET','/api/work-orders/view/00b7b98f-b0ca-47c8-a2f8-1db82fe2a663'); const t=v.body.data.work_order;
console.log('tmpl',t.company_id,t.vehicle?.id,t.workplace_id,t.company_name, 'contact', t.customer_id||t.contact_id);
const N=Number(process.argv[2]||1); const out=[];
for(let k=0;k<N;k++){
const c=await api('POST','/api/work-orders/create',{company_id:t.company_id,vehicle_id:t.vehicle.id,workplace_id:t.workplace_id,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true}); const id=c.body.data?.work_order_id; if(!id){console.log('create',c.status,JSON.stringify(c.body));process.exit(1);}
const lc=await api('POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14053 line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0,description:'ZZAUTOTEST'});
const lineId=lc.body.data?.line_id; if(!lineId){console.log('line',lc.status,JSON.stringify(lc.body));}
for(const st of ['approved','in_progress','ready_for_review']) { const r=await api('POST','/api/work-orders/change-status',{id,status:st}); if(r.status>=300) console.log('st',st,r.status,JSON.stringify(r.body).slice(0,150)); }
await api('POST','/api/work-orders/lines/change-story',{line_id:lineId,tech_story:'ZZAUTOTEST work done',work_order_id:id});
const l2=await api('POST','/api/work-orders/lines/change-status',{line_id:lineId,status:'complete',workOrderId:id});
const w=(await api('GET','/api/work-orders/view/'+id)).body.data.work_order; out.push([id,w.number,w.status_value,'line '+l2.status]);
}
console.log('SEEDED',JSON.stringify(out));
