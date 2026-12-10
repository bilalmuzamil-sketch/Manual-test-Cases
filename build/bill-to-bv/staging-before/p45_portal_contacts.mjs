// 10 Dec 2026 — READ ONLY: the portal (staff view) Contacts page, reached by its own menu; text, buttons and one row's action menu, nothing pressed beyond opening menus.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p45'; const K = await start(OUT); const { page, T, step, location, r } = K; const OUTR = {};
const mask = s => s.replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}/g, '<email>');
await step('contacts', async () => { await page.goto('https://app.staging.shopview.com/dashboard'); await page.waitForTimeout(5000);
  await page.locator('header .q-avatar, header img').last().click(); await page.waitForTimeout(2000);
  const [pop] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), page.locator('.q-menu:visible').last().getByText(/Customer Portal New/).first().click()]);
  const p2 = pop || page; await p2.waitForTimeout(9000); await p2.getByRole('link', { name: /^Contacts$/ }).first().click(); await p2.waitForTimeout(7000);
  const t = mask(T(await p2.locator('main, body').first().innerText())); OUTR.url = p2.url(); OUTR.text = t.slice(0, 3500); console.log('URL', p2.url()); console.log('TEXT', t.slice(0, 1500));
  OUTR.buttons = [...new Set((await p2.locator('main button:visible, main a:visible').allInnerTexts()).map(T).filter(Boolean))].slice(0, 60); console.log('BUTTONS', JSON.stringify(OUTR.buttons));
  await p2.screenshot({ path: OUT + '/portal-contacts.png' }); const s = p2.locator('main input:visible').first(); if (await s.count()) { await s.fill('Test-SV-12289'); await p2.waitForTimeout(4000); OUTR.search = mask(T(await p2.locator('main').first().innerText())).slice(0, 2000); console.log('SEARCH', OUTR.search.slice(0, 900)); await p2.screenshot({ path: OUT + '/portal-contacts-search.png' }); }
  fs.writeFileSync('records-p45.json', JSON.stringify(OUTR, null, 1)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
