// staging: status + bill-to + invoice of each WO id
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles');
for(const id of process.argv.slice(2)){ const w=(await api(c,'GET','/api/work-orders/view/'+id)).body.data.work_order; const o={number:w.number,status:w.status_value}; for(const k of Object.keys(w).filter(k=>/bill_?to|invoice_id|invoiceId/i.test(k))) o[k]=typeof w[k]==='object'?JSON.stringify(w[k]).slice(0,120):w[k]; console.log(JSON.stringify(o)); }
