import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const M='e4e641c8-050c-40c8-8bfa-e545b56a4814';
for (const p of [`/api/pricing/matrices/${M}`,`/api/pricing/matrices/view/${M}`]) { const r=await api(S,'GET',p); console.log(p, r.status, JSON.stringify(r.body).slice(0,99999)); if(r.status===200) break; }
