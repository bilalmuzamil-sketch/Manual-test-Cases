import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const { sessCookie } = await login('admin');
const w = await api(sessCookie,'GET','/api/staff/my-workplaces');
const list = (w.body?.data?.collection || w.body?.data || []);
console.log('workplaces', list.length);
for (const p of list) {
  const id=p.id||p.workplace_id, tz=p.timezone||p.workplace_timezone||'America/Edmonton';
  await changeLocation(sessCookie,id,tz);
  let all=[],page=1;
  while(true){ const r=await api(sessCookie,'GET',`/api/invoices/list?pagination[page]=${page}&pagination[rowsPerPage]=1000`); const col=r.body?.data?.collection||[]; all.push(...col); if(col.length<1000||page>60)break; page++; }
  const by={}; for(const i of all){ if(i.work_place_id!==id) continue; (by[i.work_order_id]??=[]).push(i);}
  const multi=Object.values(by).filter(l=>l.length>1);
  const multiNV=multi.filter(l=>l.filter(i=>i.status!=='void').length>1);
  console.log((p.name||'').slice(0,30).padEnd(30), id.slice(0,8), 'inv',all.length,'multi',multi.length,'multi non-void',multiNV.length, multiNV.slice(0,5).map(l=>l.map(i=>i.invoice_display_number+'/'+i.status).join('+')).join(' ; '));
}
