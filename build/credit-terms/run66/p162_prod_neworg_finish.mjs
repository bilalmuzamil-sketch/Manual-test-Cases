// p162_prod_neworg_finish.mjs — 7 Dec 2026 (334097 after release): accept the invitation of "ZZ CT PreRelease Org <T>" on PRODUCTION, set its admin password, sign in with the
// form, then ONLY READ: GET /api/organizations/settings (is there a settings record?). Nothing in settings is opened or saved, so the organization stays "never saved its settings".
// Link from /tmp/shopview/prod-neworg-link.txt; password kept in /tmp/shopview/prod-neworg.json (chmod 600); nothing secret printed or written to the out folder.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs'; import crypto from 'crypto';
const OUT = new URL('./p162/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = {}; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const SEC = '/tmp/shopview/prod-neworg.json'; const sec = JSON.parse(fs.readFileSync(SEC, 'utf8')); const PW = sec.password || ('Zz!' + crypto.randomBytes(9).toString('base64url') + '9a'); sec.password = PW; fs.writeFileSync(SEC, JSON.stringify(sec), { mode: 0o600 }); o.company = sec.company;
const LINK = fs.readFileSync('/tmp/shopview/prod-neworg-link.txt', 'utf8').trim().replace(/^http:\/\//, 'https://');
const strip = (u) => String(u).replace(/[0-9a-f]{16,}|[A-Za-z0-9_%-]{30,}/g, '<token>'); let n = 0;
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const shot = async (pg, tag) => { const f = OUT + String(++n).padStart(2, '0') + '-' + tag + '.png'; await pg.screenshot({ path: f }).catch(() => {}); return f; };
const vis = (pg) => pg.evaluate(() => [...document.querySelectorAll('input')].filter((e) => e.getBoundingClientRect().width > 0).map((e) => [e.type, e.getAttribute('aria-label') || e.name || e.placeholder || '']));
try { const c1 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); const p1 = await c1.newPage(); p1.setDefaultTimeout(20000);
  await p1.goto(LINK, { waitUntil: 'domcontentloaded' }).catch(() => {}); await p1.waitForTimeout(8000); o.landed = strip(p1.url()); o.setFields = await vis(p1); o.pic1 = await shot(p1, 'set-password');
  const pws = p1.locator('input[type=password]:visible'); o.pwInputs = await pws.count(); for (let i = 0; i < o.pwInputs; i++) await pws.nth(i).fill(PW);
  if (o.pwInputs) { await p1.locator('button:visible').filter({ hasText: /^\s*(login|set|save|create|continue|confirm|submit|accept|sign in|set password)\s*$/i }).first().click().catch(() => {}); await p1.waitForTimeout(8000); } o.afterSet = strip(p1.url()); o.pic2 = await shot(p1, 'after-set'); save();
  const c3 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); const lr = await c3.request.post('https://api.shopview.com/api/login', { data: { username: sec.email, password: PW }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: 'https://app.shopview.com', Referer: 'https://app.shopview.com/login' } }); o.login = lr.status();
  const g = async (path) => { const r = await c3.request.get('https://api.shopview.com' + path, { headers: { Accept: 'application/json' } }); return [r.status(), (await r.text()).slice(0, 1200)]; };
  o.settings = await g('/api/organizations/settings'); o.profileOrg = (await g('/api/iam/view-profile/'))[1].match(/"organization[a-z_]*":"?[^",]{0,60}/gi)?.slice(0, 3); o.terms = await g('/api/organizations/finance/credit-terms');
} catch (e) { o.ERR = String(e).slice(0, 300); }
save(); console.log(JSON.stringify(o).slice(0, 3500)); await b.close(); process.exit(0);
