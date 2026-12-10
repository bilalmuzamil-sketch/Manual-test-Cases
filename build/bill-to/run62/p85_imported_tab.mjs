// p85_imported_tab.mjs — 10 Dec 2026, 296857 (reworded to the route that exists): customer "BT-REG-6 Fleet" → Work Orders tab → Status filter → "Imported"
// (CustomerWorkOrderTab.vue: an exclusive status value) → the imported work order's row → its page with the imported invoice. Evidence ev/296857/ (keeps old pictures).
import { ui } from './btui.mjs'; import fs from 'fs'; const u = await ui(); const { p, norm, snap } = u; const o = {}; const S = JSON.parse(fs.readFileSync('seedreg.json', 'utf8'));
const id = Object.entries(S).find(([k]) => /REG-6 Fleet/.test(k))[1].id; u.test('296857r');
try { await u.custPage(id); await p.waitForTimeout(2500);
  await snap('wo-tab', [{ loc: p.locator('main').getByText(/^\s*Work Orders\s*$/).first(), text: 'Work Orders tab' }], 'Step 1 - customer BT-REG-6 Fleet, Work Orders tab');
  const st = p.locator('main').getByText(/^\s*Status\s*$/).first(); await st.click(); await p.waitForTimeout(1500); o.statusOpts = (await p.locator('.q-menu:visible').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300);
  await snap('status-menu', [{ loc: p.locator('.q-menu:visible').last().getByText(/^\s*Imported\s*$/).first(), text: '"Imported"' }], 'Step 2 - the Status filter');
  await p.locator('.q-menu:visible').last().getByText(/^\s*Imported\s*$/).first().click(); await p.waitForTimeout(800); await p.keyboard.press('Escape').catch(() => {}); await p.waitForTimeout(4000);
  o.heads = await p.locator('main thead th').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())); o.rows = await p.locator('main tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
  const row = p.locator('main tbody tr').filter({ hasText: 'ZZBT-REG6-0001' }).first();
  await snap('imported-list', [{ loc: row, text: 'Imported row ZZBT-REG6-0001' }, { loc: p.locator('main thead').first(), text: 'Columns: no Customer column' }], 'Step 3 - Status "Imported": the imported row');
  await row.click(); await p.waitForTimeout(6000); o.url = p.url(); o.page = norm(await p.locator('main').innerText()).slice(0, 1500);
  await snap('imported-page', [{ loc: p.locator('main').getByText('BT-REG-6 Fleet').first(), text: 'Names BT-REG-6 Fleet' }, { loc: p.locator('main').getByText('$210.00').first(), text: 'Total $210.00' }], 'Step 4 - the imported work order and its invoice');
} catch (e) { o.ERR = String(e).slice(0, 300); await snap('error', [], 'error'); }
fs.writeFileSync('ev/296857r/facts.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2500)); await u.close?.(); process.exit(0);
