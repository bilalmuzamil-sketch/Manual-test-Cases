import { login, api, changeLocation } from './lib.mjs';
const { sessCookie, data } = await login('admin');
const d = {...data}; delete d.role;
console.log('login data keys', Object.keys(data), JSON.stringify(d).slice(0,1500));
const cl = await api(sessCookie,'GET','/api/work-orders/canned-lines');
const rows = cl.body?.data?.collection || cl.body?.data || [];
console.log('canned', cl.status, Array.isArray(rows)? rows.length : JSON.stringify(cl.body).slice(0,300));
if (Array.isArray(rows)) { const by={}; for (const x of rows){ const k=x.workplace_id||'none'; by[k]=(by[k]||0)+1;} console.log(by); console.log(JSON.stringify(rows[0]).slice(0,800)); }
