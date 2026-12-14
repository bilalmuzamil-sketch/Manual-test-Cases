// s33p1.mjs — 14 Dec 2026, Bill To 587673 (case 10006518, PRD v33 S16-R3: a Bill To with no portal contacts gets no "invoice created" email), on sv12289
// (the portal's shop site): work order V1 (seedV33.json, "BT-S16-3 Fleet" billed to "BT-S16-10 Payer <sfx>", which has no contacts) → Finance tab →
// "Create Invoice" through the screen; records the time for the mailbox check of "BT-S16-3 Fleet Contact" (done with Gmail, pictures blurred). ev/587673/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedV33.json')); const u = await ui(); const { p, snap, norm } = u; u.test('587673'); const F = {};
const BT = () => p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); const ciBtn = () => p.locator('button:visible', { hasText: 'Create Invoice' }).first();
await u.openJob('/workorders/' + S.V1.id); await p.waitForTimeout(3000); F.billTo = norm(await BT().innerText().catch(() => ''));
await u.custPage(S.V1payer.id); const cb = await p.locator('main').first().innerText(); F.payerContacts = (cb.match(/Contacts\s*\n?\s*(\d+)/) || [])[1]; await snap('payer', [{ loc: p.getByText('Contacts', { exact: true }).first(), text: `${S.V1payer.name}: 0 contacts, so no portal contact` }], 'The Bill To has no contacts at all');
await u.openJob('/workorders/' + S.V1.id); await p.waitForTimeout(3000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
await snap('finance', [{ loc: ciBtn(), text: 'Create Invoice' }, { loc: BT(), text: `Bill To: ${S.V1payer.name}` }], 'Step 1: Finance tab'); F.invAt = new Date().toISOString(); await ciBtn().click(); await p.waitForTimeout(6000);
F.after = norm(await p.locator('main').first().innerText()).slice(0, 300); await snap('invoiced', [{ loc: p.getByText(/Invoice/).first(), text: 'Step 2: invoice created' }], 'Step 2: after Create Invoice');
F.version = await p.locator('meta[name=app-version]').getAttribute('content').catch(() => null); fs.writeFileSync(u.dirOf() + 'facts.json', JSON.stringify(F, null, 1)); console.log(JSON.stringify(F)); process.exit(0);
