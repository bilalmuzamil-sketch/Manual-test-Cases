// p79_fw_tothis.mjs — 10 Dec 2026, SV-14079 re-check at the ticket's own location: set Fort Worth Fleet Center's Remit To to "To this address"
// ON SCREEN (as the ticket's step 2), print LEGACY invoices INV-S12289-20245 (made on screen at Fort Worth, p78) and INV-S12289-19967 (the ticket's),
// then put the design back. Afterwards run `MODE=save node p24_custom.mjs` to restore the Custom remit. Evidence ev/sv14079-recheck-fw2/.
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const dir = 'ev/sv14079-recheck-fw2/'; fs.mkdirSync(dir, { recursive: true }); const F = {}; const out = () => fs.writeFileSync(dir + 'facts.json', JSON.stringify(F, null, 1));
const a = await session(); const D0 = (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign; F.designStart = D0;
const u = await ui(); const { p, snap } = u; const pdf = PDF(u); u.test('sv14079-recheck-fw2', true);
const WO = { new: JSON.parse(fs.readFileSync('seed78.json', 'utf8')).wo.id, old: 'd47916d3-dacf-4bb5-8631-ec08f68f4a88' };
try {
  await u.s.go('/administration/locations'); await p.waitForTimeout(4000);
  await p.locator('main tr').filter({ hasText: 'Fort Worth Fleet Center' }).first().locator('i, button').filter({ hasText: /^edit_note$/ }).first().click(); await p.waitForTimeout(3000);
  const d = p.locator('.q-dialog:visible').last(); const f = d.locator('.q-field').filter({ hasText: 'Remit To' }).first(); await f.click(); await p.waitForTimeout(1200);
  F.opts = await p.locator('.q-menu:visible .q-item').allInnerTexts(); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'To this address' }).first().click(); await p.waitForTimeout(1500);
  await f.scrollIntoViewIfNeeded(); await snap('remit', [{ loc: f, text: 'Remit To set to "To this address"' }], 'Fort Worth Fleet Center - Edit Location, Remit To "To this address"');
  await d.getByRole('button', { name: /Save/ }).last().click(); await p.waitForTimeout(3500);
  const w = ((await a.call('/api/workplaces')).j?.data?.collection || []).find((x) => x.name === 'Fort Worth Fleet Center'); F.readBack = { remit_to: w?.remit_to, remit_to_type: w?.remit_to_type, remitToAddress: w?.remitToAddress };
  if (D0 !== 'legacy') F.designSet = (await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: 'legacy' })).status;
  for (const [k, id] of Object.entries(WO)) { await pdf.finance(id); await snap('fin-' + k, [{ loc: p.locator('main').getByText(/Invoice: |INV-/).first(), text: 'The invoice' }], `Finance tab (${k === 'new' ? 'S12289-20245, made on screen at Fort Worth' : 'S12289-19967, the ticket\'s invoice'})`);
    const r = await pdf.print(`${dir}Print-${k}`); F['print_' + k] = { err: r.err, text: (r.text || '').slice(0, 1500) }; }
} catch (e) { F.ERR = String(e).slice(0, 300); } finally { if (D0 && D0 !== 'legacy') F.designRestore = (await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: D0 })).status; F.designEnd = (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign; out(); }
console.log(JSON.stringify({ opts: F.opts, readBack: F.readBack, designEnd: F.designEnd, ERR: F.ERR })); for (const k of ['new', 'old']) { console.log('---', k); console.log((F['print_' + k]?.text || '').split('\n').slice(6, 13).join('\n')); }
await u.close?.(); process.exit(0);
