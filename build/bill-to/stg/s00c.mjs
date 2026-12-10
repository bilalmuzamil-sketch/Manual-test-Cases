// s00c.mjs — header added 10 Dec 2026 so recall.py finds it — STAGING (Bill To): find work order S2-43583, read it, and record its id, number, status and invoice into s00/out.json.
import { session } from './stgapi.mjs'; import fs from 'fs';
const a = await session(); const w = await a.call('/api/work-orders?search=S2-43583&per_page=3'); const x = w.j.data.work_orders[0]; const id = x.id || x.workOrderId || x.work_order_id;
const v = await a.call('/api/work-orders/view/' + id); const wo = v.j?.data?.work_order || v.j?.data || {};
const o = JSON.parse(fs.readFileSync('s00/out.json')); Object.assign(o, { wo43583: { id, number: wo.display_number, status: wo.status, invoice_id: wo.invoice_id, balance: wo.invoice_balance, company: wo.company_name }, billToFields: Object.keys(wo).filter((k) => /bill_to/.test(k)) });
fs.writeFileSync('s00/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o));
