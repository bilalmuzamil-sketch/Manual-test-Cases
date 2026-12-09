// p10_role.mjs — 9 Dec 2026: why "ZZ BT NoInvSFD" (Admin template, Invoicing View off + See Financial Data off) does not save — press Create and picture every window.
import { roleSession, P } from './btrole.mjs'; import fs from 'fs';
const R = await roleSession(); const p = R.p; fs.mkdirSync('p10', { recursive: true }); const o = { reqs: [] };
p.on('response', async (r) => { if (r.request().method() !== 'GET' && /roles/.test(r.url())) o.reqs.push([r.status(), r.url().replace(/^https:\/\/[^/]+/, ''), (await r.text().catch(() => '')).slice(0, 300)]); });
await R.r.openRoles(); await p.getByRole('button', { name: /Create Custom Role/i }).first().click(); await p.waitForTimeout(2500); await p.locator('.q-dialog:visible').last().getByText('Admin', { exact: true }).first().click(); await p.waitForTimeout(600); await p.locator('.q-dialog:visible').last().getByRole('button', { name: /^Apply$/ }).click(); await p.waitForTimeout(4000); await p.locator('input[aria-label="Role name*"]').first().fill('ZZ BT NoInvSFD');
o.t1 = await R.r.setToggle(P.invView, false); await p.waitForTimeout(800);
o.t2 = await R.r.setToggle(P.sfd, false); await p.waitForTimeout(1500); await p.screenshot({ path: 'p10/1-confirm.png' }); o.d1 = (await p.locator('.q-dialog:visible').allInnerTexts()).join(' | ').slice(0, 300);
const dis = p.locator('.q-dialog:visible button').filter({ hasText: /^\s*Disable\s*$/ }); if (await dis.count()) { await dis.last().click(); await p.waitForTimeout(1200); }
await p.getByRole('button', { name: /^Create$/ }).last().click(); await p.waitForTimeout(3000); await p.screenshot({ path: 'p10/2-after-create.png' }); o.d2 = (await p.locator('.q-dialog:visible').allInnerTexts()).join(' | ').slice(0, 400);
o.btns = await p.locator('.q-dialog:visible button').allInnerTexts();
fs.writeFileSync('p10/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await R.close(); process.exit(0);
