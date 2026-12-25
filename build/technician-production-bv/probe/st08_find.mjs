// STAGING, read only: can old staging data make the seven hold candidates and the two "other organization" tests possible?
import { start } from '../../bill-to-bv/staging-before/lib.mjs'; import fs from 'fs';
const W = '/tmp/claude-0/s/251706331645/scratchpad/techprod/before'; const r = await start('st08', '/workorders'), page = r.page; const urls = new Set();
page.on('response', x => { const u = x.url(); if (/api\.staging/.test(u) && /order|rate|organi|workplace/i.test(u)) urls.add(x.status() + ' ' + x.request().method() + ' ' + u.replace(/https:..[^/]*/, '').slice(0, 330)); });
const T = s => (s || '').replace(/[\w.+-]+@[\w.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
await page.reload(); await page.waitForTimeout(5000);
await page.locator('[data-test-id=profile_menu_button]').first().click(); await page.waitForTimeout(900); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(3500);
const side = T(await page.locator('body').innerText()).slice(0, 900); console.log('SETTINGS', side);
await page.getByText(/^Labor Rates?$/i).filter({ visible: true }).first().click().catch(e => console.log('no labor rates item')); await page.waitForTimeout(3500); console.log('RATES', T(await page.locator('main').innerText()).slice(0, 700));
console.log([...urls].join('\n')); process.exit(0);
