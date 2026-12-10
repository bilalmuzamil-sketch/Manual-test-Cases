// p26_loc.mjs — 10 Dec 2026, Bill To run 62: the menu switch to "South Dallas Service Center" silently fails (296739 b-sd, 3 tries). Open the location
// chip at the top right, record the menu's items and its HTML shape, click South Dallas, read the header back. Pictures p26/. TARGET overrides.
import { ui } from './btui.mjs'; import fs from 'fs';
const T = process.env.TARGET || 'South Dallas Service Center';
const u = await ui(); const { p } = u; fs.mkdirSync('p26', { recursive: true }); const o = {};
await u.s.go('/workorders'); await p.waitForTimeout(4000); const chip = p.locator('header').getByText(/South Dallas|Fort Worth/).first(); o.before = (await chip.innerText().catch(() => '')).trim();
await chip.click(); await p.waitForTimeout(2000); await p.screenshot({ path: 'p26/1-menu.png' });
o.menus = await p.locator('.q-menu:visible').evaluateAll((ms) => ms.map((m) => m.innerText.replace(/\s+/g, ' ').slice(0, 400)));
o.items = await p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Change Location' }).first().click(); await p.waitForTimeout(2500); await p.screenshot({ path: 'p26/1b-change.png' });
o.afterChange = { menus: await p.locator('.q-menu:visible').evaluateAll((ms) => ms.map((m) => m.innerText.replace(/\s+/g, ' ').slice(0, 400))), dialogs: (await p.locator('.q-dialog:visible').allInnerTexts()).map((t) => t.replace(/\s+/g, ' ').slice(0, 400)) };
const hit = p.locator('.q-menu:visible, .q-dialog:visible').last().getByText(T); o.hits = await hit.count();
if (o.hits) { await hit.first().click(); await p.waitForTimeout(2500); await p.screenshot({ path: 'p26/2-after-click.png' }); await p.locator('.q-dialog:visible button').filter({ hasText: /^\\s*(Save|Confirm|Change|Switch|OK)\\s*$/i }).first().click().catch(() => {}); await p.waitForTimeout(4000); o.dialog = (await p.locator('.q-dialog:visible').allInnerTexts()).map((t) => t.replace(/\s+/g, ' ').slice(0, 300));
  o.menusAfter = await p.locator('.q-menu:visible').evaluateAll((ms) => ms.map((m) => m.innerText.replace(/\s+/g, ' ').slice(0, 300))); }
await p.waitForTimeout(5000); await u.s.go('/workorders'); await p.waitForTimeout(4000); o.after = (await p.locator('header').getByText(/South Dallas|Fort Worth/).first().innerText().catch(() => '')).trim(); await p.screenshot({ path: 'p26/3-after.png' });
fs.writeFileSync('p26/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await u.close?.(); process.exit(0);
