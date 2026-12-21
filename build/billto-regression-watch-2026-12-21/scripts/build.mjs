// Build a 2-part work order for item 4. ENV=prod|staging. Writes ev/<env>-state.json
import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const C=PROD?{wp:'555206ea-2a33-4ca1-a29a-5431b0f7648c',company:'ac451dff-502d-4852-9587-49fa0e73369e',vehicle:'00279fda-8db8-4592-9ef7-0483e2f0f945',parts:['1a6c795d-6793-4abb-a961-4cf752a66751','ab11ae5d-87d3-4939-9012-2b80a205c780']}
 :{wp:'b3c8c820-f815-4cf1-8938-10956c5ee71a',company:'f24e3397-0c37-4fee-8e9f-251ee71d9114',vehicle:'caa8d7b2-9b76-496c-9ea0-db466aab8c24',parts:['df87974c-33e5-4eae-a596-3eaf412a3367','dff0ccb0-6169-4351-8394-e79f0b5749ee']};
const SF=EV+`/${PROD?'prod':'stg'}-state.json`; const st=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const s=await boot(C.wp); const p=s.page; const L=(...a)=>console.log(...a);
if(!st.wo){ const d=new Date(); const sd=d.toISOString().slice(0,19).replace('T',' ');
  const r=await s.A('POST','/api/work-orders/create',{company_id:C.company,vehicle_id:C.vehicle,workplace_id:C.wp,start_date:sd,is_vehicle_here:true}); L('create',r.status,JSON.stringify(r.j).slice(0,200)); st.wo=r.j.data?.work_order_id||r.j.data?.id; save(); }
const lines=async()=> (await s.A('GET','/api/work-orders/lines/'+st.wo)).j.data.collection;
if(!st.line){ await p.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
  if(!(await p.locator('[data-test-id="select_line_canned_line"]').isVisible().catch(()=>false))){ await p.click('[data-test-id="button_new_line"]'); await p.waitForTimeout(2000); }
  const f=p.locator('[data-test-id="select_line_canned_line"]'); await f.click(); await f.type('ZZAUTOTEST Bill To regression parts'); await p.keyboard.press('Enter'); await p.waitForTimeout(600); await p.keyboard.press('Escape');
  await p.fill('[data-test-id="input_line_description"]','ZZAUTOTEST two parts, credit one');
  await p.click('[data-test-id="select_labour_type"]'); await p.waitForTimeout(800); await p.locator('.q-menu .q-item').first().click(); await p.waitForTimeout(500);
  await p.fill('[data-test-id="input_time_estimate"]','1'); await p.fill('[data-test-id="input_tech_time"]','1');
  await p.click('[data-test-id="button_save_close"]'); await p.waitForTimeout(5000);
  const ls=await lines(); st.line=ls[0]?.line_id; L('line',st.line, ls.length); save(); }
if(st.line&&!st.auth){ const r=await s.A('POST','/api/work-orders/lines/change-status',{line_id:st.line,status:'authorized',workOrderId:st.wo}); L('auth',r.status); st.auth=1; save(); }
if(!st.prs){ st.prs=[];
  for(const pid of C.parts.filter(x=>!(st.skip||[]).includes(x))){ const ip=(await s.A('GET','/api/inventory/parts?limit=200&search=')).j.data.collection.find(x=>x.id===pid)||null;
    const q=ip||(await s.A('GET',`/api/inventory/parts/${pid}`)).j.data;
    const body={work_order:st.wo,line:st.line,description:q.name||q.part_number,part_number:q.part_number,part_category_id:q.category,vendor_id:null,cost:q.purchase_price,sell_price:q.sell_price,inventory_part_id:pid,part_source_type:'inventory',quantity:1};
    const r=await s.A('POST','/api/work-orders/part/make-request',body); L('make',r.status,JSON.stringify(r.j).slice(0,200)); st.prs.push(r.j.data?.id||r.j.data?.part_request_id||r.j.data); }
  save(); }
let ls=await lines(); const parts=ls[0].parts||[]; const preqs=ls[0].part_requests||ls[0].partRequests||[];
L('parts',parts.length,'preqs',preqs.length, JSON.stringify(preqs.map(x=>[x.id,x.status,x.part_number])).slice(0,400), JSON.stringify(parts.map(x=>[x.id,x.status,x.part_number,x.sell_price])).slice(0,400));
for(const pr of preqs.filter(x=>!/receiv|picked/i.test(x.status||''))){ const r=await s.A('POST','/api/work-orders/part/perform-request-status-action',{part_request_id:pr.id,action:'pick'}); L('pick',pr.id,r.status,JSON.stringify(r.j).slice(0,160)); }
ls=await lines(); L('after',JSON.stringify((ls[0].parts||[]).map(x=>[x.part_number,x.status,x.sell_price,x.quantity])), JSON.stringify((ls[0].part_requests||[]).map(x=>[x.part_number,x.status])));
await s.close();
