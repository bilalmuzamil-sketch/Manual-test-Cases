// p23_remitopts.mjs — 10 Dec 2026, Bill To section 8: which choices does Settings > Locations > Edit Location > "Remit To" offer, and what does each need?
// Read-only: opens Fort Worth Fleet Center's Edit Location, opens the Remit To list, records the options, closes without saving. Output p23/.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p } = u; fs.mkdirSync('p23', { recursive: true }); const o = {};
await u.s.go('/administration/locations'); await p.waitForTimeout(4000);
const row = p.locator('main tr').filter({ hasText: 'Fort Worth Fleet Center' }).first(); await row.locator('i, button').filter({ hasText: /^edit_note$/ }).first().click(); await p.waitForTimeout(3000);
const d = p.locator('.q-dialog:visible').last(); const f = d.locator('.q-field').filter({ hasText: 'Remit To' }).first(); await f.scrollIntoViewIfNeeded(); await p.screenshot({ path: 'p23/1-edit.png' });
await f.click(); await p.waitForTimeout(1500); o.options = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()); await p.screenshot({ path: 'p23/2-options.png' });
await p.keyboard.press('Escape'); await p.waitForTimeout(800); o.inputs = await d.locator('input').evaluateAll((els) => els.map((e) => [e.getAttribute('aria-label') || e.name || e.placeholder, e.value]).filter((x) => x[1]));
await p.keyboard.press('Escape'); fs.writeFileSync('p23/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await u.close?.(); process.exit(0);
