// p118_oldwo.mjs — 10 Dec 2026, Bill To 296631 (Chris Ward question 42): picture the work order made for it (seed42.json, S12289-20317: Paid,
// Bill To BT-S3-10 Payer) — the state a developer is asked to turn into old data (Complete with the paid invoice). Folder ev/296631-q42.
import { ui } from './btui.mjs'; import { BT } from './lock5.mjs'; import fs from 'fs';
const o = JSON.parse(fs.readFileSync('seed42.json')); const u = await ui(); const { p, snap } = u; u.test('296631-q42');
await u.openJob(`/workorders/${o.id}`); await p.waitForTimeout(4000);
await snap('paid', [{ loc: p.getByText(/^\s*Paid\s*$/).first(), text: 'S12289-20317 is Paid (new data)' }, { loc: BT(p), text: 'Bill To BT-S3-10 Payer' }], 'Work order S12289-20317 made for this test: Paid, billed to BT-S3-10 Payer');
await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).first().click(); await p.waitForTimeout(1500);
await snap('menu', [{ loc: p.locator('.q-menu:visible').first(), text: 'Work order menu: no reopen action on new data' }], 'Its three-dots menu');
process.exit(0);
