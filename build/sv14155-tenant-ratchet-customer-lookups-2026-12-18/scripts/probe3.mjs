import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin');
for (const [id,tz,n] of [['b3c8c820-f815-4cf1-8938-10956c5ee71a','America/Edmonton','HD'],['41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles','US']]) {
  console.log(n,(await changeLocation(c,id,tz)).status);
  const i=await api(c,'GET','/api/bookkeeping/integration'); console.log(' coll',JSON.stringify(i.body.data.collection).slice(0,300));
  for (const p of ['/api/bookkeeping/integration/status','/api/bookkeeping/connection','/api/bookkeeping/integration/options-sync']) {const r=await api(c,'GET',p); console.log(' ',p,r.status,JSON.stringify(r.body).slice(0,250));}
  const u=await api(c,'GET','/api/bookkeeping/unexported-items?page=1&rowsPerPage=3'); console.log(' first',JSON.stringify(u.body.data.collection[0]).slice(0,400));
}
