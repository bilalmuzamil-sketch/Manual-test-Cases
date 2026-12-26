// lib.mjs + flib.mjs + plib.mjs in one, for staging: the location list is opened with the mouse on its button and waited for (the shared copy clicks before the list is ready).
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
  if (!(await head()).includes(LOC.slice(0, 24))) { if (ST) { const b = await page.locator('header .q-avatar:visible, .q-header .q-avatar:visible').last().boundingBox(); await page.mouse.click(b.x + b.width / 2, b.y + b.height / 2); } else await page.locator('header, .q-header').getByText('AS', { exact: true }).first().click(); await page.waitForTimeout(900);
    await page.waitForTimeout(1500); for (let i = 0; i < 4 && !(await page.locator('.q-menu:visible').getByText(LOC.slice(0, 24)).count()); i++) { const c = await page.locator('.q-menu:visible .location-change .q-chip').first().boundingBox(); await page.mouse.click(c.x + c.width / 2, c.y + c.height / 2); await page.waitForTimeout(3000); } await page.screenshot({ path: `${OUT}/loc-menu.png` }); await page.locator('.q-menu:visible .q-item, .q-menu:visible [role=option]').filter({ hasText: LOC.slice(0, 24) }).last().click(); await page.waitForTimeout(5000); await page.keyboard.press('Escape'); }
  const HD = await head(); log('LOCATION', HD.includes(LOC.slice(0, 24)) ? LOC : 'WRONG: ' + HD.slice(-60)); if (!HD.includes(LOC.slice(0, 24))) { await page.screenshot({ path: `${OUT}/loc.png` }); await r.browser.close(); process.exit(3); }
  const done = async () => { await r.browser.close(); process.exit(0); };
  return { r, page, dump, step, go, dlg, pop, vals, fld, log, done, OUT, api };
}
const CO = null;
// Shared by the "save fails" runs: make the next save requests fail in MY browser only (nothing reaches the site), fill Add Address, list my customer's saved addresses.
export async function go2(name) { const k = await start(name, '/customers'), { page, dlg, fld, log, api } = k; const menu = () => page.locator('.q-menu:visible'); let fail = null;
  await page.route(/\/api\//, async r => { const q = r.request(); if (fail && fail.test(q.method() + ' ' + q.url())) { log('  made to fail:', q.method(), q.url().replace(/https:\/\/[^/]+/, '').replace(/[0-9a-f-]{36}/g, '<id>').slice(0, 90)); return r.fulfill({ status: 500, contentType: 'application/json', headers: { 'access-control-allow-origin': new URL(page.url()).origin, 'access-control-allow-credentials': 'true' }, body: JSON.stringify({ errors: [{ error: 'Internal Server Error' }] }) }); } return r.fallback(); });
  const saved = async () => ((await api('GET', `customers/${CO}/ship-to-addresses`)).d || []).map(a => a.name);
  const fill = async (nm, street) => { for (const [l, v] of [[/^Name/, nm], [/^Address 1/, street], [/^City/, 'Kelowna'], [/^ZIP/, 'V1Y 9T1']]) { await fld(dlg(), l).locator('input').first().fill(v); await page.waitForTimeout(200); } await page.keyboard.press('Tab'); await fld(dlg(), /^State/).locator('input').first().click(); await page.keyboard.type('British', { delay: 40 }); await page.waitForTimeout(700); await menu().getByText('British Columbia').first().click(); await page.waitForTimeout(400); };
  const save = async () => { await dlg().locator('button').filter({ hasText: /^Save$/i }).last().click(); }; const toast = async () => T((await page.locator('.q-notification:visible').allInnerTexts()).join(' | '));
  return { ...k, T, CO, menu, saved, fill, save, toast, failOn: x => { fail = x; } }; }

// Shared by the Phase 11 walks: open MY customer's Edit Customer, its Ship To list, type like a person, read the window.
export const IDS = g => JSON.parse(fs.readFileSync(process.env.OUT + '/w181-' + g + '/ids.json'));
export async function pk(name) { const k = await go2(name), { page, go, dlg, fld, vals, menu, T, log } = k;
  const openShip = async () => { await fld(dlg(), /^Ship To/).click(); await page.waitForTimeout(1200); };
  const edit = async c => { await go('/customers/' + c + '/work-orders', 2000); await page.locator('main i:visible').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2500); await openShip(); };
  const pencil = async n => { await menu().locator('.q-item').filter({ hasText: n }).locator('i, button').filter({ hasText: /^edit(_note)?$/ }).first().click(); await page.waitForTimeout(1800); };
  const put = async (l, v) => { const i = fld(dlg(), l).locator('input').first(); await i.click(); await i.press('Control+a'); await i.pressSequentially(v, { delay: 25 }); await page.waitForTimeout(350); };
  const state = async v => { await fld(dlg(), /^State/).locator('input').first().click(); await page.keyboard.type(v.slice(0, 7), { delay: 40 }); await page.waitForTimeout(700); await menu().getByText(v).first().click(); await page.waitForTimeout(400); };
  const win = async () => T(await dlg().innerText()); const tax = async () => ({ v: (await vals('.q-dialog')).filter(x => /^(Name|Address 1|State|ZIP|Taxes|Country)/.test(x[0] || '')).slice(-6).map(x => x.slice(0, 2).join('=')), hint: (await win()).match(/Used before.{0,70}/)?.[0] || 'no hint' });
  const save = async () => { await dlg().locator('button').filter({ hasText: /^Save$/i }).last().click(); await page.waitForTimeout(2500); };
  const shot = async n => page.screenshot({ path: `${process.env.OUT}/${name}/${n}.png` });
  return { ...k, edit, openShip, pencil, put, state, win, tax, save, shot, click: async t => { await dlg().getByText(t, { exact: true }).last().click(); await page.waitForTimeout(1800); } }; }
