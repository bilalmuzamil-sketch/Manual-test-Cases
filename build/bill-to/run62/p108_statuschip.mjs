// p108_statuschip.mjs — 10 Dec 2026: asset Work Orders tab — why "Status: Imported" stays applied; read URL, the Status chip HTML, and try clearing it. Read-only (filter only).
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedH.json')); const u = await ui(); const { p, norm } = u; const o = {};
await u.custPage(S['BT-D-57 Owner'].id); await u.s.go(`/customers/vehicle/${S['D-57 asset'].vehicle}/work-orders?companyId=${S['BT-D-57 Owner'].id}`); await p.waitForTimeout(7000);
o.url = p.url(); const st = p.locator('main').getByText(/Status:/).first(); o.html = (await st.locator('xpath=ancestor::*[self::button or contains(@class,"q-chip") or contains(@class,"q-btn")][1]').evaluate((e) => e.outerHTML).catch(() => 'none')).replace(/\s+/g, ' ').slice(0, 1500);
o.ls = await p.evaluate(() => Object.keys(localStorage).filter((k) => /status|filter|work/i.test(k)).map((k) => k + '=' + localStorage.getItem(k).slice(0, 120)));
await p.locator('main').getByText(/Status:/).first().click(); await p.waitForTimeout(2000); o.menu = norm(await p.locator('.q-menu:visible').last().innerText().catch(() => '')).slice(0, 400);
o.menuHtml = (await p.locator('.q-menu:visible').last().innerHTML().catch(() => '')).replace(/\s+/g, ' ').slice(0, 1200);
console.log(JSON.stringify(o, null, 1)); process.exit(0);
