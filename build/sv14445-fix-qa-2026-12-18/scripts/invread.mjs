import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'branch',ticket:'14445',dir:'/tmp/qa14445b',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1600,height:1000}});
for(const id of process.argv.slice(2)){ const r=await s.api('/api/work-orders/view/'+id); const w=r.json.data.work_order;
  const keys=Object.keys(w).filter(k=>/bill|invoice|payer/i.test(k)); const o={number:w.number,status:w.status_value}; for(const k of keys) o[k]=typeof w[k]==='object'?JSON.stringify(w[k]).slice(0,200):w[k];
  console.log(JSON.stringify(o)); }
await s.close();
