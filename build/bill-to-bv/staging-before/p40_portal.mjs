// 10 Dec 2026 — READ ONLY: how a customer's contact gets into the customer portal on staging (portal tests C10000832…).
// 1) a contact's edit window (portal option), closed WITHOUT saving; 2) the avatar menu; 3) the portal a click opens, and its sign-in page.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p40'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const OUTR = {}; const save = () => fs.writeFileSync('records-p40.json', JSON.stringify(OUTR, null, 1));
console.log('LOCATION', await K.ensureLoc());
const net = []; page.context().on('request', q => { if (/portal|sso-login|api\/token/i.test(q.url())) net.push(q.method() + ' ' + q.url().split('?')[0]); });
await step('contact', async () => { await page.goto('https://app.staging.shopview.com/customers/5a442c9d-84c6-4db5-b153-0b1e1d0e89b2/contacts'); await page.waitForTimeout(5000);
  const row = page.locator('main tbody tr').first(); const btns = row.locator('button'); console.log('ROW', T(await row.innerText()));
  await btns.first().click(); await page.waitForTimeout(3000); const d = page.locator('.q-dialog:visible'); OUTR.contactDialog = T(await d.innerText().catch(() => ''));
  OUTR.portalBox = await d.locator('[data-test-id="input_checkbox_has_portal_access"]').getAttribute('aria-checked').catch(() => null); console.log('DIALOG', OUTR.contactDialog.slice(0, 600), 'PORTAL', OUTR.portalBox);
  await dump('contact-dialog'); await page.keyboard.press('Escape'); await page.waitForTimeout(1500); if (await d.count()) { const c = d.getByText(/^\s*(Cancel|close)\s*$/).first(); if (await c.count()) await c.click(); } save(); });
await step('avatar', async () => { await page.goto('https://app.staging.shopview.com/dashboard'); await page.waitForTimeout(5000);
  const av = page.locator('header .q-avatar, header img').last(); await av.click(); await page.waitForTimeout(2000); const m = page.locator('.q-menu:visible').last(); OUTR.avatarMenu = T(await m.innerText().catch(() => '')); console.log('MENU', OUTR.avatarMenu); await dump('avatar-menu');
  const item = m.getByText(/Portal/i).first(); if (await item.count()) { const [pop] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), item.click()]); await page.waitForTimeout(8000);
    const p2 = pop || page; await p2.waitForTimeout(4000); OUTR.portalOpened = { url: p2.url().split('?')[0], text: T(await p2.locator('body').innerText().catch(() => '')).slice(0, 1500) }; console.log('PORTAL', JSON.stringify(OUTR.portalOpened).slice(0, 800)); await p2.screenshot({ path: OUT + '/portal-opened.png' }).catch(() => {});
    const origin = new URL(p2.url()).origin; if (!/app\.staging\.shopview\.com/.test(origin)) { const b = await r.browser.newContext({ ignoreHTTPSErrors: true, proxy: undefined }).catch(() => null); const p3 = b ? await b.newPage() : null;
      if (p3) { await p3.goto(origin + '/login').catch(e => console.log('LOGINPAGE ERR', e.message)); await p3.waitForTimeout(5000); OUTR.portalLogin = { url: p3.url(), text: T(await p3.locator('body').innerText().catch(() => '')).slice(0, 1500) }; console.log('LOGIN', JSON.stringify(OUTR.portalLogin)); await p3.screenshot({ path: OUT + '/portal-login.png' }).catch(() => {}); } } } save(); });
OUTR.net = net.slice(0, 30); save(); console.log('NET', JSON.stringify(net.slice(0, 15)));
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
