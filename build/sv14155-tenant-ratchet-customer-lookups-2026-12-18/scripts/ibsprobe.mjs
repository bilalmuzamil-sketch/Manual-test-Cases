import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
for (const p of ['/api/customers/ibs/list-transactions?pagination[page]=1&pagination[rowsPerPage]=10','/api/customers/ibs/list-batches?pagination[page]=1&pagination[rowsPerPage]=5','/api/ibs/settings']) {const r=await api(c,'GET',p); console.log(p,r.status,JSON.stringify(r.body).slice(0,900));}
