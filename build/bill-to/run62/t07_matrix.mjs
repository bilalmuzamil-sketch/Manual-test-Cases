// t07_matrix.mjs — 14 Dec 2026, S7-R3 tier test data: General Matrix page (Settings → Pricing → Tiers → <tier> → General Matrix edit), read the rule rows' inputs
// and the tier-2 column's dropdown options ("Previous tier" ▾).
import { ui } from './btui.mjs';
const u = await ui(); const p = u.p; u.test('matrix');
await u.s.go('/administration/pricing/matrices/bc466caf-f9b4-49e8-b586-fb55ab46cd05'); await p.waitForTimeout(5000);
const rows = await p.locator('tr').evaluateAll(es => es.map(e => [...e.querySelectorAll('td,th')].map(c => { const i = c.querySelector('input'); return (c.innerText.replace(/\s+/g,' ').trim()) + (i ? ` [in:${i.value}|${i.getAttribute('aria-label')||''}]` : ''); }).join(' ¦ ')));
console.log(rows.slice(0, 14).join('\n'));
const dd = p.getByText('Previous tier', { exact: true }).first(); await dd.click(); await p.waitForTimeout(1200); console.log('OPTIONS', await u.menuItems()); await u.snap('dd'); await p.keyboard.press('Escape');
process.exit(0);
