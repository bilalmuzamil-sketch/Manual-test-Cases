// p144_ps.mjs — 4 Dec 2026, run 66 334078 unblock: Create Invoice is enabled only when the work order is Complete (playbook 045). The part sale made by p124
// (cd5f345b…, customer "CT-V10-11 Customer B 5802" on "CT-V10-11 Fleet Accounts Net 45", authorized, 1 stock O-Ring) is read: its status, its line/part statuses,
// and every button and "more_vert" menu on its Parts and Finance tabs, to find the step that completes a part sale.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p144/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {}; const PS = 'cd5f345b-643a-45eb-bb9c-a4d011b6a2ca'; const SD = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
try {
  await m.call('/api/iam/change-location', { workplace_id: SD, workplace_timezone: 'America/Edmonton' }); await p.goto(`https://${s.HOST}/parts/part-sales`, { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => localStorage.setItem('location', JSON.stringify(l)), SD);
  const v = await m.call('/api/work-orders/view/' + PS, null, 'GET'); o.status = v.j?.data?.status || v.j?.data?.work_order?.status; o.viewKeys = Object.keys(v.j?.data || {}).slice(0, 30);
  const l = await m.call('/api/work-orders/lines/' + PS, null, 'GET'); const line = l.j?.data?.collection?.[0]; o.line = line ? { status: line.status, keys: Object.keys(line).slice(0, 40), prs: (line.part_requests || []).map((x) => ({ status: x.status, qty: x.quantity, keys: Object.keys(x).filter((k) => /status|issued|picked|received|fulfil|complete/i.test(k)) })) } : JSON.stringify(l.j).slice(0, 300);
  for (const tab of ['part-requests', 'finance']) { await p.goto(`https://${s.HOST}/parts/part-sale/${PS}/${tab}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); for (let i = 0; i < 2; i++) await p.keyboard.press('Escape').catch(() => {});
    const r = { btns: (await p.locator('main button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean), text: (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 500), menus: [] }; r.pic = await s.shot(tab);
    const mv = p.locator('main button:visible').filter({ hasText: /^\s*more_vert\s*$/ }); const n = await mv.count(); for (let i = 0; i < n; i++) { await mv.nth(i).click().catch(() => {}); await p.waitForTimeout(1200); r.menus.push((await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim())); await s.shot(tab + '-menu' + i); await p.keyboard.press('Escape'); await p.waitForTimeout(500); }
    const st = p.locator('main').locator('.q-chip, .q-badge, [class*=status]').filter({ hasText: /\w/ }); r.chips = (await st.allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 12); o[tab] = r; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
