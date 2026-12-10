// p27_menus.mjs — 10 Dec 2026, Bill To run 62 section 3 leftovers: find on screen where Split (work order + part sale), Reopen (paid work order), history
// mode (an earlier version of a work order) and "create a work order from a due maintenance service" live. Read-only: opens each page, records every
// button / icon / tab text, opens each three-dots menu and records its items, then closes it (Escape). Pictures + out.json in p27/.
import { ui } from './btui.mjs'; import fs from 'fs';
const s3 = JSON.parse(fs.readFileSync('seed03.json')); const s5 = JSON.parse(fs.readFileSync('seed05.json'));
const u = await ui(); const { p } = u; fs.mkdirSync('p27', { recursive: true }); const o = {}; let k = 0;
const shot = async (t) => { k++; await p.screenshot({ path: `p27/${k}-${t}.png` }); };
const buttons = async () => p.locator('main button:visible, main .q-btn:visible, main [role=tab]:visible, main .q-tab:visible').evaluateAll((es) => es.map((e) => (e.innerText || e.getAttribute('aria-label') || e.title || '').replace(/\s+/g, ' ').trim()).filter(Boolean));
const menus = async (tag) => { const res = []; const dots = p.locator('main i:visible, main .q-icon:visible').filter({ hasText: /^(more_vert|more_horiz)$/ }); const n = Math.min(await dots.count(), 8);
  for (let i = 0; i < n; i++) { await dots.nth(i).click({ timeout: 4000 }).catch(() => {}); await p.waitForTimeout(1200); const items = await p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
    if (items.length) { res.push({ i, items }); await shot(`${tag}-menu${i}`); } await p.keyboard.press('Escape'); await p.waitForTimeout(600); } return res; };
async function page(tag, path, extra) { try { await u.openJob(path); await p.waitForTimeout(2000); await shot(tag); o[tag] = { url: p.url(), buttons: await buttons(), menus: await menus(tag) }; if (extra) await extra(tag); } catch (e) { o[tag] = { err: String(e).slice(0, 300) }; } fs.writeFileSync('p27/out.json', JSON.stringify(o, null, 1)); }
await page('wo-approved', `/workorders/${s5['S5-4'].id}`, async (t) => { // icons in the header (a clock / history icon?)
  o[t].icons = await p.locator('main i:visible').evaluateAll((es) => [...new Set(es.map((e) => e.innerText.trim()))]);
  const fin = p.locator('.q-tab', { hasText: 'Finance' }).first(); if (await fin.count()) { await fin.click(); await p.waitForTimeout(3000); o[t].financeButtons = await buttons(); o[t].financeMenus = await menus(t + '-fin'); } });
await page('wo-paid', `/workorders/${s5['S5-3'].id}`, async (t) => { o[t].icons = await p.locator('main i:visible').evaluateAll((es) => [...new Set(es.map((e) => e.innerText.trim()))]);
  const fin = p.locator('.q-tab', { hasText: 'Finance' }).first(); if (await fin.count()) { await fin.click(); await p.waitForTimeout(3000); o[t].financeButtons = await buttons(); o[t].financeMenus = await menus(t + '-fin'); } });
await page('ps', `/parts/part-sale/${s3['PS S3-2'].id}`, async (t) => { o[t].icons = await p.locator('main i:visible').evaluateAll((es) => [...new Set(es.map((e) => e.innerText.trim()))]); });
// asset page: the customer's Assets tab, first asset row, then its tabs (Maintenance?)
await page('asset', `/customers/${s3['BT-S3-1 Shop'].id}`, async (t) => { await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Assets/ }).first().click().catch(() => {}); await p.waitForTimeout(3000); await shot('assets-tab');
  await p.locator('main tbody tr:visible').first().click().catch(() => {}); await p.waitForTimeout(4000); o[t].assetUrl = p.url(); o[t].assetButtons = await buttons(); await shot('asset-page');
  const mt = p.locator('.q-tab, [role=tab]').filter({ hasText: /Maintenance/ }).first(); if (await mt.count()) { await mt.click(); await p.waitForTimeout(3000); o[t].maintButtons = await buttons(); o[t].maintText = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 1500); await shot('asset-maint'); } });
// Work Orders list: is there a "From maintenance" control?
await page('wolist', '/workorders', async (t) => { o[t].text = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 400); });
fs.writeFileSync('p27/out.json', JSON.stringify(o, null, 1)); console.log('done'); await u.close?.(); process.exit(0);
