// p24_custom.mjs — 10 Dec 2026, Bill To section 8: what does Edit Location > Remit To "Custom Address" ask for? MODE=look: pick it, record the new fields,
// picture, close WITHOUT saving. MODE=save: fill them with the ZZAUTOTEST remit address below, Save & Close, and read the location back (API).
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import fs from 'fs';
const MODE = process.env.MODE || 'look'; const NAME = process.env.LOCNAME || 'Fort Worth Fleet Center';
const A = { 'Company Name': 'ZZ Remit Fort Worth', Name: 'ZZ Remit Fort Worth', 'Address 1': '77 Remit Road', 'Address 2': 'Suite R7', City: 'Calgary', 'ZIP/Postal Code': 'T2P 7R7', 'ZIP/Postal code': 'T2P 7R7', Telephone: '4035550777', Phone: '4035550777', Email: 'zz.remit@example.com' };
const u = await ui(); const { p } = u; fs.mkdirSync('p24', { recursive: true }); const o = { mode: MODE };
await u.s.go('/administration/locations'); await p.waitForTimeout(4000);
await p.locator('main tr').filter({ hasText: NAME }).first().locator('i, button').filter({ hasText: /^edit_note$/ }).first().click(); await p.waitForTimeout(3000);
const d = p.locator('.q-dialog:visible').last(); const before = await d.locator('.q-field__label').allInnerTexts();
const f = d.locator('.q-field').filter({ hasText: 'Remit To' }).first(); await f.click(); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Custom Address' }).first().click(); await p.waitForTimeout(2000);
const after = await d.locator('.q-field__label').allInnerTexts(); o.newLabels = after.filter((x) => !before.includes(x)); o.allLabels = after; await d.locator('.q-field').filter({ hasText: 'Remit To' }).first().scrollIntoViewIfNeeded(); await p.screenshot({ path: `p24/1-${MODE}.png` });
if (MODE === 'save') { const scope = d; const fields = scope.locator('.q-field'); const n = await fields.count(); o.filled = {};
  // the remit fields come after the Remit To field; fill each text field below it whose label we know
  let past = false; for (let i = 0; i < n; i++) { const fl = fields.nth(i); const lab = (await fl.locator('.q-field__label').innerText().catch(() => '')).trim(); if (/^Company Name/.test(lab)) past = true; if (!past) continue;
    if (A[lab] !== undefined) { const inp = fl.locator('input').first(); if (await inp.count()) { await inp.fill(A[lab]); o.filled[lab] = A[lab]; } }
    if (/^State\/Province/.test(lab) && !o.prov) { await fl.click(); await p.waitForTimeout(1000); const inp = fl.locator('input').first(); if (await inp.count()) { await inp.fill('Alberta').catch(() => {}); await p.waitForTimeout(1200); } const it = p.locator('.q-menu:visible .q-item').filter({ hasText: 'Alberta' }).first(); if (await it.count()) { await it.click(); o.prov = 'Alberta'; } else { o.provOpts = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).slice(0, 15); await p.keyboard.press('Escape'); } await p.waitForTimeout(500); }
  }
  await p.screenshot({ path: 'p24/2-filled.png' }); await d.getByRole('button', { name: /Save/ }).last().click(); await p.waitForTimeout(3000); o.toasts = await p.locator('.q-notification:visible').allInnerTexts().catch(() => []); await p.screenshot({ path: 'p24/3-saved.png' });
  const a = await session(); const w = ((await a.call('/api/workplaces')).j?.data?.collection || []).find((x) => x.name === NAME); o.readBack = { remit_to: w?.remit_to, remit_to_type: w?.remit_to_type, remitToAddress: w?.remitToAddress };
} else await p.keyboard.press('Escape');
fs.writeFileSync(`p24/out-${MODE}.json`, JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await u.close?.(); process.exit(0);
