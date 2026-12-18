import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c,status}=await login('admin'); console.log('login',status);
const sh=(r)=>JSON.stringify(r.body).slice(0,300);
for (const p of ['/api/staff/my-workplaces','/api/bookkeeping/integration','/api/bookkeeping/unexported-items?page=1&rowsPerPage=50']) { const r=await api(c,'GET',p); console.log(p,r.status,sh(r)); }
