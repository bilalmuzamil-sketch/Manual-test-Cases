import { login, api, changeLocation } from './lib.mjs';
const { sessCookie } = await login('admin');
for (const [id,tz] of [['39522bc6','Pacific/Fiji']]) {}
const wp = (await api(sessCookie, 'GET', '/api/staff/my-workplaces')).body.data.collection;
const dvi = wp.find(w=>w.name==='DVI Test'); console.log(dvi.id);
await changeLocation(sessCookie, dvi.id, dvi.timezone);
const d = await api(sessCookie,'GET','/api/staff/available-departments'); console.log('dep', d.status, JSON.stringify(d.body).slice(0,1500));
const cl = await api(sessCookie,'GET','/api/work-orders/canned-lines');
console.log(JSON.stringify((cl.body?.data?.collection||cl.body?.data).filter(r=>r.workplace_id===dvi.id&&r.total_parts===0).map(r=>[r.id,r.canned_line_name,r.fixed_price,r.labour_rate,r.time_estimate])));
const now=new Date(); 
const b = await api(sessCookie,'GET',`/api/schedule/board?from=2026-12-01T00:00:00Z&to=2027-01-31T00:00:00Z`); console.log('board', b.status, JSON.stringify(b.body).slice(0,600));
// back to Lethbridge
await changeLocation(sessCookie,'f8a8b802-7780-4b16-bf10-343caeb616b2','America/Edmonton');
