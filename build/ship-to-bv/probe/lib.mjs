// Walk helpers for the Ship To build verification on QA site sv13430 (build v26.50.3-2d2209a, main CSS viewport from boot()).
// Evidence (text + pictures) goes to a PRIVATE folder: screens list other customers. OUT=<private dir>
import { boot } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import { boot2 } from '/home/user/Manual-test-Cases/build/testing-tools/staging-boot2.mjs'; import fs from 'fs';
export const BR = process.env.BR || 'sv13430', ST = BR === 'staging', A = ST ? 'https://app.staging.shopview.com' : `https://${BR}.qa.shopview.com`, API = ST ? 'https://api.staging.shopview.com' : `https://${BR}api.qa.shopview.com`, TAG = 'Test-SV-13430';
export const T = s => (s || '').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
export async function start(NAME, route = '/customers') {
  const OUT = `${process.env.OUT}/${NAME}`; fs.mkdirSync(OUT, { recursive: true });
  const r = ST ? await boot2('admin', { route }) : await boot(BR, route, 'admin'), page = r.page; page.setDefaultTimeout(9000); let k = 0;
  const log = (...a) => { const s = a.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' '); console.log(s); fs.appendFileSync(`${OUT}/log.txt`, s + '\n'); };
  page.on('request', q => { if (!/^(GET|OPTIONS)$/.test(q.method()) && /\/api\//.test(q.url()) && !/sentry|quick-login|log/i.test(q.url())) fs.appendFileSync(`${OUT}/writes.txt`, q.method() + ' ' + q.url().replace(/https:\/\/[^/]+/, '') + ' ' + (q.postData() || '').slice(0, 3000) + '\n'); });
  const popups = () => page.locator('.q-dialog:visible, .q-menu:visible, .q-tooltip:visible, .q-notification:visible');
  const pop = async (n = 1500) => T((await popups().allInnerTexts()).join(' || ')).slice(0, n);
  const vals = async sc => page.locator(`${sc} input:visible, ${sc} textarea:visible`).evaluateAll(es => es.map(e => [e.closest('.q-field')?.querySelector('.q-field__label')?.textContent || e.getAttribute('aria-label') || e.placeholder, e.value, e.disabled || e.readOnly ? 'RO' : '']));
  const dump = async name => { await page.waitForTimeout(700); const n = String(++k).padStart(2, '0') + '-' + name; const body = await page.locator('body').innerText();
    const v = JSON.stringify(await vals('body').catch(() => [])); fs.writeFileSync(`${OUT}/${n}.txt`, page.url() + '\nPOPUPS\n' + (await popups().allInnerTexts()).join('\n---\n') + '\nBODY\n' + body + '\nVALUES ' + v); await page.screenshot({ path: `${OUT}/${n}.png` }); return T(body); };
  const step = async (n, f) => { try { await f(); } catch (e) { log('FAIL', n, e.message.split('\n')[0].slice(0, 200)); await dump('FAIL-' + n).catch(() => {}); } };
  const go = async (p, ms = 1800) => { await page.goto(A + p, { waitUntil: 'domcontentloaded' }); await page.waitForLoadState('networkidle', { timeout: 7000 }).catch(() => {}); await page.waitForTimeout(ms); };
  const dlg = () => page.locator('.q-dialog:visible').last();
  const fld = (sc, label) => sc.locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: label }) }).first();
  // api(): a request as the signed-in user, for making OUR OWN test records; answer {s: status, d: data}
  const api = (method, path, body) => page.evaluate(async ([m, u, b]) => { const x = await fetch(u, { method: m, credentials: 'include', headers: { Accept: 'application/json', ...(b ? { 'Content-Type': 'application/json' } : {}) }, body: b ? JSON.stringify(b) : undefined }); const t = await x.text(); let d; try { d = JSON.parse(t); } catch { d = t.slice(0, 300); } return { s: x.status, d: d && d.data !== undefined ? d.data : d }; }, [method, `${API}/api/${path}`, body]);
  // This sign-in only (the choice is kept per sign-in): hold the session on LOC through the user menu, as another session shares the login.
  const LOC = process.env.LOC || (ST ? 'Staging Heavy Duty - 9919' : 'South Dallas Service Center'), head = async () => (await page.locator('header, .q-header').first().innerText()).replace(/\s+/g, ' ');
  if (LOC === 'ANY') { log('LOCATION left as it is', (await head()).slice(-45)); return { r, page, dump, step, go, dlg, pop, vals, fld, log, done: async () => { await r.browser.close(); process.exit(0); }, OUT, api }; } // ANY = never switch: another session shares this sign-in
  if (!(await head()).includes(LOC.slice(0, 24))) { await page.reload(); await page.waitForTimeout(5000); /* the list of locations is complete only after a fresh load */ if (ST) { const b = await page.locator('header .q-avatar:visible, .q-header .q-avatar:visible').last().boundingBox(); await page.mouse.click(b.x + b.width / 2, b.y + b.height / 2); } else await page.locator('header, .q-header').getByText('AS', { exact: true }).first().click(); await page.waitForTimeout(900);
    const chipL = page.locator('.q-menu:visible .location-change .q-chip').first() /* the wrapper's middle is empty: click the name itself */, OP = page.locator('[data-test-id^=option_item_]:visible'), it = OP.filter({ hasText: LOC.slice(0, 24) }).last();
    await page.waitForTimeout(1500); for (let i = 0; i < 3 && !(await OP.count()); i++) { if (!(await chipL.count())) { await page.keyboard.press('Escape'); await page.waitForTimeout(1500); await page.locator('header, .q-header').getByText('AS', { exact: true }).first().click().catch(() => {}); await page.waitForTimeout(2500); /* the menu closed again while the page was still loading */ } await chipL.click({ force: true, timeout: 5000 }).catch(() => {}); await OP.first().waitFor({ timeout: 6000 }).catch(() => {}); } // the first click can come before the list is there, and a second click closes a list that opens slowly
    if (await OP.count()) { const bx = await page.locator('.q-menu:visible').last().boundingBox(); await page.mouse.move(bx.x + bx.width / 2, bx.y + bx.height / 2); /* the first drawn row can lie outside the visible part */ for (let i = 0; i < 160 && !(await it.count()); i++) { await page.mouse.wheel(0, i < 70 ? 250 : -250); await page.waitForTimeout(180); } } // a long list draws only what is in view
    if (!(await it.count())) { await page.screenshot({ path: `${OUT}/loc-menu.png` }); log('LIST', await OP.count(), (await OP.allInnerTexts()).map(T).slice(-8)); } await it.click(); await page.waitForTimeout(5000); await page.keyboard.press('Escape'); }
  const HD = await head(); log('LOCATION', HD.includes(LOC.slice(0, 24)) ? LOC : 'WRONG: ' + HD.slice(-60)); if (!HD.includes(LOC.slice(0, 24))) { await page.screenshot({ path: `${OUT}/loc.png` }); await r.browser.close(); process.exit(3); }
  const done = async () => { await r.browser.close(); process.exit(0); };
  return { r, page, dump, step, go, dlg, pop, vals, fld, log, done, OUT, api };
}
