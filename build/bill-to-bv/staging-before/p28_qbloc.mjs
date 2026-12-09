// Read only: staging locations (GET /api/workplaces) — find "QB Location": id, country, shop id; then (as QB Location) find work order SV01-41
// to match the CAN Staging invoice SV01-41 (11/3/26, $660.00, "Family Dental Care - Specialty"). Location is switched back to 9919 at the end.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p28'; const K = await start(OUT, '/workorders'); const { api, r, page, T, dump } = K; const R = {};
const ws = await api('/api/workplaces?page=1&perPage=200'); let list = ws.json?.data?.collection || []; for (let p = 2; p < 20 && list.length && (ws.json?.data?.collection || []).length; p++) { const w2 = await api('/api/workplaces?page=' + p + '&perPage=200'); const c = w2.json?.data?.collection || []; if (!c.length) break; list = list.concat(c); }
console.log('WORKPLACES', ws.status, Array.isArray(list) ? list.length : typeof list);
const qb = (Array.isArray(list) ? list : []).filter(w => /^QB Location$/i.test((w.name || '').trim())); R.qb = qb.map(w => ({ id: w.id, name: w.name, country: w.country_code, shop_id: w.shop_id || w.shopId, timezone: w.timezone }));
console.log('QB LOCATIONS', JSON.stringify(R.qb)); if (!qb.length) console.log('SAMPLE', JSON.stringify(list[0] || ws.text.slice(0, 400)).slice(0, 600));
if (qb[0]) { const x = await r.ctx.request.post('https://api.staging.shopview.com/api/iam/change-location', { data: { workplace_id: qb[0].id, workplace_timezone: qb[0].timezone || 'America/Edmonton' } }); console.log('SWITCH', x.status());
  await page.evaluate(id => { try { const u = JSON.parse(localStorage.getItem('user') || 'null'); if (u?.data) { u.data.workplace_id = id; localStorage.setItem('user', JSON.stringify(u)); } } catch (e) {} }, qb[0].id);
  await page.goto('https://app.staging.shopview.com/workorders', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); console.log('HEADER', T(await page.locator('header').innerText()).slice(-60));
  await page.locator('header input, header [placeholder*="Search"]').first().click().catch(() => {}); await page.keyboard.type('SV01-41'); await page.waitForTimeout(5000); await dump('search-SV01-41', true);
  const hit = page.getByText('SV01-41').first(); if (await hit.count()) { await hit.click(); await page.waitForTimeout(5000); await page.goto(page.url().replace(/\/(lines|parts|notes|stats).*$/, '/finance')); await page.waitForTimeout(6000); const t = T(await page.locator('main').last().innerText()); R.sv0141 = t.slice(0, 900); console.log('SV01-41 FINANCE', t.slice(0, 600)); await dump('sv01-41-finance', true); }
  await r.ctx.request.post('https://api.staging.shopview.com/api/iam/change-location', { data: { workplace_id: 'b3c8c820-f815-4cf1-8938-10956c5ee71a', workplace_timezone: 'America/Edmonton' } }); console.log('SWITCHED BACK'); }
fs.writeFileSync('records-p28.json', JSON.stringify(R, null, 1)); await r.browser?.close?.(); process.exit(0);
