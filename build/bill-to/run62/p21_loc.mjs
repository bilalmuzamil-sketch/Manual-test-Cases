// p21_loc.mjs — 10 Dec 2026, Bill To run 62: after a container restart the qb1 session came back on "South Dallas Service Center". Switch the app back to
// "Fort Worth Fleet Center" with the location menu at the top right (the way a user does), read it back, picture. Output p21/.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p } = u; fs.mkdirSync('p21', { recursive: true }); const o = {};
await u.s.go('/workorders'); await p.waitForTimeout(3000); const chip = p.locator('header').getByText(/South Dallas|Fort Worth/).first(); o.before = (await chip.innerText().catch(() => '')).trim();
if (!/Fort Worth/.test(o.before)) { await chip.click(); await p.waitForTimeout(1500); o.menu = (await p.locator('.q-menu:visible').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300); await p.screenshot({ path: 'p21/1-menu.png' });
  await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Change Location' }).first().click(); await p.waitForTimeout(1500); await p.locator('.q-menu:visible').last().getByText(/^\s*Fort Worth/).first().click(); await p.waitForTimeout(6000); }
await u.s.go('/workorders'); await p.waitForTimeout(3000); o.after = (await p.locator('header').getByText(/South Dallas|Fort Worth/).first().innerText().catch(() => '')).trim(); await p.screenshot({ path: 'p21/2-after.png' });
fs.writeFileSync('p21/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await u.close?.(); process.exit(0);
