import { login, api, changeLocation } from './lib.mjs';
const { sessCookie } = await login('admin');
for (const [id,tz] of [['f8a8b802-7780-4b16-bf10-343caeb616b2','America/Edmonton'],['613d5730-af58-47c5-ad64-52bb5a8cf58d','America/Edmonton'],['41369a91','x']]) {
  if (id.length<10) continue;
  await changeLocation(sessCookie,id,tz);
  const cl = await api(sessCookie,'GET','/api/work-orders/canned-lines');
  const rows = cl.body?.data?.collection || cl.body?.data || [];
  console.log(id.slice(0,8),'canned',rows.length, rows.filter(r=>r.total_parts===0).slice(0,3).map(r=>[r.id,r.canned_line_name,r.workplace_id?.slice(0,8)]));
  const st = await api(sessCookie,'GET','/api/staff?pagination[rowsPerPage]=5');
  console.log('staff', st.status, JSON.stringify(st.body).slice(0,1500));
}
