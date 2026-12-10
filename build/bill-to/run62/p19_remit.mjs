// p19_remit.mjs — 9 Dec 2026, Bill To run 62 section 8 prep: where is a location's "Remit To" set on qb1? Read-only look at Settings > Locations
// (edit Fort Worth Fleet Center, then close without saving) and Settings > IBS Remit to Address Details. Pictures + texts in p19/.
import { ui } from './btui.mjs'; import fs from 'fs';
const O = new URL('./p19/', import.meta.url).pathname; fs.mkdirSync(O, { recursive: true }); const u = await ui(); const { p } = u; const o = {};
const txt = async (l) => (await l.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 1500);
try {
  await u.s.go('/administration/locations'); await p.waitForTimeout(5000); await p.screenshot({ path: O + '1-locations.png' }); o.list = await txt(p.locator('main'));
  const row = p.locator('main tr, main .q-item, main .q-card').filter({ hasText: 'Fort Worth Fleet Center' }).first();
  const ed = row.locator('i, button').filter({ hasText: /^(edit_note|edit|more_vert)$/ }).first(); o.editBtn = await ed.count();
  if (o.editBtn) { await ed.click(); await p.waitForTimeout(2500); const m = p.locator('.q-menu:visible .q-item'); if (await m.count()) { o.menu = await m.allInnerTexts(); await m.filter({ hasText: /Edit/ }).first().click().catch(() => {}); await p.waitForTimeout(2500); } }
  else { await row.click().catch(() => {}); await p.waitForTimeout(3000); }
  const d = p.locator('.q-dialog:visible').last(); o.dialog = await txt(d.count() ? d : p.locator('main'));
  o.labels = await p.locator('.q-dialog:visible label, main label').allInnerTexts().catch(() => []);
  await p.screenshot({ path: O + '2-edit.png', fullPage: true });
  for (let k = 0; k < 4; k++) { await p.mouse.wheel(0, 700); await p.waitForTimeout(600); await d.evaluate((e) => { const s = e.querySelector('.scroll, .q-card'); if (s) s.scrollTop += 700; }).catch(() => {}); await p.screenshot({ path: O + `2-edit-${k}.png` }); }
  await p.keyboard.press('Escape'); await p.waitForTimeout(1000);
  await u.s.go('/administration/remit-to-address'); await p.waitForTimeout(5000); await p.screenshot({ path: O + '3-remit.png', fullPage: true }); o.remit = await txt(p.locator('main'));
} catch (e) { o.ERR = String(e).slice(0, 300); await p.screenshot({ path: O + 'err.png' }); }
fs.writeFileSync(O + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await u.close?.(); process.exit(0);
