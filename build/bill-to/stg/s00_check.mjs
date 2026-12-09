// s00_check.mjs — is Bill To on Staging yet? App version meta + work order view fields (bill_to_*) + customer default field. Output s00/out.json.
import { session, APP } from './stgapi.mjs'; import fs from 'fs';
const o = { at: new Date().toISOString() }; const h = await (await fetch(APP + '/')).text(); o.version = (h.match(/name="app-version" content="([^"]+)"/) || [])[1] || (h.match(/v\d+\.\d+\.\d+-[0-9a-f]{7}/) || [])[0];
const a = await session(); const w = await a.call('/api/work-orders?per_page=1'); const id = (w.j?.data?.collection || [])[0]?.id || (w.j?.data?.collection || [])[0]?.work_order_id; o.wo = w.status;
if (id) { const v = await a.call('/api/work-orders/view/' + id); const wo = v.j?.data?.work_order || v.j?.data || {}; o.billToFields = Object.keys(wo).filter((k) => /bill_to/.test(k)); }
fs.mkdirSync('s00', { recursive: true }); fs.writeFileSync('s00/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o));
