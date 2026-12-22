import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const C={wp:'555206ea-2a33-4ca1-a29a-5431b0f7648c',company:'ac451dff-502d-4852-9587-49fa0e73369e',vehicle:'00279fda-8db8-4592-9ef7-0483e2f0f945'};
const SF=EV+'/prod-ft.json'; const st=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const s=await boot(C.wp); const L=(...a)=>console.log(...a);
if(!st.wo){ const r=await s.A('POST','/api/work-orders/create',{company_id:C.company,vehicle_id:C.vehicle,workplace_id:C.wp,start_date:new Date().toISOString().slice(0,19).replace('T',' '),is_vehicle_here:true}); st.wo=r.j.data.work_order_id; save(); L('wo',st.wo); }
if(!st.line){ const r=await s.A('POST','/api/work-orders/lines/create',{work_order_id:st.wo,line_name:'ZZAUTOTEST TP fixed total no parts',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:60,fixed_line_labor_price:10,fixed_line_parts_price:50,description:'ZZAUTOTEST'}); L('line',r.status,JSON.stringify(r.j).slice(0,200)); st.line=r.j.data?.line_id; save(); }
const c=await s.A('GET',`/api/customers/view/${C.company}?`); const ct=c.j.data.company.contacts[0]; L('contact',ct.id,ct.email,ct.has_portal_access);
const r=await s.A('POST','/api/work-orders/change-contact',{work_order_id:st.wo,vehicle_id:C.vehicle,contact_id:ct.id,update_vehicle:false}); L('setcontact',r.status);
const ls=(await s.A('GET','/api/work-orders/lines/'+st.wo)).j.data.collection; for(const l of ls) L(l.line_name,'labour',l.total_labour_cost,'flt',l.fixed_line_total,'parts',l.total_parts_sell_price,'nparts',(l.part_requests||[]).length);
await s.page.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await s.page.waitForTimeout(8000);
const t=(await s.page.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | '); const k=t.indexOf('Financial Info'); L('fin',t.slice(k,k+300)); L('wo num',t.match(/S1-\d+/)?.[0]);
await s.close();
