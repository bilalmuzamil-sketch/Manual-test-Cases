import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'branch',ticket:'14445',dir:'/tmp/qa14445b',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1600,height:1000}});
const A=async(m,path,b)=>{const r=await s.api(path,m==='GET'?null:{method:m,headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})}); return {status:r.status,j:r.json||r.text};};
const S=x=>JSON.stringify(x).slice(0,300);
const id=process.argv[2];
let w=(await A('GET','/api/work-orders/view/'+id)).j.data.work_order; console.log('status',w.status_value, S((w.lines||[]).map(l=>({id:l.id,st:l.status}))));
const lid=(w.lines||[])[0]?.id||process.argv[3]; console.log('mileage',S(await A('POST','/api/work-orders/change-mileage',{work_order_id:id,mileage:'12345'})));
console.log('line complete',S(await A('POST','/api/work-orders/lines/change-status',{line_id:lid,status:'complete',workOrderId:id})));
for(const st of ['complete']){ console.log('wo',st,S(await A('POST','/api/work-orders/change-status',{id,status:st}))); }
w=(await A('GET','/api/work-orders/view/'+id)).j.data.work_order; console.log('now',w.status_value);
await s.close();
