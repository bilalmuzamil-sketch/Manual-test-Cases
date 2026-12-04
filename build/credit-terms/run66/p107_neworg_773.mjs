// p107_neworg_773.mjs — 4 Dec 2026, run 66 333773 in the new organization p97b/p105 made (no other tester uses it, so 'exactly two terms of
// the shop's own and no others' and 'everything deactivated' can be set without touching the shared organization). Earlier header kept below for 333968:
// 333968 (a new organization made after the release starts on Due on Receipt), in the organization p97b registered
// ("ZZ CT NewOrg 759229"). A brand-new organization opens on Settings > Locations until it has a location ("Empty bays, endless possibilities. Get Going!"),
// so a location is made first, the way a new shop would: New Location, Timezone left EMPTY if the window allows it (recorded — that is also the
// "location with no time zone" that 334009 needs). Then the 333968 steps exactly as written, before anything else touches the Credit Terms page.
// Sign-in: the new administrator's e-mail and password from /tmp/qa-cookies/ct-neworg.json (chmod 600), branch SSO cookie only; nothing secret is written out.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs'; import { CT } from './ctlib.mjs';
const OUT = new URL('./p107/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = {}; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const ck = JSON.parse(fs.readFileSync('/tmp/qa-cookies/sv11638-full.json', 'utf8')); const HOST = ck.host; const API = HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'); const sec = JSON.parse(fs.readFileSync('/tmp/qa-cookies/ct-neworg.json', 'utf8'));
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const c = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); await c.addCookies([HOST, API].map((d) => ({ name: 'sv_sso_session', value: ck.sv_sso_session, domain: d, path: '/', secure: true, sameSite: 'None' })));
const p = await c.newPage(); p.setDefaultTimeout(20000); let n = 0; const shot = async (t) => { const f = OUT + String(++n).padStart(2, '0') + '-' + t + '.png'; await p.screenshot({ path: f }).catch(() => {}); return f; };
const toasts = []; setInterval(async () => { try { for (const t of await p.evaluate(() => [...document.querySelectorAll('.q-notification')].map((x) => x.innerText.replace(/\s+/g, ' ').trim()))) if (!toasts.includes(t)) toasts.push(t); } catch {} }, 150);
const apiGet = (path) => p.evaluate(async (u) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json' } }); const t = await r.text(); try { return { s: r.status, j: JSON.parse(t) }; } catch { return { s: r.status, t: t.slice(0, 200) }; } }, `https://${API}${path}`);
const D = () => p.locator('.q-dialog:visible').last(); const field = (lab) => D().locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: new RegExp('^\\s*' + lab) }) }).first();
try {
  await p.goto(`https://${HOST}/login`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); await p.locator('input[type=email]:visible, input[type=text]:visible').first().fill(sec.email); const nx = p.locator('button:visible').filter({ hasText: /^\s*Next\s*$/i }); if (await nx.count()) { await nx.first().click(); await p.waitForTimeout(2500); }
  await p.locator('input[type=password]:visible').first().fill(sec.password); await p.locator('button:visible').filter({ hasText: /^\s*(login|log in|sign in|continue)\s*$/i }).first().click(); await p.waitForTimeout(9000); o.afterLogin = p.url().replace(/[0-9a-f-]{36}/g, '<id>');
  const c = CT({ page: p, HOST, shot }); const A = 'ZZ 773 Term A', B = 'ZZ 773 Term B';
  const act = async (name, item) => { const m = await c.menu(name, item); if (m && m.dialog) { const btn = D().locator('button').filter({ hasNotText: /^\s*(Cancel|close)\s*$/i }).last(); await btn.click(); await p.waitForTimeout(2500); if (await p.locator('.q-dialog:visible').count()) await p.keyboard.press('Escape'); } return m; };
  o.mkA = await c.create(A, 'net', 14); o.mkB = await c.create(B, 'day', 10); await c.open(); o.defA = await act(A, 'Make Default for New Customers');
  o.off = {}; for (const t of ['Net 7', 'Net 15', 'Net 20', 'Net 30', 'Net 45', 'Net 50', 'Net 60', 'Net 90', 'Net 120', B]) { await c.open(); o.off[t] = await act(t, 'Deactivate'); }
  // the test: start on Credit Terms, Active tab
  await c.open(); o.s1 = { rows: await c.names(), tabs: (await p.locator('main [role=tab]').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()), full: await p.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => tr.innerText.replace(/\s+/g, ' ').trim())) }; o.pic1 = await shot('773-active');
  await c.open('Inactive'); o.s2 = { rows: await c.names(), tabs: (await p.locator('main [role=tab]').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()) }; o.pic2 = await shot('773-inactive');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
o.toasts = toasts; save(); console.log(JSON.stringify(o).slice(0, 3500)); await b.close(); process.exit(0);
