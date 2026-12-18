// branch seed: completed WO, $100 fixed line, $90,000 discount, contact set. arg: workplace index (default = default workplace)
import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'branch',ticket:'14445',dir:'/tmp/qa14445b',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1600,height:1000}});
const A=async(m,path,b)=>{const r=await s.api(path,b===undefined&&m==='GET'?null:{method:m,headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})}); return {status:r.status,j:r.json||r.text};};
const S=x=>JSON.stringify(x).slice(0,260);
const ws=(await A('GET','/api/staff/my-workplaces')).j.data.collection; const wp=ws.find(w=>w.is_default)||ws[0];
console.log('workplace',wp.name,wp.id,wp.country_code);
const cs=(await A('GET','/api/customers/only-with-contacts?pagination[page]=1&pagination[rowsPerPage]=30')).j; console.log('custs',S(cs));
const list=(cs.data?.collection||cs.data?.companies||cs.data||[]);
let pick=null; try{pick=JSON.parse(fs.readFileSync('../ev/pick.json','utf8'));}catch(e){}
if(!pick) for(const c0 of list.slice(0,12)){ const c={id:c0.id||c0.value,name:c0.name||c0.label}; console.log('try',c.name); const v=(await A('GET','/api/vehicles?company_id='+c.id)).j; const vl=v.data?.collection||v.data?.vehicles||v.data||[]; if(!vl.length) continue;
  const ct=(await A('GET',`/api/customers/${c.id}/contacts?pagination[page]=1&pagination[rowsPerPage]=5`)).j; const cl=ct.data?.collection||ct.data?.contacts||ct.data||[]; if(!cl.length) continue;
  pick={comp:c.id,name:c.name||c.company_name,veh:vl[0].id,contact:cl[0].id}; break; }
console.log('pick',S(pick)); fs.writeFileSync('../ev/pick.json',JSON.stringify(pick)); const N=Number(process.argv[2]||1); const made=[]; for(let k=0;k<N;k++){
const cr=await A('POST','/api/work-orders/create',{company_id:pick.comp,vehicle_id:pick.veh,workplace_id:wp.id,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true}); console.log('create',cr.status,S(cr.j)); const id=cr.j.data.work_order_id;
console.log('contact',(await A('POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:pick.contact})).status);
const ln=await A('POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14445 line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0,description:'ZZAUTOTEST'}); console.log('line',ln.status,S(ln.j)); const lineId=ln.j.data?.line_id; console.log('mileage',(await A('POST','/api/work-orders/change-mileage',{work_order_id:id,mileage:'12345'})).status);
const d=await A('POST','/api/work-orders/adjustments/add',{workOrderId:id,kind:'discount',name:'ZZAUTOTEST big discount',calculationType:'flat',amount:90000,scope:'whole_wo',targetId:null,taxable:false,templateId:null}); console.log('disc',d.status,S(d.j));
console.log('story',(await A('POST','/api/work-orders/lines/change-story',{line_id:lineId,tech_story:'ZZAUTOTEST work done',work_order_id:id})).status);
console.log('linecomplete',(await A('POST','/api/work-orders/lines/change-status',{line_id:lineId,status:'complete',workOrderId:id})).status);
let w=(await A('GET','/api/work-orders/view/'+id)).j.data.work_order;
if(w.status_value!=='complete'){ for(const st of ['approved','in_progress','ready_for_review','complete']) await A('POST','/api/work-orders/change-status',{id,status:st}); w=(await A('GET','/api/work-orders/view/'+id)).j.data.work_order; }
const bt=(await A('GET','/api/customers/bill-to-options?search=Trucking')).j; console.log('billto options',S(bt));
console.log('SEEDED',JSON.stringify({id,number:w.number,status:w.status_value,adj:w.adjustmentsSummary,wp:wp.id,cust:pick.name}));
made.push({id,number:w.number,status:w.status_value}); }
fs.writeFileSync('../ev/seeded.json',JSON.stringify(made,null,1)); console.log('MADE',JSON.stringify(made));
await s.close();
