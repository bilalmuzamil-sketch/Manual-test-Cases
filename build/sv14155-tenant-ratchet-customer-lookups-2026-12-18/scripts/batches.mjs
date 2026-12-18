import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const r=await api(c,'GET','/api/customers/ibs/list-batches?pagination[page]=1&pagination[rowsPerPage]=50'); for(const b of r.body.data.response.slice(0,4)) console.log(b.id,b.created_at,b.amount,b.balance,b.status,'tx',b.transactions.map(t=>t.invoice_display_number+':'+t.balance+':'+t.status).join(','),'credits',JSON.stringify(b.credits).slice(0,200));
const p=await api(c,'GET','/api/customers/ibs/list-payments?pagination[page]=1&pagination[rowsPerPage]=50'); console.log('payments',JSON.stringify(p.body).slice(0,700));
