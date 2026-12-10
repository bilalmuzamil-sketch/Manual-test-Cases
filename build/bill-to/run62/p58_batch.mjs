// p58_batch.mjs — 10 Dec 2026, 296724/296730 route probe: (1) customer "BT-S8-8 Payer" → Invoices tab → tick both invoices → which buttons/icons show and what each opens;
// (2) the Accounting module answer for the shared Admin (L0737: 403 without the Admin/Accounting role).
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import fs from 'fs'; const S = JSON.parse(fs.readFileSync('seed08.json'));
const a = await session(); const o = {}; for (const pth of ['/api/accounting/invoices?page=1', '/api/accounting/settings', '/api/me']) { const r = await a.call(pth); o[pth] = [r.status, JSON.stringify(r.j).slice(0, 200)]; }
const u = await ui(); const { p, norm } = u; fs.mkdirSync('p58', { recursive: true });
await u.custPage(S['BT-S8-8 Payer'].id); await p.locator('main').getByText(/^\s*Invoices/).first().click(); await p.waitForTimeout(4000);
o.rows = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
o.before = (await p.locator('main button:visible, main i:visible').evaluateAll((es) => es.map((e) => (e.getAttribute('aria-label') || '') + '|' + e.innerText.replace(/\s+/g, ' ').trim()))).filter((t) => t.length > 1).slice(0, 40);
for (const n of ['S12289-19958', 'S12289-19959']) { const r = p.locator('main tbody tr:visible').filter({ hasText: n.replace('S12289-', '') }).first(); await r.locator('.q-checkbox, [role=checkbox]').first().click().catch((e) => (o['tick ' + n] = String(e).slice(0, 100))); await p.waitForTimeout(1200); }
await p.screenshot({ path: 'p58/1-ticked.png' });
o.after = (await p.locator('main button:visible, main i:visible').evaluateAll((es) => es.map((e) => (e.getAttribute('aria-label') || '') + '|' + e.innerText.replace(/\s+/g, ' ').trim()))).filter((t) => t.length > 1).slice(0, 40);
o.text = norm(await p.locator('main').innerText()).slice(0, 900); o.nav = await p.locator('a.accounting-nav-item, header a, nav a').evaluateAll((es) => es.map((e) => e.innerText.trim()).filter(Boolean)).catch(() => []);
fs.writeFileSync('p58/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); process.exit(0);
