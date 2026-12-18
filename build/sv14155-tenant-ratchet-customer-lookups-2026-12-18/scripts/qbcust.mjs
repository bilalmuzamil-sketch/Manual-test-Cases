import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const u=await api(c,'GET',`/api/bookkeeping/unexported-items?pagination[page]=1&pagination[rowsPerPage]=60`); for(const r of (u.body?.data?.collection||[]).filter(r=>r.date>='2026-12-18')) console.log(r.type,r.number,r.customer,r.date,(r.errorMessage||'').slice(0,90));
