// p55_mkcat.mjs — 10 Dec 2026, Bill To section 15 precondition: Settings → Internal Work Orders → "New Internal Category" "ZZ BT Internal" (Default
// category ticked) → Save; then the "No Charge Categories" tab → its New button → "ZZ BT No Charge" → Save. Records the POSTs and reads both lists. p55/.
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const u = await ui(); const { p, norm } = u; fs.mkdirSync('p55', { recursive: true }); const o = {}; let k = 0; const shot = async (t) => { k++; await p.screenshot({ path: `p55/${k}-${t}.png` }); };
const reqs = []; p.on('request', (r) => { if (/sv12289api/.test(r.url()) && r.method() !== 'GET' && /internal/.test(r.url())) reqs.push({ url: r.url().replace(/https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 800) }); });
const make = async (tabRe, btnRe, name) => { await u.s.go('/administration/internal-work-orders'); await p.waitForTimeout(5000); if (tabRe) { await p.locator('main').getByText(tabRe).first().click(); await p.waitForTimeout(2500); }
  await p.locator('main button:visible').filter({ hasText: btnRe }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last(); await d.locator('input').first().fill(name);
  const def = d.getByText(/Default category/).first(); if (await def.count()) await def.click().catch(() => {}); await p.waitForTimeout(800); o['dlg ' + name] = norm(await d.innerText()).slice(0, 600); await shot(name.replace(/ /g, '-'));
  await d.locator('button').filter({ hasText: /^\s*Save\s*$/i }).last().click(); await p.waitForTimeout(4000); o['toast ' + name] = (await p.locator('.q-notification').allInnerTexts()).map(norm); await shot(name.replace(/ /g, '-') + '-saved'); };
const lists = async () => ({ internal: JSON.stringify((await a.call('/api/internal-work-orders/categories?list=internal&archived=0')).j).slice(0, 400), no_charge: JSON.stringify((await a.call('/api/internal-work-orders/categories?list=no_charge&archived=0')).j).slice(0, 400) });
o.before = await lists();
if (!/ZZ BT Internal/.test(o.before.internal)) await make(null, /New Internal Category/i, 'ZZ BT Internal');
if (!/ZZ BT No Charge/.test(o.before.no_charge)) await make(/No Charge Categories/, /New No Charge Category|New/i, 'ZZ BT No Charge');
o.after = await lists(); o.reqs = reqs; fs.writeFileSync('p55/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await u.close?.(); process.exit(0);
