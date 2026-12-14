// t01_tierwalk.mjs — 14 Dec 2026, Bill To PRD v33 S7-R3 (pricing tier follows the customer, never the Bill To): walk the Pricing → Tiers screens on qb1
// and print their labels (route + New Tier window), so the new test's steps use the build's own words. Pictures in ev/tierwalk/.
import { ui } from './btui.mjs';
const u = await ui(); const p = u.p || u.page; u.test('tierwalk');
for (const r of (process.env.ROUTES||'/administration/pricing').split(',')) { await u.s.go(r); await p.waitForTimeout(4000); const t = await p.locator('body').innerText(); console.log('TRY', r, '->', p.url(), t.includes('10mm') ? 'MISSING' : 'OK'); if (!t.includes('10mm')) break; }
console.log('URL', p.url()); const tabs = await p.locator('.q-tab').allInnerTexts(); console.log('TABS', tabs.map(t=>t.replace(/\s+/g,' '))); console.log((await p.locator('main, .q-page').first().innerText()).slice(0, 1500));
await u.snap('tiers'); const tt = p.locator('.q-tab').filter({hasText:/Tier/}); if (await tt.count()) { await tt.first().click(); await p.waitForTimeout(3000); console.log('--- tiers tab', p.url()); console.log((await p.locator('main, .q-page').first().innerText()).slice(0,1500)); await u.snap('tiers-tab'); }
const nb = p.getByRole('button', { name: /New Tier/i }); console.log('new tier btn', await nb.count());
if (await nb.count()) { await nb.first().click(); await p.waitForTimeout(2500); console.log('--- after New Tier', p.url()); console.log((await p.locator('.q-dialog:visible, main').last().innerText()).slice(0, 2000)); await u.snap('newtier'); }
await u.s.close?.(); process.exit(0);
