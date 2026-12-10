// 10 Dec 2026 — sv12289: find Accounting Hub's setup by WALKING ShopHub: avatar menu -> "Settings" -> the settings menu -> anything
// named Accounting. Reads labels only; presses nothing that saves.
import { start, A } from './lib.mjs'; import fs from 'fs';
const K = await start('q43', '/dashboard'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
const av = page.locator('header *:visible').filter({ hasText: /^\s*AS\s*$/ }).last(); const bb = await av.boundingBox(); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.waitForTimeout(2500);
const menu = page.locator('.q-menu:visible').last(); console.log('AVATAR MENU', T(await menu.innerText().catch(() => '')).slice(0, 500));
const st = menu.getByText(/^\s*Settings\s*$/).first(); if (!(await st.count())) { console.log('NO SETTINGS ITEM'); process.exit(0); }
const b2 = await st.boundingBox(); await page.mouse.click(b2.x + b2.width / 2, b2.y + b2.height / 2); await page.waitForTimeout(6000);
console.log('SETTINGS URL', page.url().replace(A, '')); const links = await page.evaluate(() => [...document.querySelectorAll('a[href], .q-item, .q-tab')].filter(a => a.offsetParent).map(a => [(a.innerText || '').replace(/\s+/g, ' ').trim(), a.getAttribute('href') || ''])).then(x => x.filter(([t]) => t && t.length < 50));
console.log('SETTINGS ITEMS', JSON.stringify(links.map(([t, h]) => t + (h ? ' ' + h : '')).slice(30, 120)));
await page.locator('a[href="/administration/settings"]:visible').first().click(); await page.waitForTimeout(6000); const gs = T(await page.locator('main').innerText()); fs.writeFileSync('q43/general-settings.txt', gs); console.log('GENERAL SETTINGS ACCOUNTING LINES', JSON.stringify((gs.match(/.{0,120}(accounting|ledger|go live).{0,160}/gi) || []).slice(0, 6))); console.log('GENERAL SETTINGS TABS', JSON.stringify((await page.locator('main .q-tab:visible').allInnerTexts()).map(T)));
const acc = links.filter(([t]) => /accounting/i.test(t)); console.log('ACCOUNTING ITEMS', JSON.stringify(acc));
if (acc.length) { const [t, h] = acc[0]; if (h) await page.locator(`a[href="${h}"]:visible`).first().click(); else await page.getByText(t, { exact: true }).first().click(); await page.waitForTimeout(6000);
  const body = T(await page.locator('main').innerText()); fs.writeFileSync('q43/accounting-settings.txt', page.url().replace(A, '') + '\n' + body); await page.screenshot({ path: '/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/q43-accounting-settings.png', fullPage: true });
  console.log('ACCOUNTING PAGE', page.url().replace(A, ''), '|', body.slice(0, 900)); console.log('BUTTONS', JSON.stringify((await page.locator('main button:visible').allInnerTexts()).map(T).filter(Boolean).slice(0, 25))); }
await K.r.browser.close(); process.exit(0);
