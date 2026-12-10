// crcred.mjs — 10 Dec 2026, Bill To 296767 / 296770 preconditions: issue a $20.00 returned-part credit from the invoice of S11-10c (S12289-20070)
// and S11-6-1b (S12289-20072): Finance tab → the invoice's ⋮ → Issue Credit → tick the part under "Parts to return" → Outcome "Issue Store Credit"
// → Reason → the confirm button (relabels to "Issue Credit"). Pictures in ev/zz-crcred/. ONLY=<keys>. Writes seedcr.json <key>.credit (merge-save).
import { ui } from './btui.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || 'S11-10c,S11-6-1b').split(','); const S = JSON.parse(fs.readFileSync('seedcr.json'));
const save = () => { const F = JSON.parse(fs.readFileSync('seedcr.json')); for (const k of ONLY) if (S[k]) F[k] = S[k]; fs.writeFileSync('seedcr.json', JSON.stringify(F, null, 1)); };
const u = await ui(); const { p, snap, norm } = u; u.test('zz-crcred', true); const dlg = () => p.locator('.q-dialog:visible').last();
const posts = []; p.on('response', async (r) => { if (r.request().method() === 'POST' && /credit/i.test(r.url())) posts.push({ url: r.url().replace(/https:\/\/[^/]+/, ''), st: r.status(), body: (await r.text().catch(() => '')).slice(0, 200) }); });
for (const k of ONLY) { const o = S[k]; if (o.credit?.st === 201 || o.credit?.done) { console.log(k, 'already'); continue; } o.credit = { steps: [] }; posts.length = 0;
  await u.openJob(`/workorders/${o.id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
  await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1200); o.credit.menu = (await u.menuItems()).slice(0, 10);
  await p.locator('.q-menu:visible .q-item').filter({ hasText: /Issue Credit/ }).first().click(); await p.waitForTimeout(3000); await snap(k + '-window', [], k + ' Issue Credit window');
  o.credit.window = norm(await dlg().innerText()).slice(0, 500);
  // tick the returned part (first checkbox in the Parts to return area), then the outcome
  const cb = dlg().locator('.q-checkbox'); o.credit.boxes = await cb.count(); // the part is ticked already with Qty To Credit 1 ($20.00): do NOT click its box (a click unticks it → Total $0.00, button disabled)
  await dlg().getByText(/Issue Store Credit/).first().click().catch(() => {}); await p.waitForTimeout(800);
  const reason = dlg().locator('label').filter({ hasText: /Reason/ }).locator('input, textarea').first(); await reason.fill('ZZAUTOTEST returned part').catch(() => {}); await p.waitForTimeout(800);
  o.credit.ready = norm(await dlg().innerText()).slice(0, 600); await snap(k + '-ready', [], k + ' Issue Credit window filled');
  const go = dlg().locator('button:enabled').filter({ hasText: /^\s*Issue Credit\s*$/i }).last(); o.credit.btn = await go.count();
  if (o.credit.btn) { await go.click(); await p.waitForTimeout(5000); } await snap(k + '-after', [], k + ' after Issue Credit');
  o.credit.posts = [...posts]; o.credit.done = posts.some((x) => x.st < 300); save(); console.log(k, JSON.stringify(o.credit).slice(0, 1200));
  for (let i = 0; i < 3 && await p.locator('.q-dialog:visible').count(); i++) { await p.keyboard.press('Escape'); await p.waitForTimeout(600); } }
await u.close?.(); process.exit(0);
