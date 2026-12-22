import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const C=PROD?{wp:'555206ea-2a33-4ca1-a29a-5431b0f7648c',company:'ac451dff-502d-4852-9587-49fa0e73369e',vehicle:'00279fda-8db8-4592-9ef7-0483e2f0f945',taxed:'00e200b1-59fe-4c4a-88a1-952a6d38fee0',exempt:'126d115b-ac48-4b8c-9dca-5c7df2010573',contact:'8a5c984d-a93e-43d9-ba0a-f31420a89eec'}
 :{wp:'b3c8c820-f815-4cf1-8938-10956c5ee71a',company:'9a07fe86-a669-4559-8e0d-6ed30df2e8f3',vehicle:null,taxed:'b25c5c04-fe8d-4c21-a15c-a02c69f1ee5d',exempt:'8c0a36b2-2946-407a-96ce-565304262fc2',contact:'85d914ed-a3b6-4c2e-93ce-de62d44e1908'};
const E=PROD?'prod':'stg'; const SF=EV+`/${E}-c1only.json`; const st=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const s=await boot(C.wp); const L=(...a)=>console.log(...a);
if(!C.vehicle){ const v=(await s.A('GET','/api/work-orders/view/08e4371f-daed-4d3b-8a01-4c4e962f443b')).j.data; C.vehicle=(v.work_order||v).vehicle.id; }
if(!st.wo){ const r=await s.A('POST','/api/work-orders/create',{company_id:C.company,vehicle_id:C.vehicle,workplace_id:C.wp,start_date:new Date().toISOString().slice(0,19).replace('T',' '),is_vehicle_here:true}); st.wo=r.j.data.work_order_id; save(); }
await s.A('POST','/api/work-orders/change-contact',{work_order_id:st.wo,vehicle_id:C.vehicle,contact_id:C.contact,update_vehicle:false});
let v=(await s.A('GET','/api/work-orders/view/'+st.wo)).j.data; v=v.work_order||v; L('wo',v.display_number||v.number);
for(const a of (v.adjustments||[])){ const r=await s.A('POST','/api/work-orders/adjustments/remove',{adjustmentId:a.id,workOrderId:st.wo}); L('removed fee',a.name,r.status); }
if(!st.line){ const r=await s.A('POST','/api/work-orders/lines/create',{work_order_id:st.wo,line_name:'ZZAUTOTEST TP tax split only',is_diagnosis:false,is_authorized_to_repair:false,is_parts_required_are_authorized:false,status:'authorization_required',fixed_line_total:100.01,fixed_line_labor_price:10,fixed_line_parts_price:90.01,description:'ZZAUTOTEST'}); st.line=r.j.data.line_id; save();
 for(const [pn,cost,cat] of [['ZZC1-TA',100,C.taxed],['ZZC1-TB',40,C.exempt]]){ const q=await s.A('POST','/api/work-orders/part/make-request',{work_order:st.wo,line:st.line,description:pn,part_number:pn,quantity:1,part_source_type:'vendor',is_authorized:false,part_category_id:cat,cost,sell_price:cost}); L('part',pn,q.status); } }
const ls=(await s.A('GET','/api/work-orders/lines/'+st.wo)).j.data.collection; for(const l of ls){ L(l.line_name,'flt',l.fixed_line_total,'parts',l.total_parts_sell_price); for(const pr of l.part_requests||[]) L('  ',pr.part_number,'sell',pr.sell_price); }
await s.close();
