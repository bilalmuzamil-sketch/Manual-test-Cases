// p134_portal4.mjs — 4 Dec 2026, run 66 Staging re-check, second settled attempt at the QA portal sign-in: (1) the real menu click with requestfailed / response
// bodies captured for the portal host; (2) the same two calls made from inside the page with fetch (the app's own origin), after a 60-second wait.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p134/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const o = { ev: [] }; const API = s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'); const PH = 'https://shopview-portal-feature-branch-xn74b9.laravel.cloud';
p.context().on('requestfailed', (r) => { if (r.url().includes('laravel.cloud')) o.ev.push('FAILED ' + r.method() + ' ' + r.url() + ' ' + r.failure()?.errorText); });
p.context().on('response', async (r) => { if (r.url().includes('laravel.cloud')) o.ev.push(r.status() + ' ' + r.request().method() + ' ' + r.url() + ' ' + (await r.text().catch(() => '')).slice(0, 160).replace(/\s+/g, ' ')); });
p.context().on('request', (r) => { if (r.url().includes('laravel.cloud')) o.ev.push('REQ ' + r.method() + ' ' + r.url() + ' body=' + (r.postData() || '').slice(0, 120) + ' hdr=' + Object.keys(r.headers()).join(',')); });
try {
  await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
  await p.locator('header .q-avatar, header button:has(.q-avatar)').last().click(); await p.waitForTimeout(1500); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first().click(); await p.waitForTimeout(15000);
  o.afterClick = p.url(); o.pages = p.context().pages().length; o.toasts = (await p.locator('.q-notification').allInnerTexts().catch(() => [])).map((x) => x.replace(/\s+/g, ' ')); o.pic0 = await s.shot('after-click');
  await p.waitForTimeout(60000);
  o.inPage = await p.evaluate(async ([api, ph]) => { const t = await fetch(`https://${api}/api/token`, { method: 'POST', credentials: 'include', headers: { accept: 'application/json' } }); const at = (await t.json())?.data?.accessToken;
    try { const r = await fetch(ph + '/sso-login', { method: 'POST', credentials: 'include', headers: { Authorization: 'Bearer ' + at, 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ returnJson: true, portalType: 'customer' }) }); return { token: t.status, s: r.status, t: (await r.text()).slice(0, 200) }; } catch (e) { return { token: t.status, fetchErr: String(e).slice(0, 160) }; } }, [API, PH]);
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); await s.close(); process.exit(0);
