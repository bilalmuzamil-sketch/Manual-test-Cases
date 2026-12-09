// p17_cbt.mjs — 9 Dec 2026 (Rule 104 before any negative claim): does "Change Bill To" in the Credit Hold banner open the Bill To list? 3 attempts on a
// settled page (S7-13 work order; S7-15 part sale Finance tab), real mouse click on the button, the list polled every 200 ms for 4 s, pictures at 0.3/1/3 s.
// Positive control: a plain click on the Bill To field opens the list. Output p17/out.json + pictures.
import { ui } from './btui.mjs'; import { BT } from './lock5.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed07.json')); const u = await ui(); const p = u.p; const o = {}; fs.mkdirSync('p17', { recursive: true });
for (const [k, path] of [['S7-13', `/workorders/${S['S7-13'].id}`], ['S7-15', `/parts/part-sale/${S['S7-15'].id}/finance`]]) { o[k] = [];
  for (let at = 1; at <= 3; at++) { await u.openJob(path); await p.waitForTimeout(4000); const btn = p.locator('button:visible', { hasText: 'Change Bill To' }).first(); const bb = await btn.boundingBox(); const t0 = Date.now(); await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); const seen = [];
    for (let i = 0; i < 20; i++) { const n = await p.locator('.q-menu:visible .q-item').count(); seen.push(n); if ([1, 5, 15].includes(i) && at === 1) await p.screenshot({ path: `p17/${k}-t${i}.png` }); await p.waitForTimeout(200); }
    o[k].push({ at, seen: seen.join(','), active: await p.evaluate(() => (document.activeElement?.closest('label')?.innerText || document.activeElement?.tagName || '').replace(/\s+/g, ' ').slice(0, 40)), ms: Date.now() - t0 }); }
  await p.keyboard.press('Escape'); await p.waitForTimeout(800); await p.mouse.move(5, 300); await BT(p).click(); await p.waitForTimeout(2000); o[k + '-control'] = { items: (await u.menuItems()).slice(0, 3) }; await p.screenshot({ path: `p17/${k}-control.png` }); await p.keyboard.press('Escape'); }
fs.writeFileSync('p17/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await u.close(); process.exit(0);
