// p95_acct_probe.mjs — 10 Dec 2026: after AccountingHub went live on qb1 (p94), read its sidebar links, the Invoices and Customers lists, and look for the
// BT-S18 invoices (S12289-20309 BT-S18-2, S12289-20311 BT-S18-5). Read only. Pictures → p95/ (git-ignored).
import { ui } from './btui.mjs';
const u = await ui(); const { p, norm } = u; const o = {};
await u.s.go('/accounting'); await p.waitForTimeout(9000);
o.links = await p.$$eval('a[href]', (as) => as.map((a) => [a.innerText.trim().replace(/\s+/g, ' '), a.getAttribute('href')]).filter((x) => x[0] && /accounting/.test(x[1])));
for (const [name, re] of [['invoices', /^Invoices$/], ['customers', /^Customers$/], ['reports', /All reports|Reports/]]) {
  const l = o.links.find((x) => re.test(x[0])); if (!l) { o[name] = 'no link'; continue; }
  await u.s.go(l[1]); await p.waitForTimeout(8000); o[name] = { url: p.url(), text: norm(await p.locator('main, body').first().innerText()).slice(0, 1800) };
  await p.screenshot({ path: `p95/${name}.png` });
  const s = p.locator('input[placeholder*="Search" i]:visible').first();
  if (name !== 'reports' && await s.count()) { await s.fill(name === 'invoices' ? 'S12289-203' : 'BT-S18'); await p.waitForTimeout(5000); o[name + '_search'] = norm(await p.locator('main, body').first().innerText()).slice(0, 1800); await p.screenshot({ path: `p95/${name}-search.png` }); }
}
console.log(JSON.stringify(o, null, 1)); process.exit(0);
