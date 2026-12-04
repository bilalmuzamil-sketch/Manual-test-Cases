// p67_qbclick.mjs — 4 Dec 2026, run 66: press "Connect to QuickBooks" and record where it leads (expected: Intuit's own sign-in page). Nothing is signed in to.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p67/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/administration/QuickBooks`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
const pages0 = s.ctx.pages().length; o.urlBefore = p.url();
const pop = s.ctx.waitForEvent('page', { timeout: 15000 }).catch(() => null);
o.els = await p.evaluate(() => [...document.querySelectorAll('main *')].filter((e) => /connect/i.test(e.outerHTML) && e.children.length < 3).slice(0, 6).map((e) => e.tagName + ' ' + (e.getAttribute('alt') || e.getAttribute('aria-label') || e.innerText || '').slice(0, 40))); await p.locator('main').locator('button, a, img, [role=button]').filter({ hasText: /Connect/i }).or(p.locator('main img[alt*=Connect i], main [aria-label*=Connect i]')).first().click({ timeout: 10000 }); const np = await pop; await p.waitForTimeout(8000);
const tgt = np || p; await tgt.waitForLoadState('domcontentloaded').catch(() => {}); await tgt.waitForTimeout(5000);
o.newTab = !!np; o.pages = [pages0, s.ctx.pages().length]; o.urlAfter = tgt.url().replace(/([?&](state|code|client_id)=)[^&]+/g, '$1…'); o.host = new URL(tgt.url()).host; o.text = (await tgt.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 250);
await tgt.screenshot({ path: OUT + '01-after-connect.png' }); o.pic = OUT + '01-after-connect.png';
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
