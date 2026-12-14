import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const WO=process.argv[2];
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const v=(await api(S,'GET','/api/work-orders/view/'+WO)).body?.data?.work_order||{};
const keys=Object.keys(v).filter(k=>/version|updated|status|lock|revision|hash/i.test(k));
console.log(JSON.stringify(Object.fromEntries(keys.map(k=>[k,v[k]]))));
for (const st of ['estimate','approved','authorized','pending','in_progress','uncomplete']) {
  for (const extra of [{}, {version:v.version, updated_at:v.updated_at, expected_updated_at:v.updated_at, last_updated_at:v.updated_at}]) {
    const r=await api(S,'POST','/api/work-orders/change-status',{id:WO,status:st,...extra});
    console.log(st, Object.keys(extra).length?'+ver':'', r.status, JSON.stringify(r.body).slice(0,160));
    if (r.status<300) { const a=(await api(S,'GET','/api/work-orders/view/'+WO)).body?.data?.work_order; console.log('NOW', a?.status); process.exit(0);} }
}
const sts=await api(S,'GET','/api/work-orders/statuses'); console.log('statuses', JSON.stringify(sts.body).slice(0,600));
