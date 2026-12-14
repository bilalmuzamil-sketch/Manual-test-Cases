import { login, api, changeLocation } from './lib.mjs';
const { sessCookie } = await login('admin');
const wp = (await api(sessCookie, 'GET', '/api/staff/my-workplaces')).body.data.collection;
for (const w of wp) {
  await changeLocation(sessCookie, w.id, w.timezone);
  const cl = await api(sessCookie,'GET','/api/work-orders/canned-lines');
  const rows = (cl.body?.data?.collection || cl.body?.data || []).filter(r=>r.workplace_id===w.id);
  const lt = await api(sessCookie,'GET','/api/labour-types');
  console.log(w.name, 'canned(no parts)', rows.filter(r=>r.total_parts===0).length, 'labour', lt.status, Array.isArray(lt.body?.data?.collection)?lt.body.data.collection.length:'');
}
