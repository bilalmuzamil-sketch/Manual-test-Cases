import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const { sessCookie:s, status } = await login('admin'); console.log('login', status);
const w = await api(s,'GET','/api/staff/my-workplaces');
const list = (w.body.data.collection);
for (const wp of list) {
  await changeLocation(s, wp.id, wp.timezone||'America/Edmonton');
  const r = await api(s,'GET',`/api/work-orders?pagination[page]=1&pagination[rowsPerPage]=5&search=${process.argv[2]}&showMyWorkOrders=0`);
  const wos = r.body?.data?.work_orders||[];
  if (wos.length) console.log(wp.name, wp.id, wos.map(x=>[x.id,x.number||x.work_order_number,x.status,x.company?.name||x.company_name]));
}
