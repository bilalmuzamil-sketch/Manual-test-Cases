import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const u=await api(c,'GET',`/api/bookkeeping/unexported-items?pagination[page]=1&pagination[rowsPerPage]=40`); for(const r of (u.body?.data?.collection||[]).filter(r=>/1-Parth/.test(r.customer||'')||r.type==='customer_payment_reverse')) console.log(r.id,r.type,r.typeLabel,r.number,r.customer,r.date,'|',r.errorMessage,'| ref',r.referenceId);
