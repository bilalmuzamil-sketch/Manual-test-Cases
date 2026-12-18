// Cross-organization probe: Org B's own session acts on Org A (Iron Ridge) records; compare with an unknown id; re-read Org A after.
import fs from 'fs';
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const sso=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')).sv_sso_session; const B='sv_sso_session='+sso+'; '+fs.readFileSync('/tmp/orgb/cookie','utf8').trim();
const arr=b=>b?.data?.response?.collection||b?.data?.collection||b?.data?.response||[];
const {sessCookie:A}=await login('admin'); await changeLocation(A,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const pays=arr((await api(A,'GET','/api/customer-payment/list?accountId=f6caa16b-6534-48b6-b196-c151e1488f3d&pagination[page]=1&pagination[rowsPerPage]=20')).body);
const pay=pays.find(x=>Math.abs(x.amount-165.83)<0.001); const ibsPay=arr((await api(A,'GET','/api/customers/ibs/list-payments?pagination[page]=1&pagination[rowsPerPage]=20')).body).find(x=>Math.abs(x.payment_statements_amount-153.16)<0.001);
const ids={payment:pay.id, ibsPayment:ibsPay.id, batchTx:'cf263059-f4bc-47a2-8a06-11369d6a85ba', invoiceTx:'67b4d9ac', credit:'aebaec82-9370-44d2-a1d6-171aef4ff429', deposit:'a258f1c3-36e7-45c6-9b8a-3f717f7663fd'};
const un=arr((await api(A,'GET','/api/customer-account/list-unpaid-transaction?accountId=e6906033-d1a9-4459-8ee0-5eb6637ff6b0')).body); ids.invoiceTx=un.find(t=>t.id.startsWith('67b4d9ac')).id;
console.log('Org B whoami', (await api(B,'GET','/api/auth/me')).status);
const U='00000000-0000-4000-8000-000000000001'; const d=new Date().toISOString().slice(0,10);
const calls=[
 ['reverse customer payment','/api/customer-account/reverse-customer-payment',id=>({id,reason:'ZZAUTOTEST cross-org probe'}),ids.payment],
 ['reverse IBS batch payment','/api/customers/ibs/reverse-payment',id=>({id}),ids.ibsPayment],
 ['remove invoice from IBS batch','/api/customers/ibs/remove-from-batch',id=>({customer_transaction_id:id}),ids.batchTx],
 ['remove invoice from payment (rollback)','/api/invoices/remove-customer-transaction',id=>({id}),ids.invoiceTx],
 ['cash out credit memo',id=>`/api/credit-memos/${id}/cash-out`,id=>({amount:1,payment_method:'cash',date:d,reason:'ZZAUTOTEST cross-org probe'}),ids.credit],
 ['cash out deposit',id=>`/api/deposits/${id}/cash-out`,id=>({amount:1,payment_method:'cash',date:d,reason:'ZZAUTOTEST cross-org probe'}),ids.deposit],
 ['reverse deposit',id=>`/api/deposits/${id}/reverse`,id=>({}),ids.deposit],
];
const out=[];
for(const [name,path,body,id] of calls){ const pth=typeof path==='function'?path:()=>path;
 const r1=await api(B,'POST',pth(id),body(id)); const r2=await api(B,'POST',pth(U),body(U));
 const line=`${name}: Org A record -> ${r1.status} ${JSON.stringify(r1.body).slice(0,140)} | unknown id -> ${r2.status} ${JSON.stringify(r2.body).slice(0,140)}`; console.log(line); out.push({name,orgA:[r1.status,r1.body],unknown:[r2.status,r2.body]}); }
fs.writeFileSync('../ev/xorg.json',JSON.stringify({ids,out,at:new Date().toISOString()},null,1));
