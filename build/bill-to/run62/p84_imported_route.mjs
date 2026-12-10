// p84_imported_route.mjs — 10 Dec 2026, 296857 rewording (QA lead: make it runnable): which screen route reaches an imported historical invoice?
// Tries (1) the top search box, (2) the Work Orders list search, (3) the customer's Work Orders tab, for imported invoice ZZBT-REG6-0001 of "BT-REG-6 Fleet". Pictures in p84/.
import { ui } from './btui.mjs'; import fs from 'fs'; const u = await ui(); const { p, norm } = u; fs.mkdirSync('p84', { recursive: true }); const o = {}; const N = 'ZZBT-REG6-0001';
try {
  await u.s.go('/workorders'); await p.waitForTimeout(5000);
  const top = p.locator('header').getByText(/Search customers, work orders/).first(); await top.click().catch(() => {}); await p.waitForTimeout(1200); await p.keyboard.type(N, { delay: 40 }); await p.waitForTimeout(4000);
  o.topSearch = norm(await p.locator('.q-dialog:visible, .q-menu:visible').last().innerText().catch(() => '')).slice(0, 600); await p.screenshot({ path: 'p84/1-top-search.png' });
  const hit = p.locator('.q-dialog:visible, .q-menu:visible').last().getByText(N).first(); o.topHit = await hit.count();
  if (o.topHit) { await hit.click(); await p.waitForTimeout(5000); o.topUrl = p.url(); o.topPage = norm(await p.locator('main').innerText().catch(() => '')).slice(0, 500); await p.screenshot({ path: 'p84/2-top-open.png' }); }
  await p.keyboard.press('Escape').catch(() => {}); await u.s.go('/workorders'); await p.waitForTimeout(5000);
  const box = p.locator('main input').first(); await box.fill(N).catch(() => {}); await p.waitForTimeout(4000); o.listRows = await p.locator('main tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 5)); await p.screenshot({ path: 'p84/3-list-search.png' });
  const S = JSON.parse(fs.readFileSync('seedreg.json', 'utf8')); const c = Object.entries(S).find(([k]) => /REG-6 Fleet/.test(k)); o.cust = c && c[0];
  if (c) { await u.custPage(c[1].id); await p.waitForTimeout(2000); o.custTabs = norm(await p.locator('main').innerText()).slice(0, 200); o.custWoRows = await p.locator('main tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 6)); await p.screenshot({ path: 'p84/4-customer-wo.png' }); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync('p84/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await u.close?.(); process.exit(0);
