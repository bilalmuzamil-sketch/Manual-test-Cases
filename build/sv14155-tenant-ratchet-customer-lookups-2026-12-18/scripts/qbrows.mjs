import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const want=process.argv[2]||'reverse'; let page=1, hits=[], types={}, tot=0;
while(page<=40){ const u=await api(c,'GET',`/api/bookkeeping/unexported-items?pagination[page]=${page}&pagination[rowsPerPage]=250`); const col=u.body?.data?.collection||[]; if(!col.length) break; tot+=col.length;
 for(const r of col){ types[r.type]=(types[r.type]||0)+1; if(r.type.includes(want)) hits.push(r);} page++; }
console.log('rows',tot,JSON.stringify(types)); for(const r of hits.slice(0,25)) console.log(r.id.slice(0,8),r.type,r.number,r.customer,r.date,(r.errorMessage||'').slice(0,110),'ref',r.referenceId);
