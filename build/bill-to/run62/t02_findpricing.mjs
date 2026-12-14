// t02_findpricing.mjs — 14 Dec 2026: find the Pricing (tiers) screen on qb1 by reading every link the app renders on the admin/parts pages.
import { ui } from './btui.mjs';
const u = await ui(); const p = u.p;
for (const r of ['/administration', '/parts', '/administration/settings']) { await u.s.go(r); await p.waitForTimeout(4000);
  const links = await p.locator('a[href]').evaluateAll(es => es.map(e => e.getAttribute('href') + ' | ' + e.innerText.replace(/\s+/g,' ').trim()).filter(x => /pric|tier|setting|categor/i.test(x)));
  console.log('PAGE', r, '->', p.url()); console.log([...new Set(links)].join('\n')); }
process.exit(0);
