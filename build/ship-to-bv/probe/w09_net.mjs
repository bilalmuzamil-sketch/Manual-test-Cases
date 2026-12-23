// Record the requests of the New Work Order customer search (paths and counts only), and try a well-known customer as a positive control.
import { start, T } from './lib.mjs';
const { page, dump, step, dlg, fld, log, done } = await start('w09', '/workorders?tab=estimate');
page.on('response', async r => { const u = r.url(); if (/api/.test(u) && /customer|compan|search/i.test(u)) { let n = ''; try { const j = await r.json(); const a = Array.isArray(j) ? j : j.data || j.items || j; n = Array.isArray(a) ? a.length : Object.keys(a).slice(0, 8).join(','); } catch {} log('REQ', r.request().method(), r.status(), u.replace(/https:\/\/[^/]+/, '').slice(0, 200), n); } });
await step('s', async () => { await page.locator('main button:visible').filter({ hasText: /create work order/i }).first().click(); await page.waitForTimeout(1500); const f = fld(dlg(), /Customer/); await f.click(); await page.waitForTimeout(2500); log('EMPTY LIST', T((await page.locator('.q-menu:visible').allInnerTexts()).join('|')).slice(0, 200));
  for (const q of ['Abbey', 'Test-SV-13430 Shop A']) { await f.locator('input').fill(''); await page.keyboard.type(q, { delay: 60 }); await page.waitForTimeout(3500); log('Q', q, T((await page.locator('.q-menu:visible').allInnerTexts()).join('|')).slice(0, 200)); } await dump('x'); });
await done();
