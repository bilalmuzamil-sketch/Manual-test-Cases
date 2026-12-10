// p77_qbpage.mjs — 10 Dec 2026: which qb1 location is connected to QuickBooks — Settings → QuickBooks (/administration/QuickBooks) read at each location (WANT_LOC).
import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import fs from 'fs';
const u = await ui(); const { p } = u; const loc = process.env.WANT_LOC || 'Fort Worth Fleet Center'; fs.mkdirSync('ev/qb-link', { recursive: true });
await u.custPage(JSON.parse(fs.readFileSync('seedF.json'))['BT-D-46 Payer'].id); 
await u.s.go('/administration/QuickBooks'); await p.waitForTimeout(8000); const tag = loc.split(' ')[0].toLowerCase();
const hdr = norm(await p.locator('header').innerText().catch(() => '')).slice(-50); await p.screenshot({ path: `ev/qb-link/qb-page-${tag}.png` });
console.log(JSON.stringify({ loc, url: p.url(), header: hdr, text: norm(await p.locator('main').innerText().catch(() => '')).slice(0, 700) })); await u.close?.(); process.exit(0);
