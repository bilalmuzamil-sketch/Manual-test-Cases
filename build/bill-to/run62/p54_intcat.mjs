// p54_intcat.mjs — 10 Dec 2026, Bill To section 15: an internal work order needs "an active Internal category" (409 invalid_category). Read the
// categories (GET /api/internal-work-orders/categories), open Settings → Internal Work Orders, record its text, buttons and the first window's fields. p54/.
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p54', { recursive: true }); const o = {}; let k = 0; const shot = async (t) => { k++; await p.screenshot({ path: `p54/${k}-${t}.png` }); };
const reqs = []; p.on('request', (r) => { if (/sv12289api/.test(r.url()) && /internal/.test(r.url())) reqs.push({ m: r.method(), url: r.url().replace(/https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 1500) }); });
o.api = JSON.stringify((await a.call('/api/internal-work-orders/categories')).j).slice(0, 1500);
await u.s.go('/administration/internal-work-orders'); await p.waitForTimeout(6000); o.url = p.url(); o.text = norm(await p.locator('main').innerText().catch(() => '')).slice(0, 2000);
o.buttons = await p.locator('main button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); await shot('page');
const add = p.locator('main button:visible').filter({ hasText: /Add|New|Create/i }).first(); if (await add.count()) { await add.click(); await p.waitForTimeout(3000); o.dialog = norm(await p.locator('.q-dialog:visible').last().innerText().catch(() => '')).slice(0, 1200);
  o.labels = await p.locator('.q-dialog:visible label').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())); await shot('dialog'); await p.keyboard.press('Escape'); }
o.reqs = reqs; fs.writeFileSync('p54/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); await u.close?.(); process.exit(0);
