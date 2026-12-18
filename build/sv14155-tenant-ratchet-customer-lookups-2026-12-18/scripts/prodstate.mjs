import {login,api} from './prodapi.mjs'; await login();
const A=process.argv[2]||'81184e5b-4a9c-4097-8bf0-d1176698cf6e'; const arr=b=>b?.data?.response?.collection||b?.data?.collection||b?.data?.response||[];
for(const t of arr((await api('GET','/api/customer-account/list-unpaid-transaction?accountId='+A)).body)) console.log(' ',t.id,t.type,t.invoice_display_number||'',t.amount,'bal',t.balance,t.status);
for(const t of arr((await api('GET','/api/customer-payment/list?accountId='+A+'&pagination[page]=1&pagination[rowsPerPage]=5')).body)) console.log(' PAY',t.id,t.payment_date,t.payment_statements_amount??t.amount,t.payment_method);
