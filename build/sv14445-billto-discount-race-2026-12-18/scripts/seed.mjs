import {login,changeLocation,api} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin');
await changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles');
const comp='853fbeb8-967b-44c8-abb8-f7843ac06301', veh='8ed12a63-6b2c-4689-817f-122820ee2302', wp='41369a91-00f8-4cef-95e3-cd0fe3cdaea3', contact='aa03f16b-83dd-449d-a7b7-6c4723aeb890';
const chk=(r,tag)=>{ if(r.status>=300){console.error(tag,r.status,JSON.stringify(r.body).slice(0,200)); process.exit(1);} return r; };
const id=chk(await api(c,'POST','/api/work-orders/create',{company_id:comp,vehicle_id:veh,workplace_id:wp,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true}),'create').body.data.work_order_id;
chk(await api(c,'POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:contact}),'contact');
const lineId=chk(await api(c,'POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14445 line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0,description:'ZZAUTOTEST'}),'line').body.data.line_id;
chk(await api(c,'POST','/api/work-orders/adjustments/add',{workOrderId:id,kind:'discount',name:'ZZAUTOTEST big discount',calculationType:'flat',amount:90000,scope:'whole_wo',targetId:null,taxable:false,templateId:null}),'disc');
chk(await api(c,'POST','/api/work-orders/lines/change-story',{line_id:lineId,tech_story:'ZZAUTOTEST work done',work_order_id:id}),'story');
chk(await api(c,'POST','/api/work-orders/lines/change-status',{line_id:lineId,status:'complete',workOrderId:id}),'linecomplete');
let v=await api(c,'GET','/api/work-orders/view/'+id); let w=v.body.data.work_order;
if(w.status_value!=='complete'){ for(const st of ['approved','in_progress','ready_for_review','complete']) await api(c,'POST','/api/work-orders/change-status',{id,status:st}); v=await api(c,'GET','/api/work-orders/view/'+id); w=v.body.data.work_order; }
console.log('SEEDED',id,w.number,w.status_value,JSON.stringify(w.adjustmentsSummary));
