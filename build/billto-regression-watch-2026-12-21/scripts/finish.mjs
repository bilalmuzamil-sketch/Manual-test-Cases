import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const WP=PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a';
const SF=EV+`/${PROD?'prod':'stg'}-state.json`; const st=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const s=await boot(WP); const p=s.page; const L=(...a)=>console.log(...a);
const L0=(await s.A('GET','/api/work-orders/lines/'+st.wo)).j.data.collection[0];
let r=await s.A('POST','/api/work-orders/lines/change',{labour_type_id:L0.labour_type_id,line_id:st.line,work_order_id:st.wo,tech_story:'ZZAUTOTEST work done',line_name:'ZZAUTOTEST Bill To regression parts',time_estimate:60,tech_time:60}); L('story',r.status,JSON.stringify(r.j).slice(0,150));
await p.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
const m=p.locator('[data-test-id="input_vehicle_mileage"]'); if(await m.isVisible().catch(()=>false)){ await m.click(); await m.fill(''); await m.type('12345'); await p.keyboard.press('Tab'); await p.waitForTimeout(2500); }
r=await s.A('POST','/api/work-orders/lines/change-status',{line_id:st.line,work_order_id:st.wo,workOrderId:st.wo,status:'complete'}); L('linecomplete',r.status,JSON.stringify(r.j).slice(0,200));
for(const x of ['in_progress','complete']){ r=await s.A('POST','/api/work-orders/change-status',{id:st.wo,status:x}); L('wo',x,r.status,JSON.stringify(r.j).slice(0,200)); }
await p.goto(`${BASE}/workorders/${st.wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
const ids=await s.ids(); L(ids.filter(x=>/invoice|credit/.test(x)).join(' | '));
await s.close();
