import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const r=await api(c,'GET','/api/customers/ibs/list-transactions?pagination[page]=1&pagination[rowsPerPage]=200'); const col=r.body.data.response.collection; console.log('count',col.length, r.body.data.response.batch_transactions_count);
const by={}; for(const t of col){ (by[t.customer_name]=by[t.customer_name]||[]).push(t); }
for(const [k,v] of Object.entries(by).sort((a,b)=>b[1].length-a[1].length).slice(0,12)) console.log(k,'|',v.length,'|',v.map(t=>`${t.type}:${t.invoice_display_number||''}:${t.balance}`).slice(0,6).join(' '), '| acct',v[0].customer_account_id);
