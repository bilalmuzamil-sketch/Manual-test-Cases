// q04_qbfind.mjs — 7 Dec 2026, run 66: which QuickBooks company does Staging Heavy Duty send to? In the QA lead's session (WHICH=can|us): the company's own name
// (Settings > Account and settings), and the global search for S2-43178 (written down 3 Dec, in the 4 Dec capture) and S2-43180 (created on Staging today). Read-only.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const W = process.env.WHICH || 'can'; const OUT = new URL(`./qb/q04-${W}/`, import.meta.url).pathname; const q = await qbStart(OUT, W); const p = q.page; const o = { which: W };
try {
  if (0) await p.goto('https://qbo.intuit.com/app/settings?p=Company', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); o.company = (await q.text()).match(/Company name.{0,120}/)?.[0] || (await q.text()).slice(0, 300); o.pic1 = await q.shot('company');
  for (const no of ['S2-43178', 'S2-43180', 'S2-43182']) { await p.goto('https://qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(10000);
    await p.keyboard.press('Escape').catch(() => {}); const gi = p.locator('input[type=search][aria-label="Search"]').first(); await gi.click({ force: true, timeout: 8000 }).catch(() => {}); await gi.focus().catch(() => {}); await p.waitForTimeout(2500); await p.keyboard.type(no, { delay: 80 }); await p.waitForTimeout(7000); o['drop_' + no] = (await p.locator('[role=listbox], [role=dialog], [class*=search i]').allInnerTexts().catch(() => [])).join(' | ').replace(/\s+/g, ' ').slice(0, 600); await p.keyboard.press('Enter'); await p.waitForTimeout(10000);
    o[no] = { url: p.url().slice(0, 140), text: (await q.text()).replace(/^.*?(Search results|results for)/i, '$1').slice(0, 700) }; o['pic_' + no] = await q.shot('search-' + no); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await q.close(); process.exit(0);
