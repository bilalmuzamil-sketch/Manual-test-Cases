// s07f.mjs — 9 Dec 2026, Bill To run 62: proof that Cancel on the New Work Order credit prompt created no work order (296707 296708 396666 396668).
// Opens each customer's page (Work Orders tab, Status filter cleared) and pictures the list. Pictures: wolist/<item>.png + wolist/out.json.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed07.json')); const u = await ui(); const { p } = u; const O = 'wolist/'; fs.mkdirSync(O, { recursive: true }); const o = {};
for (const [item, cust] of [[296707, 'BT-S7-10 Branch'], [296708, 'BT-S7-11 Branch'], [396666, 'BT-S7-34 Self Hold'], [396668, 'BT-S7-36 Self Over']]) {
  try { await u.custPage(S[cust].id); await p.waitForTimeout(3000); await p.locator('main').getByText('Work Orders', { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(3000);
    const st = p.locator('main').getByText(/^\s*Status\s*$/).first(); o[item] = { before: (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 600) };
    const chip = p.locator('main .q-chip, main .q-btn').filter({ hasText: /Status:/ }); if (await chip.count()) { const x = chip.first().locator('i').filter({ hasText: /^(cancel|close|clear)$/ }); if (await x.count()) { await x.first().click(); await p.waitForTimeout(2500); } }
    o[item].text = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 900); await p.screenshot({ path: `${O}${item}.png` }); void st;
  } catch (e) { o[item] = { ERR: String(e).slice(0, 200) }; }
}
fs.writeFileSync(O + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await u.close?.(); process.exit(0);
