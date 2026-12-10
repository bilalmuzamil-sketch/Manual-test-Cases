// 10 Dec 2026 — sv12289 (shares qb1's backend, database and Bill To code; the customer portal works here — Dipesh, Slack, 10 Dec).
// Read-only survey: build marker, avatar menu -> "Customer Portal", what the portal shows, and whether the portal tests' records
// (BT-S16-*, BT-S11-13, BT-S5-22/23) exist in the shared database. Nothing is created or changed.
import { start, A } from './lib.mjs'; import fs from 'fs';
const OUT = 'q32'; const K = await start(OUT, '/dashboard'); const { page, dump, step, go } = K; const T = s => (s || '').replace(/\s+/g, ' ').trim();
console.log('SITE', A);
await step('version', async () => { await go('/dashboard'); console.log('VERSION', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null)); console.log('HEADER', T(await page.locator('header').innerText()).slice(-80)); });
await step('records', async () => { for (const n of ['BT-S15-2', 'BT-S16-1', 'BT-S16-2', 'BT-S16-3', 'BT-S16-4', 'BT-S16-5', 'BT-S16-6', 'BT-S16-8', 'BT-S11-13', 'BT-S5-22', 'BT-S5-23']) {
  await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); await page.locator('main input:visible').first().fill(n); await page.waitForTimeout(3500); const rows = (await page.locator('main tbody tr').allInnerTexts()).map(x => T(x).split(' ').slice(0, 6).join(' ')).filter(Boolean); console.log('CUSTOMERS', n, rows.length, JSON.stringify(rows.slice(0, 6))); } });
let portal = null;
if (!process.env.SKIP_PORTAL) await step('avatar', async () => { await go('/dashboard'); await page.locator('header').getByText(/ - \d+|Center|Location/).last().click({ force: true }).catch(() => {}); await page.waitForTimeout(1500);
  const items = (await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T); console.log('AVATAR MENU', JSON.stringify(items.map(x => x.replace(/\S+@\S+/g, '<email>'))));
  const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/ }).first(); if (!(await it.count())) return;
  const [np] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), it.click()]); portal = np || page; await portal.waitForLoadState('load').catch(() => {}); await portal.waitForTimeout(7000);
  console.log('PORTAL', np ? 'new tab' : 'same tab', portal.url().split('?')[0], T(await portal.locator('nav, aside').first().innerText().catch(() => '')).slice(0, 400)); await portal.screenshot({ path: OUT + '/portal-landing.png' }); });
console.log('VERSION END', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null)); await K.r.browser.close(); process.exit(0);
