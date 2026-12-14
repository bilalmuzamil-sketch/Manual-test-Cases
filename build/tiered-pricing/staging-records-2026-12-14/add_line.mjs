// Tiered Pricing S10-37: give work order S2-37426 (made 19 Oct 2026, before tiers reached staging) one line with no parts.
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const WO='af0d3c2a-3879-444e-931a-cc4116d3ff6d';
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const cl=await api(S,'GET','/api/work-orders/canned-lines?pagination%5BrowsPerPage%5D=200&pagination%5Bpage%5D=1');
const list=cl.body?.data?.collection||cl.body?.data?.canned_lines||cl.body?.data||[];
console.log('canned', cl.status, Array.isArray(list)?list.length:Object.keys(list));
const arr=Array.isArray(list)?list:[];
const pick=arr.find(c=>/^ZZ/i.test(c.canned_line_name||'') && c.total_parts===0) || arr.find(c=>c.total_parts===0);
console.log('pick', pick && JSON.stringify(pick));
if (process.env.GO && pick) {
  const r=await api(S,'POST',`/api/work-orders/${WO}/lines/create-from-canned-line`,{canned_line_id:pick.id,status:'authorized'});
  console.log('create', r.status, JSON.stringify(r.body).slice(0,200));
  const v=await api(S,'GET',`/api/work-orders/lines/${WO}`); const ls=v.body?.data?.lines||v.body?.data||[];
  console.log('lines', JSON.stringify(ls).slice(0,600));
  fs.writeFileSync('add-line-out.json', JSON.stringify({canned:pick?.id, title:pick?.canned_line_name, create:r.status, lines:ls},null,1));
}
