import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
let n=0,hits=[]; for(let page=1;page<=30;page++){ const u=await api(c,'GET',`/api/bookkeeping/unexported-items?pagination[page]=${page}&pagination[rowsPerPage]=250`); const col=u.body?.data?.collection||[]; if(!col.length) break; n+=col.length; for(const r of col) if(/1-Parth|Mud V10-04 C7/.test(r.customer||'')||/4607|4608|4609|4858|4861|5103/.test(r.number||'')) hits.push(r); }
console.log('scanned',n,'mine',hits.length); for(const r of hits) console.log(r.type,r.number,r.customer,r.date,(r.errorMessage||'').slice(0,120));
const opt=await api(c,'GET','/api/bookkeeping/integration/options-sync'); console.log('qb options-sync',JSON.stringify(opt.body.data));
