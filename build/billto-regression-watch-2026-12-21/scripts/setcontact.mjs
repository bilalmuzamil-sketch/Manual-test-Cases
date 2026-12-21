import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,EV} from './lib.mjs';
const WP=PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'; const E=PROD?'prod':'stg';
const st=JSON.parse(fs.readFileSync(EV+`/${E}-state.json`)); const [,,company,vehicle]=process.argv; const s=await boot(WP);
const c=await s.A('GET',`/api/customers/view/${company}?`); const ct=c.j.data.company.contacts; console.log(ct.map(x=>[x.id,x.first_name,x.last_name].join(' ')));
const r=await s.A('POST','/api/work-orders/change-contact',{work_order_id:st.wo,vehicle_id:vehicle,contact_id:ct[0].id,update_vehicle:false}); console.log('contact',r.status,JSON.stringify(r.j).slice(0,150));
await s.close();
