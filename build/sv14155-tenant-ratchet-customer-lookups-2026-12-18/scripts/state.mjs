// prints the customer account's open transactions, payments, deposits (staging, HD)
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const ACC=process.argv[2]||'f6caa16b-6534-48b6-b196-c151e1488f3d';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const u=await api(c,'GET','/api/customer-account/list-unpaid-transaction?accountId='+ACC); const ul=u.body?.data?.response?.collection||u.body?.data?.collection||[];
console.log('UNPAID',u.status); for(const t of (Array.isArray(ul)?ul:[])) console.log(' ',t.id.slice(0,8),t.type,t.invoice_display_number||t.credit_memo_number||t.number||'',t.amount,'bal',t.balance,t.status);
if(!Array.isArray(ul)) console.log(JSON.stringify(u.body).slice(0,500));
const pm=await api(c,'GET','/api/customer-payment/list?accountId='+ACC+'&pagination[page]=1&pagination[rowsPerPage]=15'); const pl=pm.body?.data?.response?.collection||pm.body?.data?.collection||pm.body?.data?.response||[];
console.log('PAYMENTS',pm.status); for(const t of (Array.isArray(pl)?pl:[]).slice(0,15)) console.log(' ',t.id.slice(0,8),t.date||t.created_at,t.amount,t.status,t.payment_method_label||t.payment_method,(t.invoices||t.transactions||[]).map(i=>i.invoice_display_number||i.number).join(','));
if(!Array.isArray(pl)) console.log(JSON.stringify(pm.body).slice(0,500));
const dp=await api(c,'GET','/api/customer-deposits/list?accountId='+ACC); const dl=dp.body?.data?.response?.collection||dp.body?.data?.collection||dp.body?.data?.response||[];
console.log('DEPOSITS',dp.status); for(const t of (Array.isArray(dl)?dl:[]).slice(0,10)) console.log(' ',t.id.slice(0,8),t.number||t.deposit_number,t.amount,'open',t.open_balance??t.balance,t.status);
if(!Array.isArray(dl)) console.log(JSON.stringify(dp.body).slice(0,400));
