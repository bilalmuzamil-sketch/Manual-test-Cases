// Staging helpers for Rule 121 "before" values (Bill To not yet on staging; copied from build/credit-terms-bv/staging-before 9 Dec 2026). Shared Admin: the starting location is read and restored.
import { boot2 } from '/home/user/Manual-test-Cases/build/testing-tools/staging-boot2.mjs';
import fs from 'fs';
export const A = 'https://app.staging.shopview.com';
export async function start(OUT, route = '/customers') { fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync('logs', { recursive: true });
  const _l = console.log; console.log = (...a) => { _l(...a); fs.appendFileSync(`logs/${OUT}.log`, a.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' ') + '\n'); };
  const r = await boot2('admin', { route, workplaceId: 'b3c8c820-f815-4cf1-8938-10956c5ee71a', timezone: 'America/Edmonton' }); /* always Staging Heavy Duty - 9919 */ const page = r.page; page.setDefaultTimeout(15000); let k = 0;
  const T = s => (s || '').replace(/\s+/g, ' ').trim();
  const dump = async (name, whole) => { await page.waitForTimeout(1500); const n = String(++k).padStart(2, '0') + '-' + name; const d = page.locator('.q-dialog:visible');
    const t = (!whole && await d.count()) ? (await d.allInnerTexts()).join('\n----\n') : (await page.locator('main').innerText().catch(() => '')); fs.writeFileSync(`${OUT}/${n}.txt`, page.url() + '\n' + t); await page.screenshot({ path: `${OUT}/${n}.png` }); console.log('DUMP', n); return t; };
  const step = async (n, f) => { try { await ensureLoc(); return await f(); } catch (e) { console.log('FAIL', n, e.message.split('\n')[0].slice(0, 200)); await dump('FAIL-' + n).catch(() => {}); await page.keyboard.press('Escape').catch(() => {}); } };
  const go = async p => { await page.goto(A + p, { waitUntil: 'domcontentloaded' }); await page.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {}); await page.waitForTimeout(1500); };
  const dlg = () => page.locator('.q-dialog:visible').last();
  const mclick = async loc => { await loc.scrollIntoViewIfNeeded(); await page.waitForTimeout(300); const bb = await loc.boundingBox(); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); };
  const fld = (root, re) => root.locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: re }) }).first();
  const pick = async text => { const its = page.locator('.q-menu:visible .q-item'); const tx = (await its.allInnerTexts()).map(T); const i = tx.findIndex(x => x.replace(/^check\s*/, '') === text); if (i < 0) throw new Error('no option ' + text + ' in ' + JSON.stringify(tx.slice(0, 20))); await its.nth(i).click(); await page.waitForTimeout(600); };
  const okNotes = async () => { for (let i = 0; i < 2; i++) { const ok = page.locator('.q-dialog:visible button', { hasText: /^Ok$/ }).first(); if (await ok.count()) { await ok.click(); await page.waitForTimeout(1000); } } };
  const location = async () => T(await page.locator('header').innerText()).match(/(Staging [^|]*?- \d+|[A-Z][\w .&'-]+ - \d+)/)?.[0];
  const api = async (p, body) => { const u = 'https://api.staging.shopview.com' + p; const x = body === undefined ? await r.ctx.request.get(u) : await r.ctx.request.post(u, { data: body }); const t = await x.text(); let j = null; try { j = JSON.parse(t); } catch (_) {} return { status: x.status(), text: t, json: j }; };
  const ensureLoc = async () => { for (let i = 0; i < 3; i++) { const l = await location(); if (/Staging Heavy Duty - 9919/.test(l || '')) return l; console.log('LOCATION WRONG', l, '-> switching to Staging Heavy Duty - 9919');
      const x = await r.ctx.request.post('https://api.staging.shopview.com/api/iam/change-location', { data: { workplace_id: 'b3c8c820-f815-4cf1-8938-10956c5ee71a', workplace_timezone: 'America/Edmonton' } }); console.log('change-location', x.status());
      await page.evaluate(() => { try { const u = JSON.parse(localStorage.getItem('user') || 'null'); if (u?.data) { u.data.workplace_id = 'b3c8c820-f815-4cf1-8938-10956c5ee71a'; localStorage.setItem('user', JSON.stringify(u)); } localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); } catch (_) {} }).catch(() => {});
      /* 10 Dec 2026: the app also keeps the location in localStorage 'location'; and the header needs time after reload */
      await page.reload({ waitUntil: 'load' }); for (let w = 0; w < 10 && !/Staging Heavy Duty - 9919/.test(await location() || ''); w++) await page.waitForTimeout(1500); } throw new Error('location is not Staging Heavy Duty - 9919: ' + await location()); };
  return { ensureLoc, api, r, page, T, dump, step, go, dlg, mclick, fld, pick, okNotes, location };
}
