// s02_remit.mjs — 10 Dec 2026, Bill To (Rule 121/140/143): STAGING today (no Bill To yet) — does a modern self-billed invoice print the joined
// "Bill To | Remit Payment To" box for a location whose Remit To is "To This Address"? Read-only: location remit fields, one recent invoice as PDF.
import { session, API, HD } from './stgapi.mjs'; import fs from 'fs'; import { execFileSync } from 'child_process';
const s = await session(); const O = new URL('./s02/', import.meta.url).pathname; fs.mkdirSync(O, { recursive: true }); const o = {};
o.version = (await s.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
const wp = await s.call('/api/workplaces'); o.loc = (wp.j?.data?.collection || []).filter((w) => w.id === HD).map((w) => ({ name: w.name, remit_to: w.remit_to, remit_to_type: w.remit_to_type, remitToAddress: w.remitToAddress, ibs: w.ibs_location_id }));
const L = ((await s.call('/api/invoices/list?per_page=100')).j?.data?.collection || []).filter((x) => x.work_place_id === HD); o.count = L.length;
for (const w of L.slice(0, 2)) { const x = await fetch(`https://${API}/api/invoices/preview?invoice_id=${w.id}&type=pdf&isEstimate=0&includeDeclined=0`, { headers: { Cookie: s.cookie, Accept: 'application/pdf', 'x-location-id': HD, Origin: 'https://app.staging.shopview.com' } }); const b = Buffer.from(await x.arrayBuffer()); const f = O + w.invoice_number; fs.writeFileSync(f + '.pdf', b);
  try { execFileSync('pdftotext', ['-layout', f + '.pdf', f + '.txt']); execFileSync('pdftoppm', ['-r', '144', '-png', '-f', '1', '-l', '1', '-singlefile', f + '.pdf', f]); (o.inv ||= []).push({ n: w.invoice_number, addr: (fs.readFileSync(f + '.txt', 'utf8').replace(/\s+/g, ' ').match(/ADDRESSES.{0,260}/i) || ['-'])[0] }); } catch { (o.inv ||= []).push({ n: w.invoice_number, err: b.slice(0, 80).toString() }); } }
fs.writeFileSync(O + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2500)); process.exit(0);
