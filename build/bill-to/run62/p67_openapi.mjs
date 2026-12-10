// p67_openapi.mjs — 10 Dec 2026, API tests 296830–296837: on-screen evidence that the Public API ("Open API") is not switched on for the qb1 organization:
// Settings menu (Integrations lists QuickBooks / IBS, no "Open API"), /administration/open-api and /api-docs (both guarded by the "openapi" organization feature).
import { ui } from './btui.mjs'; import fs from 'fs'; const u = await ui(); const { p, norm } = u; fs.mkdirSync('p67', { recursive: true }); const o = {};
await u.s.go('/administration/settings'); await p.waitForTimeout(5000); o.menu = norm(await p.locator('aside, nav, .q-drawer').first().innerText().catch(() => '')).slice(0, 900); await p.screenshot({ path: 'p67/1-settings-menu.png' });
for (const [n, r] of [['2-open-api', '/administration/open-api'], ['3-api-docs', '/api-docs']]) { await u.s.go(r); await p.waitForTimeout(6000); o[r] = { url: p.url(), text: norm(await p.locator('body').innerText()).slice(0, 300) }; await p.screenshot({ path: `p67/${n}.png` }); }
fs.writeFileSync('p67/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2500)); process.exit(0);
