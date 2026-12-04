// p2_menus.mjs — 4 Dec 2026, run 66: what each row's "⋯" menu holds (COD, Credit Hold, Net 20, Credit 5 = current default), the header "⋯" menu, and the
// New Credit Term form's fields; records the site's own data calls for credit terms (to seed later). Opens and closes only - nothing saved.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p2/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = { calls: [] };
p.on('request', (r) => { if (/credit/i.test(r.url()) && /api/.test(r.url())) o.calls.push(r.method() + ' ' + r.url().replace(/^https:\/\/[^/]+/, '').slice(0, 160)); });
await p.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
o.menus = {}; for (const nm of ['COD', 'Credit Hold', 'Net 20', 'Credit 5']) { await p.locator(`main button[aria-label="Actions for ${nm}"]`).first().click(); await p.waitForTimeout(1200);
  o.menus[nm] = (await p.locator('.q-menu').last().innerText()).split('\n').map((x) => x.trim()).filter(Boolean); o['pic' + nm.replace(/\s/g, '')] = await s.shot('menu-' + nm.replace(/\s/g, '')); await p.keyboard.press('Escape'); await p.waitForTimeout(800); o['closed' + nm.replace(/\s/g, '')] = await p.locator('.q-menu:visible').count(); }
await p.locator('main button[aria-label="More actions"]').first().click(); await p.waitForTimeout(1200); o.header = (await p.locator('.q-menu').last().innerText()).split('\n').map((x) => x.trim()).filter(Boolean); o.picHeader = await s.shot('menu-header'); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
await p.locator('main button[aria-label="New Credit Term"]').first().click(); await p.waitForTimeout(2000); const dlg = p.locator('.q-dialog').last();
o.form = (await dlg.innerText().catch(() => '')).split('\n').map((x) => x.trim()).filter(Boolean).slice(0, 40); o.inputs = await dlg.locator('input, textarea').evaluateAll((es) => es.map((e) => [e.type, e.getAttribute('aria-label'), e.placeholder, e.value]));
o.picForm = await s.shot('new-term-form'); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
