// p301_reader.mjs — 14 Dec 2026, Bill To 587675/587676 (card-reader deposits): read the portal's Point of Sale settings (readers) and what the
// "Collect a deposit" window offers after Finance → "Add Deposit" → 25.00 → "Collect In Portal" on work order V3 (seedV33.json), on sv12289. Read-only
// past the window (nothing is paid). Pictures → /tmp/claude-0/p301/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedV33.json')); const u = await ui(); const { p, norm } = u; const o = {}; fs.mkdirSync('/tmp/claude-0/p301', { recursive: true });
await u.openJob('/workorders/' + S.V3.id); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500);
await p.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last();
o.dlgButtons = await d.locator('.q-btn').allInnerTexts(); await d.locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await p.waitForTimeout(800);
const pop = p.context().waitForEvent('page', { timeout: 30000 }).catch(() => null); await p.getByRole('button', { name: 'Collect In Portal' }).first().click(); const np = await pop;
if (np) { await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000); o.portalUrl = np.url(); o.window = norm(await np.locator('body').innerText()).slice(0, 1500); o.buttons = (await np.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean); await np.screenshot({ path: '/tmp/claude-0/p301/collect.png' });
  await np.goto(new URL('/terminal/pos', np.url()).href); await np.waitForTimeout(6000); o.pos = norm(await np.locator('main, body').first().innerText()).slice(0, 2500); o.posButtons = (await np.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean); await np.screenshot({ path: '/tmp/claude-0/p301/pos.png', fullPage: true }); }
console.log(JSON.stringify(o, null, 1)); process.exit(0);
