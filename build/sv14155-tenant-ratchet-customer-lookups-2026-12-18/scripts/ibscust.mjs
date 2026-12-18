import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
for(const id of process.argv.slice(2)){ for(const p of ['/api/customers/'+id,'/api/customers/view/'+id,'/api/companies/'+id]){ const r=await api(c,'GET',p); if(r.status===200){ const s=JSON.stringify(r.body); console.log(p, s.match(/"ibs[^,]*/g)?.join(' '), s.match(/"name":"[^"]*"/)?.[0]); break;} else console.log(p,r.status);} }
