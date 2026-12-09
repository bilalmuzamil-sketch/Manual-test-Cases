// s71_871_escape.mjs — 9 Dec 2026, C723990 step 4 (Rule 104: ≥2 attempts): as ZZAUTOTEST CT FinOnly, Net 30 "⋯" → click greyed "Move Customers" → Escape.
// Variant A: mouse stays on "Move Customers" (as a tester would leave it); variant B: mouse moved off the menu before Escape. Two attempts each, 2x pictures.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s71/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { at: new Date().toISOString(), tries: [] }; let switched = false;
try { const sw = await s.call('/api/switch-user', { user_id: 'b2854c38-f499-4eee-80e1-f3a10039b072' }); if (sw.status >= 300) throw new Error('switch ' + sw.status); switched = true;
  const fe = (await s.call('/api/auth/me/fe-permissions', null, 'GET')).j?.data ?? null;
  const ctx = await p.context().browser().newContext({ storageState: await p.context().storageState(), viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'Asia/Karachi', ignoreHTTPSErrors: true });
  await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout)\b/i, (rt) => rt.abort());
  await ctx.addInitScript(([u, f, loc]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); localStorage.setItem('location', JSON.stringify(loc)); } catch {} }, [sw.j?.data ?? null, fe, s.where.id]);
  const q = await ctx.newPage(); q.setDefaultTimeout(20000); await q.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000);
  let n = 0;
  for (const variant of ['A-mouse-on-item', 'B-mouse-off', 'A-mouse-on-item', 'B-mouse-off']) {
    await q.reload({ waitUntil: 'domcontentloaded' }); await q.waitForTimeout(4000);
    const b = q.locator('main button[aria-label="Actions for Net 30"]').first(); await b.scrollIntoViewIfNeeded(); await b.click(); await q.waitForTimeout(1000);
    const mv = q.locator('.q-menu').last().locator('.q-item').filter({ hasText: 'Move Customers' }).first(); await mv.hover(); await q.waitForTimeout(600); await mv.click({ force: true }); await q.waitForTimeout(1200);
    const t = { variant, openAfterClick: await q.locator('.q-menu:visible').count(), dialogs: await q.locator('.q-dialog:visible').count() };
    if (variant.startsWith('B')) { await q.mouse.move(700, 150); await q.waitForTimeout(500); }
    await q.keyboard.press('Escape'); await q.waitForTimeout(1500); t.openAfterEscape = await q.locator('.q-menu:visible').count(); t.menu = await q.locator('.q-menu:visible').last().boundingBox().catch(() => null);
    t.pic = `${OUT}/${++n}-${variant}.png`; await q.screenshot({ path: t.pic }); o.tries.push(t); }
  await ctx.close();
} catch (e) { o.ERR = String(e).slice(0, 300); }
finally { if (switched) o.exit = (await s.call('/api/exit-switch-user', {})).status; fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
console.log(JSON.stringify(o.tries.map((t) => [t.variant, t.openAfterClick, t.openAfterEscape, t.dialogs])), o.ERR || ''); await s.close(); process.exit(0);
