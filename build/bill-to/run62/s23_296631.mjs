// s23_296631.mjs — 11 Dec 2026, Bill To 296631 (Chris Ward Q42: on OLD data, adding a line to a Complete work order whose invoice is Paid creates a new
// work order and copies the Bill To). Dipesh made S12289-20317 old data (Complete + paid invoice); a line was added at ~15:50 UTC (p120) → new work order
// S12289-20321. This script pictures the rest: the new work order, its Bill To, picking "BT-S3-10 Other", and the original afterwards. Folder ev/296631.
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { BT, fieldState, clickBT, norm } from './lock5.mjs'; import fs from 'fs';
const OLD = '8f574eb0-e2b6-40b6-9730-4e7e8b8630c9', NEW = 'b681b3bf-2485-4087-b5fa-569b1ca254b3'; const a = await session(); const u = await ui(); const { p, snap } = u; u.test('296631');
const F = {}; const save = () => fs.writeFileSync('ev/296631/facts.json', JSON.stringify(F, null, 1)); const statusLoc = () => p.locator('main').getByText(/^(Invoiced|Paid|Complete|Approved|Estimate|Open)$/).first();
try {
  await u.openJob(`/workorders/${NEW}`); await p.waitForTimeout(5000); F.s3 = { status: norm(await statusLoc().innerText().catch(() => '')), head: norm(await p.locator('main').innerText()).slice(0, 300) };
  await snap('new-wo', [{ loc: p.getByText('S12289-20321').first(), text: 'New work order S12289-20321' }, { loc: p.getByText('BT-S3-10 Shop').first(), text: 'Customer BT-S3-10 Shop' }, { loc: p.getByText(/ZZAUTOTEST added line after paid/).first(), text: 'The added line moved here' }], 'Step 3: the new work order made when a line was added to S12289-20317');
  F.s4 = { field: await fieldState(p), saved: (await view(a, NEW)).bill_to_company_name }; await snap('new-bt', [{ loc: BT(p), text: 'Bill To reads BT-S3-10 Payer (copied)' }], 'Step 4: its Customer card: Bill To BT-S3-10 Payer');
  await clickBT(p); await BT(p).locator('input').fill('BT-S3-10 Other'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S3-10 Other' }).first().click(); await p.waitForTimeout(3500);
  F.s5 = { field: await fieldState(p), saved: (await view(a, NEW)).bill_to_company_name }; await snap('new-other', [{ loc: BT(p), text: 'Bill To now BT-S3-10 Other' }], 'Step 5: "BT-S3-10 Other" picked on the new work order'); save();
  await u.openJob(`/workorders/${OLD}`); await p.waitForTimeout(5000); F.s6 = { status: norm(await statusLoc().innerText().catch(() => '')), view: (await view(a, OLD)).status };
  await snap('old', [{ loc: statusLoc(), text: 'Status of S12289-20317 now' }, { loc: BT(p), text: 'Bill To still BT-S3-10 Payer' }], 'Steps 6-7: the original work order S12289-20317 afterwards');
  F.s7 = { field: await fieldState(p), saved: (await view(a, OLD)).bill_to_company_name };
  await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); F.fin = norm(await p.locator('main').innerText()).slice(0, 500);
  await snap('old-fin', [{ loc: p.locator('main').getByText(/Paid|Balance/).first(), text: 'Its invoice INV-S12289-20317 is still paid in full' }], 'Step 6: the original\'s Finance tab: invoice paid in full');
} catch (e) { F.ERR = String(e).slice(0, 300); await snap('error', [], 'error'); }
save(); console.log(JSON.stringify(F).slice(0, 2500)); process.exit(0);
