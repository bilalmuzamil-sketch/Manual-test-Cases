// 10 Dec 2026 — qb1, OUR OWN records only ("Test-SV-12289 BV Fleet" / "TEST-SV-12289 BV UNIT"): enroll the unit in "ZZ BT Schedule",
// open the service row menu (read "Create work order"), create the work order from it, then on THAT new work order use "Convert to No Charge"
// and read the menu again ("Convert to Billable"). Nothing of anyone else's is touched.
import { start } from './lib.mjs';
const OUT = 'q29'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const dl = () => page.locator('.q-dialog:visible').last();
const pop = async () => T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 1500);
const items = async () => JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T));
const esc = async () => { for (let i = 0; i < 3; i++) { await page.keyboard.press('Escape').catch(() => {}); await page.waitForTimeout(400); } };
const ASSET = '/customers/vehicle/b94980d6-c31e-4a7a-864f-b839dd1cfd4d/work-orders?companyId=f54f1659-49e6-49c7-8b5d-dfccba4cc479';
const maint = async () => { await go(ASSET); await page.locator('main .q-tab', { hasText: /^\s*Maintenance/ }).first().click(); await page.waitForTimeout(3500); return T(await page.locator('main').last().innerText()); };
let woUrl = null;
if (0) await step('enroll', async () => { const t = await maint(); if (!/not on a maintenance schedule/.test(t)) { console.log('ALREADY ENROLLED', t.slice(-400)); return; }
  await page.locator('main button:visible').filter({ hasText: /Enroll in Schedule/i }).first().click(); await page.waitForTimeout(2500);
  await dl().locator('.q-field').filter({ hasText: /Schedule/ }).first().click(); await page.waitForTimeout(1200); console.log('SCHEDULES', await items());
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /ZZ BT Schedule/ }).first().click(); await page.waitForTimeout(1500); console.log('ENROLL FILLED', await pop()); await dump('enroll-filled');
  await dl().locator('button').filter({ hasText: /^\s*Enroll\s*$/ }).last().click(); await page.waitForTimeout(4000); console.log('AFTER ENROLL', await pop()); });
if (0) await step('create-wo', async () => { const t = await maint(); console.log('MAINT', t.slice(t.indexOf('Schedules'), t.indexOf('Schedules') + 500));
  const mv = page.locator('main button:visible').filter({ hasText: /^more_vert$/ }); await mv.last().click({ force: true }); await page.waitForTimeout(1000); const it = await items(); console.log('SERVICE MENU', it); await dump('service-menu');
  if (!/Create work order/.test(it)) { await esc(); return; }
  const [pg] = await Promise.all([page.context().waitForEvent('page', { timeout: 8000 }).catch(() => null), page.locator('.q-menu:visible .q-item').filter({ hasText: /Create work order/ }).first().click()]);
  await page.waitForTimeout(4000); console.log('AFTER CREATE', page.url(), pg ? 'NEW TAB ' + pg.url() : '', await pop()); await dump('after-create-work-order', true);
  if (await page.locator('.q-dialog:visible').count()) { const b = dl().locator('button').filter({ hasText: /^\s*(Create|Save|Confirm)/i }).last(); if (await b.count()) { await b.click(); await page.waitForTimeout(4000); console.log('AFTER CONFIRM', page.url(), await pop()); } }
  const t2 = await maint(); console.log('MAINT AFTER', t2.slice(t2.indexOf('Schedules'), t2.indexOf('Schedules') + 500)); const m = t2.match(/On (S\d+-\d+)/); console.log('LINKED WO', m ? m[1] : null); });
await step('no-charge', async () => { await maint(); await page.locator('main button:visible').filter({ hasText: /^more_vert$/ }).last().click({ force: true }); await page.waitForTimeout(1000); console.log('SERVICE MENU NOW', await items());
  const [pg] = await Promise.all([page.context().waitForEvent('page', { timeout: 8000 }).catch(() => null), page.locator('.q-menu:visible .q-item').filter({ hasText: /Open work order/ }).first().click()]); await page.waitForTimeout(5000);
  if (pg) { console.log('OPENED IN NEW TAB', pg.url()); } console.log('HEADER LOCATION', T(await page.locator('header').innerText()).slice(-60)); await page.locator('main .q-tab').first().waitFor({ timeout: 30000 }).catch(() => {}); await page.waitForTimeout(3000); woUrl = page.url(); console.log('MY WO', woUrl);
  console.log('CARD', T(await page.locator('main').innerText()).slice(0, 300));
  const mvs = page.locator('main button:visible, main i:visible').filter({ hasText: /^more_vert$/ }); const n = await mvs.count(); console.log('MORE N', n); let it = '[]';
  for (let i = 0; i < n; i++) { await mvs.nth(i).click({ force: true }); await page.waitForTimeout(1000); it = await items(); console.log('WO MENU', i, it); if (/Convert to No Charge/.test(it)) break; await esc(); }
  if (/Convert to No Charge/.test(it)) { await page.locator('.q-menu:visible .q-item').filter({ hasText: /Convert to No Charge/ }).first().click(); await page.waitForTimeout(2500); console.log('NO CHARGE WINDOW', await pop()); await dump('convert-no-charge-window');
    const fld = dl().locator('.q-field').first(); if (await fld.count()) { await fld.click(); await page.waitForTimeout(1200); console.log('NC OPTIONS', await items()); const o = page.locator('.q-menu:visible .q-item').first(); if (await o.count()) { await o.click(); await page.waitForTimeout(1000); } }
    const b = dl().locator('button').filter({ hasText: /Convert|Confirm|Save/i }).last(); console.log('NC BTN', await b.innerText().catch(() => '')); await b.click(); await page.waitForTimeout(4000); console.log('AFTER NC', await pop(), T(await page.locator('main').innerText()).slice(0, 300)); }
  else await esc();
  await page.reload(); await page.waitForTimeout(4500); const m2 = page.locator('main button:visible, main i:visible').filter({ hasText: /^more_vert$/ }); for (let i = 0; i < await m2.count(); i++) { await m2.nth(i).click({ force: true }); await page.waitForTimeout(1000); const x = await items(); console.log('WO MENU AFTER', i, x); if (/Convert to/.test(x)) break; await esc(); } await dump('wo-menu-after-no-charge'); await esc(); });
await r.browser?.close?.(); process.exit(0);
