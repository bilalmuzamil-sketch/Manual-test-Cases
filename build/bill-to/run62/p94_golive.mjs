// p94_golive.mjs — 10 Dec 2026, Bill To section 17: AccountingHub go-live on qb1 as the developer instructed (Slack, 13:03 UTC: "open the ShopHub menu … pick
// AccountingHub … onboarding screens, then press Go Live"). /accounting/settings/onboarding → "Sync catalogs" → "Go live" (+ its confirm window). Run AFTER the
// QuickBooks tests. Every window's text and every /api/accounting* answer is recorded in p94/out.json; pictures p94/*.png (git-ignored).
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm } = u; const o = { steps: [], api: [] }; const shot = (t) => p.screenshot({ path: `p94/${t}.png` });
p.on('response', (r) => { if (/accounting-onboarding|accounting\/settings/.test(r.url())) o.api.push(r.status() + ' ' + r.request().method() + ' ' + r.url().replace(/https:\/\/[^/]+/, '').slice(0, 100)); });
const dlg = () => p.locator('.q-dialog:visible, [role=dialog]:visible').last();
await u.s.go('/accounting/settings/onboarding'); await p.waitForTimeout(10000); await shot('1-onboarding');
await p.getByRole('button', { name: /Sync catalogs/i }).first().click(); await p.waitForTimeout(20000); o.steps.push('sync: ' + norm(await p.locator('main').first().innerText()).slice(0, 400)); await shot('2-synced');
await p.getByRole('button', { name: /^Go live$/i }).first().click(); await p.waitForTimeout(6000); await shot('3-golive-window');
for (let i = 0; i < 3 && await dlg().count(); i++) { const t = norm(await dlg().innerText()); o.steps.push('window: ' + t.slice(0, 600)); const b = dlg().locator('button:enabled').filter({ hasText: /Go live|Confirm|Continue|Yes|Start/i }).last(); if (!(await b.count())) break; await b.click(); await p.waitForTimeout(30000); await shot(`4-after-${i}`); }
await p.waitForTimeout(30000); await p.reload(); await p.waitForTimeout(10000); o.after = norm(await p.locator('main').first().innerText()).slice(0, 1200); await shot('5-after');
fs.writeFileSync('p94/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await u.close?.(); process.exit(0);
