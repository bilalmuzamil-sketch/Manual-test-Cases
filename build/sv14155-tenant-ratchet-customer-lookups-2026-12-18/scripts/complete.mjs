import fs from 'fs';
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const w0=JSON.parse(fs.readFileSync('../ev/seeded.json','utf8')).find(x=>x.number===process.argv[2]); const id=w0.id;
await api(c,'POST','/api/work-orders/lines/change-story',{line_id:w0.line_id,tech_story:'ZZAUTOTEST work done',work_order_id:id});
console.log('line',(await api(c,'POST','/api/work-orders/lines/change-status',{line_id:w0.line_id,status:'complete',workOrderId:id})).status);
let w=(await api(c,'GET','/api/work-orders/view/'+id)).body.data.work_order; if(w.status_value!=='complete'){ for(const st of ['in_progress','ready_for_review','complete']) await api(c,'POST','/api/work-orders/change-status',{id,status:st}); w=(await api(c,'GET','/api/work-orders/view/'+id)).body.data.work_order; }
console.log(w.number,w.status_value);
