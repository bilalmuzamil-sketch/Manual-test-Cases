// p80_apiinv.mjs — 10 Dec 2026, SV-14079 cause check: Fort Worth (Remit To "To this address", set on screen by p79). A work order invoiced BEHIND
// the screen (btapi invoiceWO = /api/invoices/create, the route used for the ticket's invoices), printed in the legacy design. Evidence ev/sv14079-api/.
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, view, FW } from './btapi.mjs'; import { ui } from './btui.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const dir = 'ev/sv14079-api/'; fs.mkdirSync(dir, { recursive: true }); const F = {}; const a = await session(); const D0 = (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
const c = await customer(a, 'BT-SV80 Customer'); const py = await customer(a, 'BT-SV80 Payer'); const as = await asset(a, c.id, 'BT-SV80 Unit'); const id = (await workOrder(a, c.id, as.vehicle_id, as.contact_id, FW)).id;
await billTo(a, id, py.id); await makeComplete(a, id); F.inv = await invoiceWO(a, id); const w = await view(a, id); F.wo = { id, number: w.display_number, status: w.status, wp: w.workplace_id };
const u = await ui(); const { p, snap } = u; const pdf = PDF(u); u.test('sv14079-api', true);
try { if (D0 !== 'legacy') await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: 'legacy' }); await pdf.finance(id);
  await snap('fin', [{ loc: p.locator('main').getByText(/Invoice: |INV-/).first(), text: 'Invoice made behind the screen' }], `Work order ${w.display_number} (Fort Worth) - Finance tab`);
  const r = await pdf.print(`${dir}Print-2`); F.print = { err: r.err, text: (r.text || '').slice(0, 1500) };
} catch (e) { F.ERR = String(e).slice(0, 300); } finally { if (D0 && D0 !== 'legacy') await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: D0 }); F.designEnd = (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign; fs.writeFileSync(dir + 'facts.json', JSON.stringify(F, null, 1)); }
console.log(JSON.stringify({ wo: F.wo, inv: F.inv, designEnd: F.designEnd, ERR: F.ERR })); console.log((F.print?.text || '').split('\n').slice(6, 13).join('\n')); await u.close?.(); process.exit(0);
