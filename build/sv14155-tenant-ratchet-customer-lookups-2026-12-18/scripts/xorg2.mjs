import fs from 'fs';
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const sso=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')).sv_sso_session; const B='sv_sso_session='+sso+'; '+fs.readFileSync('/tmp/orgb/cookie','utf8').trim();
const arr=b=>b?.data?.response?.collection||b?.data?.collection||b?.data?.response||[];
const w=await api(B,'GET','/api/staff/my-workplaces'); console.log('Org B workplaces',w.status,JSON.stringify(w.body).slice(0,300));
const {sessCookie:A}=await login('admin'); await changeLocation(A,'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const {ids}=JSON.parse(fs.readFileSync('../ev/xorg.json','utf8'));
const p=arr((await api(A,'GET','/api/customer-payment/list?accountId=f6caa16b-6534-48b6-b196-c151e1488f3d&pagination[page]=1&pagination[rowsPerPage]=20')).body).find(x=>x.id===ids.payment);
console.log('payment',JSON.stringify(p).slice(0,220));
console.log('ibs payment listed',!!arr((await api(A,'GET','/api/customers/ibs/list-payments?pagination[page]=1&pagination[rowsPerPage]=20')).body).find(x=>x.id===ids.ibsPayment));
const un=arr((await api(A,'GET','/api/customer-account/list-unpaid-transaction?accountId=e6906033-d1a9-4459-8ee0-5eb6637ff6b0')).body); for(const k of ['invoiceTx','batchTx','credit']){ const t=un.find(t=>t.id===ids[k]); console.log(k,t?.invoice_display_number||'',t?.status,t?.balance,'batch',t?.ibs_batch_id);} 
const dr=await api(A,'GET','/api/customer-deposits/list?accountId=f6caa16b-6534-48b6-b196-c151e1488f3d'); console.log('deposit',JSON.stringify(arr(dr.body).find(x=>x.id===ids.deposit)||dr.body).slice(0,260));
