// p110_cr_fin.mjs — 10 Dec 2026, 296757: work order S12289-20071's Finance tab scrolled to its credit line (the $40.00 part-2 credit issued 10 Dec 05:18 UTC). Picture appended to ev/296757.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, snap, norm } = u; u.resume('296757');
await u.openJob(`/workorders/${S['S10-8b'].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
const t = norm(await p.locator('main').innerText()); console.log(JSON.stringify({ around: (t.match(/.{0,160}(Credit|credit|\(\$40\.00\)|-\$40\.00).{0,120}/g) || []).slice(0, 4) }));
const c = p.locator('main').getByText(/Credit|\$40\.00/).last(); if (await c.count()) await c.scrollIntoViewIfNeeded(); await p.waitForTimeout(800);
await snap('finance-credit', [{ loc: c.locator('xpath=ancestor::*[contains(@class,"row") or self::tr][1]'), text: 'The $40.00 credit for part 2' }], 'Step 3: work order S12289-20071 Finance tab - the $40.00 credit');
process.exit(0);
