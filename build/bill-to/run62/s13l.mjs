// s13l.mjs — 10 Dec 2026, Bill To run 62 section 13: picture of the OPEN Bill To list (step 3) for 296781 / 296782 / 296787 / 296788, which s13a
// read as text but did not photograph. The list's order does not depend on the current Bill To ("this customer" is always first). Nothing is picked
// (Escape). Uses u.test(item, true) so the earlier pictures are KEPT; files are named Screenshot-L1-list.png.
import { ui } from './btui.mjs'; import { BT } from './lock5.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed13.json')); const u = await ui(); const { p, openJob, menuItems } = u; const out = {};
for (const [item, k, ps] of [[296781, 'S13-1'], [296782, 'S13-2', true], [296787, 'S13-6'], [296788, 'S13-8']]) {
  u.test(item, true); await openJob(ps ? `/parts/part-sale/${S[k].id}/part-requests` : `/workorders/${S[k].id}`); await p.waitForTimeout(2000);
  await BT(p).click(); await p.waitForTimeout(3000); out[item] = (await menuItems()).slice(0, 4);
  const m = await p.locator('.q-menu:visible').last().boundingBox(); out[item + '-box'] = m && [m.x * 2, m.y * 2, m.width * 2, m.height * 2].map(Math.round);
  await p.screenshot({ path: `ev/${item}/Screenshot-L1-list.png` }); await p.keyboard.press('Escape'); await p.waitForTimeout(800); }
console.log(JSON.stringify(out)); process.exit(0);
