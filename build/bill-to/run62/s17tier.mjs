// s17tier.mjs — 14 Dec 2026, Bill To PRD v33 S7-R3 (Chris 14 Dec: "the work order uses the customer's pricing tier, never the Bill To's"): on qb1,
// work order for "BT-S7-3 Work" (Work Order Tier 1 · Default, General Matrix 300% markup for $0–$10 cost) billed first to itself, then to "BT-S7-3 Payer"
// (Work Order Tier 2 · BT-S7-3 Tier ZZAUTOTEST, 10% markup). A part costing $5.00 must sell at $20.00 before AND after the Bill To change, and a second
// part added after the change must also be $20.00 — never $5.50. Positive control: the same part on the Payer's own work order is $5.50 (proves the tier
// is live, so "$20.00" is not just the matrix ignoring tiers). Seed: seedT.mjs. Evidence: ev/<ITEM>/ (ITEM env, default 'tier').
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedT.json')); const ITEM = process.env.ITEM || 'tier'; const u = await ui(); const { p, snap, norm, menuItems } = u; u.test(ITEM); const F = {};
const dlg = () => p.locator('.q-dialog:visible').last(); const BT = () => p.locator('label').filter({ hasText: /^\s*Bill To/ }).first();
async function addPart(title, pn) { // New Line → Title → Save & Add Part → New Part Request: Part Number, Quantity 1, Cost 5.00 → read Sell Price → Save & Close
  await p.locator('main .q-btn').filter({ hasText: /^New Line$/ }).first().click(); await p.waitForTimeout(2500);
  const t = dlg().locator('label').filter({ hasText: /Title/ }).first().locator('input'); await t.click(); await t.fill(title); await p.waitForTimeout(800); await t.press('Tab'); await p.waitForTimeout(800);
  await dlg().getByText('New Line', { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(500);
  await p.locator('.q-btn').filter({ hasText: 'Save & Add Part' }).first().click(); await p.waitForTimeout(3000);
  console.log('AFTER SAVE&ADD', (await p.locator('.q-dialog:visible').allInnerTexts()).join(' || ').replace(/\n+/g, ' | ').slice(0, 600));
  const A = (n) => dlg().locator(`input[aria-label="${n}"]`).first();
  await A('Part number').fill(pn); await p.waitForTimeout(1500); await p.keyboard.press('Tab'); await p.waitForTimeout(800); await A('Description').fill('ZZAUTOTEST tier part'); await A('Quantity').fill('1'); await A('Cost').fill('5.00'); await A('Cost').press('Tab'); await p.waitForTimeout(2500);
  const sell = await A('Sell price').inputValue(); console.log('PN now', await A('Part number').inputValue()); const cat = norm(await dlg().locator('label').filter({ hasText: /Category/ }).first().innerText());
  return { sell, cat }; }
const save = async () => { await dlg().locator('.q-btn').filter({ hasText: 'Save & Close' }).first().click(); await p.waitForTimeout(3500); };
const partsRows = async () => { await p.locator('main .q-tab').filter({ hasText: /^Parts/ }).first().click(); await p.waitForTimeout(3000); return p.locator('main tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); };
const linesTab = async () => { await p.locator('main .q-tab').filter({ hasText: /^Lines/ }).first().click(); await p.waitForTimeout(2500); };
// Step 1 — work order opens, Bill To = the customer itself; the customer's tier is shown on its customer page (read at the end)
await u.openJob('/workorders/' + S.wo.id); await p.waitForTimeout(3000); F.s1 = norm(await BT().innerText());
await snap('wo', [{ loc: BT(), text: 'Bill To: the customer itself' }], 'Step 1: work order for BT-S7-3 Work, billed to itself');
// Step 2 — first part, cost $5.00
F.s2 = await addPart('ZZ tier check 1', 'ZZ-TIER-1'); await snap('part1', [{ loc: dlg().locator('label').filter({ hasText: /Sell Price/ }).first(), text: `Sell Price ${F.s2.sell} (customer's tier: Default, 300%)` }], 'Step 2: Cost 5.00 gives the Sell Price');
await save(); F.s2rows = await partsRows(); await snap('parts1', [{ loc: p.locator('main tbody tr').filter({ hasText: 'ZZ-TIER-1' }).first(), text: 'ZZ-TIER-1 at $20.00' }], 'Step 2: Parts tab');
// Step 3 — change the Bill To to the Payer (tier 2)
await linesTab(); await BT().locator('input').fill(S.Payer.name); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: S.Payer.name }).first().click(); await p.waitForTimeout(3500);
F.s3 = norm(await BT().innerText()); await snap('billto', [{ loc: BT(), text: `Bill To now ${S.Payer.name} (Work Order Tier 2)` }], 'Step 3: Bill To changed to the payer');
// Step 4 — the first part keeps $20.00
F.s4rows = await partsRows(); await snap('parts-after', [{ loc: p.locator('main tbody tr').filter({ hasText: 'ZZ-TIER-1' }).first(), text: 'Still $20.00 after the Bill To change' }], 'Step 4: Parts tab after the Bill To change');
// Step 5 — a second part added now is priced on the customer's tier too
await linesTab(); F.s5 = await addPart('ZZ tier check 2', 'ZZ-TIER-2'); await snap('part2', [{ loc: dlg().locator('label').filter({ hasText: /Sell Price/ }).first(), text: `Sell Price ${F.s5.sell}: customer's tier, not the payer's ($5.50)` }], 'Step 5: second part after the Bill To change');
await save(); F.s5rows = await partsRows(); await snap('parts2', [{ loc: p.locator('main tbody tr').filter({ hasText: 'ZZ-TIER-2' }).first(), text: 'ZZ-TIER-2 at $20.00' }], 'Step 5: Parts tab');
// Step 6 — positive control: the payer's own work order prices the same part at $5.50
await u.openJob('/workorders/' + S.payerWo.id); await p.waitForTimeout(3000); F.s6 = await addPart('ZZ tier check control', 'ZZ-TIER-C'); await snap('control', [{ loc: dlg().locator('label').filter({ hasText: /Sell Price/ }).first(), text: `Sell Price ${F.s6.sell} on the payer's own work order (tier 2, 10%)` }], "Step 6: control - the payer's own work order");
await save();
// tiers as shown on the two customer pages
for (const k of ['Work', 'Payer']) { await u.custPage(S[k].id); const b = await p.locator('main').first().innerText(); const i = b.indexOf('Work Order Tier'); F['tier' + k] = norm(b.slice(i, i + 60)); await snap('tier-' + k.toLowerCase(), [{ loc: p.getByText('Work Order Tier').first(), text: F['tier' + k] }], `${S[k].name}: ${F['tier' + k]}`); }
F.version = await p.locator('meta[name=app-version]').getAttribute('content').catch(() => null); F.at = new Date().toISOString();
fs.writeFileSync(u.dirOf() + 'facts.json', JSON.stringify(F, null, 1)); console.log(JSON.stringify(F, null, 1)); process.exit(0);
