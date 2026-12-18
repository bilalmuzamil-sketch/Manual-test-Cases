import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'branch',ticket:'14445',dir:'/tmp/qa14445b',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1600,height:1000}}); const p=s.page;
console.log('url',p.url()); console.log('MARKER',JSON.stringify(await s.marker()));
const J=async x=>{const r=await s.api(x); return r.json||r.body||r;};
const w=await J('/api/staff/my-workplaces'); console.log('workplaces',JSON.stringify(w).slice(0,600));
const c=await J('/api/companies?search=BT-S10-10&pagination[page]=1&pagination[rowsPerPage]=10'); console.log('customer',JSON.stringify(c).slice(0,500));
const f=await J('/api/auth/me/fe-permissions'); console.log('perm count',(f.data?.fe_permissions||[]).length);
await s.close();
