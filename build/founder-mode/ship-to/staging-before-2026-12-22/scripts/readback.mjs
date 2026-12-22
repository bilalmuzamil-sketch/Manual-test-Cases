import { api } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); const CK=Object.entries(c).map(([k,v])=>`${k}=${v}`).join('; ');
const ST=JSON.parse(fs.readFileSync('state.json','utf8')); const out={at:new Date().toISOString(), method:'GET only, shared cookie set as given (no quick-login, no location change, no impersonation)', cases:{}};
const me=await api(CK,'GET','/api/staff/my-workplaces'); out.session=me.status;
if(me.status>=300){ console.log('session', me.status, JSON.stringify(me.body).slice(0,120)); process.exit(0); }
const coll=r=>r.body?.data?.collection||r.body?.data||[];
for(const [k,v] of Object.entries(ST)){ const R=v.records||{}; const o={};
  const cu=coll(await api(CK,'GET',`/api/customers?search=${encodeURIComponent(R.customer)}&limit=10`)); o.customer=cu.some(x=>(x.name||'').trim()===R.customer)?'present':'NOT FOUND';
  const sf=coll(await api(CK,'GET',`/api/staff?limit=20&search=${encodeURIComponent('ST-S-'+k)}`)); o.tester=sf.some(x=>x.email===v.tester?.email)?'present':'NOT FOUND';
  for(const [s,w] of Object.entries(R.wos||{})){ const r=await api(CK,'GET','/api/work-orders/view/'+w.id); const ww=r.body?.data?.work_order; o['wo'+s]=r.status<300&&ww?`${ww.display_number} ${ww.status} sub ${ww.sub_total} total ${ww.total_cost}`:`HTTP ${r.status} (read needs the session's location to be Heavy Duty)`; }
  out.cases[k]=o; }
const iv=await api(CK,'GET','/api/organizations/invoice-settings/view'); out.documentDesign=iv.body?.data?.documentDesign;
fs.writeFileSync('/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22/readback-shared-cookie.json', JSON.stringify(out,null,1)); console.log(JSON.stringify(out).slice(0,2500));
