// p48_partsearch.mjs — 10 Dec 2026, Bill To credit tests (296752/296757/296767/296770) need invoices with PART lines. Open part sale S3-9's
// Add Part window, type a word, and record every API GET the search makes (URL + first results: id, name, stock, bins). Closes with Escape. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p } = u; const o = { gets: [] };
p.on('response', async (r) => { const url = r.url(); if (!/sv12289api/.test(url) || r.request().method() !== 'GET' || !/part|inventor|catalog/i.test(url)) return;
  let j = null; try { j = await r.json(); } catch {} o.gets.push({ url: url.replace(/https:\/\/[^/]+/, '').slice(0, 220), sample: JSON.stringify(j).slice(0, 1500) }); });
await u.openJob(`/parts/part-sale/${S['S3-9'].id}/part-requests`); await p.waitForTimeout(2000);
await p.locator('main button').filter({ hasText: /Add Part/ }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last();
const inp = d.locator('label').filter({ hasText: /Part/ }).first().locator('input'); await inp.click().catch(() => {}); await inp.pressSequentially('filter', { delay: 80 }).catch(() => {}); await p.waitForTimeout(4000);
o.opts = await u.menuItems(); await p.keyboard.press('Escape'); await p.keyboard.press('Escape');
fs.writeFileSync('p48.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o.opts).slice(0, 800)); for (const g of o.gets) console.log(g.url, g.sample.slice(0, 600));
await u.close?.(); process.exit(0);
