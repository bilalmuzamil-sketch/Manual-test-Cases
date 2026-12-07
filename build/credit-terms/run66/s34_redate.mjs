// s34_redate.mjs — 7 Dec 2026: where is "change an invoice's date" on Staging? Invoiced work order (333925's S2-43402) Finance tab: inputs, buttons, every ⋮ menu item
// (opened and closed, nothing chosen), and the invoice's own record (dates, term). Read-only.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./s34/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const m = MV(s); const B = JSON.parse(fs.readFileSync(new URL('./s15/out.json', import.meta.url), 'utf8')); const o = {};
try { const wo = B['925'].inv.wo.woId; await p.goto(`https://${s.HOST}/workorders/${wo}/finance`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); for (let i = 0; i < 2; i++) await p.keyboard.press('Escape');
  o.inputs = await p.evaluate(() => [...document.querySelectorAll('input')].filter((e) => e.offsetParent).map((e) => [e.getAttribute('aria-label'), e.value, e.disabled]));
  o.btns = (await p.locator('main button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean); o.pic1 = await s.shot('finance-invoiced');
  const menus = p.locator('main button:visible').filter({ hasText: /more_vert|settings/ }); o.menus = [];
  for (let i = 0; i < await menus.count(); i++) { await menus.nth(i).click().catch(() => {}); await p.waitForTimeout(1500); o.menus.push((await p.locator('.q-menu:visible').allInnerTexts().catch(() => [])).join(' | ').replace(/\s+/g, ' ')); await s.shot('menu-' + i); await p.keyboard.press('Escape'); await p.waitForTimeout(500); }
  const lines = await m.call('/api/work-orders/view/' + wo, null, 'GET'); const w = lines.j?.data?.work_order || lines.j?.data || {}; o.woKeys = Object.keys(w).filter((k) => /inv|date|term|due/i.test(k)).map((k) => [k, w[k]]);
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
