// Shared bits for the Technician Production set-up walks.
import { start, T } from '../../ship-to-bv/probe/lib.mjs';
export { T };
export async function open(name, route) {
  const k = process.env.ASU ? await startAs(name, route) : await start(name, route), { page } = k; await page.setViewportSize({ width: 1700, height: 1000 });
  k.hdr = page.locator('header, .q-header'); k.shot = n => page.screenshot({ path: `${k.OUT}/${n}.png` });
  k.popt = async (n = 1500) => (await page.locator('.q-menu:visible, .q-dialog:visible, .q-notification:visible').allInnerTexts()).map(T).map(s => s.slice(0, n));
  k.fields = (sc = '.q-dialog:visible') => page.locator(`${sc} .q-field, ${sc} .q-checkbox, ${sc} .q-toggle, ${sc} .q-radio, ${sc} button`).evaluateAll(a => a.filter(x => x.offsetParent).map(x => (x.classList[0] || x.tagName) + ':' + ((x.querySelector('.q-field__label') || x).innerText || x.getAttribute('aria-label') || '').replace(/\s+/g, ' ').slice(0, 45) + (x.querySelector('input')?.value ? '=' + x.querySelector('input').value.slice(0, 30) : '') + (x.getAttribute('aria-checked') ? '=' + x.getAttribute('aria-checked') : '')).slice(0, 60));
  k.profile = async () => { await k.hdr.locator('[data-test-id=profile_menu_button]').click(); await page.waitForTimeout(900); };
  k.settings = async item => { await k.profile(); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(3000); if (item) { await page.getByText(item, { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(3500); } };
  k.report = async item => { await k.hdr.getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(1200); await page.getByText(item, { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(4500); };
  k.btns = (sc) => page.locator(`${sc} button, ${sc} a, ${sc} .q-icon`).evaluateAll(a => a.filter(x => x.offsetParent).map(x => (x.innerText || '').replace(/\s+/g, ' ').slice(0, 30) + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.getAttribute('data-test-id') || '')).slice(0, 40));
  return k;
}

// ASU=<one of our own users>: the same walk signed in as that user instead of the shop's administrator (31 Dec: the administrator reaches only 100 of the 176 locations). LOC picks the location from the profile menu.
async function startAs(name, route) {
  const { ctxGate, signIn } = await import('./staff_signin.mjs'), fs = (await import('fs')).default, { browser, ctx } = await ctxGate({ acceptDownloads: true, timezoneId: process.env.ZONE || 'America/Edmonton' }), page = await ctx.newPage(); page.setDefaultTimeout(9000);
  const OUT = `${process.env.OUT}/as-${name}`; fs.mkdirSync(OUT, { recursive: true }); const log = (...a) => console.log(...a.map(x => typeof x === 'string' ? x : JSON.stringify(x)));
  await signIn(page, process.env.ASU); await page.goto(`https://${process.env.BR}.qa.shopview.com${route}`); await page.waitForTimeout(3500); const head = async () => T(await page.locator('header, .q-header').first().innerText()), LOC = process.env.LOC;
  if (LOC && LOC !== 'ANY' && !(await head()).includes(LOC.slice(0, 24))) { await page.locator('[data-test-id=profile_menu_button]').first().click(); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .location-change .q-chip').first().click({ force: true }); await page.waitForTimeout(1500); await page.locator('[data-test-id^=option_item_]:visible').filter({ hasText: LOC.slice(0, 24) }).first().click(); await page.waitForTimeout(5000); await page.keyboard.press('Escape'); }
  log('SIGNED IN AS OUR OWN USER, at', (await head()).slice(-60));
  const step = async (n, f) => { try { await f(); } catch (e) { log('FAIL', n, T(e.message).slice(0, 200)); await page.screenshot({ path: `${OUT}/FAIL-${n}.png` }).catch(() => {}); } }, done = async () => { await browser.close(); process.exit(0); };
  return { page, step, log, done, OUT };
}
