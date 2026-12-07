// s51_neworg.mjs — 7 Dec 2026, run 66 334097 on STAGING: does a brand-new organization have a settings record before anything is saved, and what does New Customer prefill?
// Same route as p97b (QA site): PHASE=register — the QA lead's signed-in Staging session (an @shopview.com user, which the /register guard needs) registers "ZZ CT NewOrg <T>"
// with a plus-address of his own mailbox; the session reads the invitation through Gmail. PHASE=finish LINK=<invitation> — set a password, sign in with the form in a fresh
// browser, FIRST read GET /api/organizations/settings (no page that could save settings is opened before it), then the credit-term list and New Customer's Credit Terms.
// The password lives only in /tmp/qa-cookies/stg-neworg.json (chmod 600); nothing secret is printed or written to the out folder.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs'; import crypto from 'crypto'; import { stgStart } from './stglib.mjs';
const OUT = new URL('./s51/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = {}; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const HOST = 'app.staging.shopview.com', API = 'api.staging.shopview.com'; const SEC = '/tmp/qa-cookies/stg-neworg.json';
const prev = fs.existsSync(SEC) ? JSON.parse(fs.readFileSync(SEC, 'utf8')) : {}; const T = process.env.PHASE === 'finish' ? prev.t : String(Date.now()).slice(-6);
const BOX = process.env.PHASE === 'finish' ? prev.box : `zzctstgorg${T}`; const EMAIL = `bilal.muzamil+${BOX}@shopview.com`; const PW = process.env.PHASE === 'finish' ? prev.password : 'Zz!' + crypto.randomBytes(9).toString('base64url') + '9a'; o.box = BOX; o.company = `ZZ CT NewOrg ${T}`;
let n = 0; const shot = async (pg, tag) => { const f = OUT + String(++n).padStart(2, '0') + '-' + tag + '.png'; await pg.screenshot({ path: f }).catch(() => {}); return f; };
const strip = (u) => String(u).replace(/[0-9a-f]{16,}|[A-Za-z0-9_%-]{30,}/g, '<token>');
const vis = (pg) => pg.evaluate(() => [...document.querySelectorAll('input')].filter((e) => e.getBoundingClientRect().width > 0).map((e) => [e.type, e.getAttribute('aria-label') || e.name || e.placeholder || '']));
let b;
try {
  if (process.env.PHASE !== 'finish') {
    process.env.TZID = 'America/Edmonton'; const ADM = await stgStart(OUT + 'admin'); const p1 = ADM.page; const resp = []; p1.on('response', (r) => { if (/\/api\/register/.test(r.url())) resp.push(r.status()); });
    await p1.goto(`https://${HOST}/register`, { waitUntil: 'domcontentloaded' }); await p1.waitForTimeout(6000); o.regUrl = p1.url(); o.regFields = await vis(p1); o.pic1 = await shot(p1, 'register');
    const val = (lab) => /mail/i.test(lab) ? EMAIL : /first/i.test(lab) ? 'ZZ' : /last/i.test(lab) ? 'NewOrg' : /company|organi|shop|business/i.test(lab) ? o.company : /number|start/i.test(lab) ? '1000' : 'ZZ';
    const ins = p1.locator('input:visible'); for (let i = 0; i < await ins.count(); i++) { const e = ins.nth(i); const lab = (await e.getAttribute('aria-label')) || (await e.getAttribute('name')) || (await e.getAttribute('placeholder')) || ''; if (!/mail|first|last|company|number|start/i.test(lab)) continue; await e.fill(val(lab)); }
    o.pic2 = await shot(p1, 'register-filled'); await p1.locator('button:visible').filter({ hasText: /Register/i }).first().click(); await p1.waitForTimeout(7000); o.regResp = resp; o.afterReg = (await p1.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 300); o.pic3 = await shot(p1, 'registered');
    fs.writeFileSync(SEC, JSON.stringify({ email: EMAIL, password: PW, box: BOX, t: T }), { mode: 0o600 }); save(); await ADM.close(); console.log(JSON.stringify(o).slice(0, 2000)); process.exit(0); }
  const href = process.env.LINK; if (!href) throw new Error('LINK missing');
  b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
  const c1 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); const p1 = await c1.newPage(); p1.setDefaultTimeout(20000);
  await p1.goto(href.replace(/^http:\/\//, 'https://'), { waitUntil: 'domcontentloaded' }).catch(() => {}); await p1.waitForTimeout(7000); o.landed = strip(p1.url()); o.setFields = await vis(p1); o.pic5 = await shot(p1, 'set-password');
  const pws = p1.locator('input[type=password]:visible'); o.pwInputs = await pws.count(); for (let i = 0; i < o.pwInputs; i++) await pws.nth(i).fill(PW);
  await p1.locator('button:visible').filter({ hasText: /^\s*(login|set|save|create|continue|confirm|submit|accept|sign in|set password)\s*$/i }).first().click().catch(() => {}); await p1.waitForTimeout(8000); o.afterSet = strip(p1.url()); o.pic6 = await shot(p1, 'after-set'); save();
  const c3 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); const p3 = await c3.newPage(); p3.setDefaultTimeout(20000);
  await p3.goto(`https://${HOST}/login`, { waitUntil: 'domcontentloaded' }); await p3.waitForTimeout(6000); o.loginFields = await vis(p3);
  await p3.locator('input[type=email]:visible, input[type=text]:visible').first().fill(EMAIL).catch(() => {}); const nx = p3.locator('button:visible').filter({ hasText: /^\s*Next\s*$/i }); if (await nx.count()) { await nx.first().click(); await p3.waitForTimeout(3000); }
  await p3.locator('input[type=password]:visible').first().fill(PW).catch(() => {}); await p3.locator('button:visible').filter({ hasText: /^\s*(login|log in|sign in|continue)\s*$/i }).first().click().catch(() => {}); await p3.waitForTimeout(9000); o.afterLogin = strip(p3.url()); o.pic7 = await shot(p3, 'signed-in'); save();
  const call = (path) => p3.evaluate(async (u) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json' } }); const t = await r.text(); return [r.status, t.slice(0, 1200)]; }, `https://${API}${path}`);
  o.settings = await call('/api/organizations/settings'); o.terms = await call('/api/organizations/finance/credit-terms'); save();
  await p3.goto(`https://${HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p3.waitForTimeout(7000); o.pic10 = await shot(p3, 'customers'); await p3.getByRole('button', { name: /New Customer/i }).first().click(); await p3.waitForTimeout(5000);
  const d = p3.locator('.q-dialog:visible').last(); const f = d.locator('.q-field:has(.q-field__label:text-is("Credit Terms"))').first(); o.s1 = (await f.count()) ? (await f.innerText()).replace(/\s+/g, ' ').trim() : 'no Credit Terms field: ' + (await d.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300); o.pic11 = await shot(p3, 'new-customer');
  o.settingsAfter = await call('/api/organizations/settings');
} catch (e) { o.ERR = String(e).slice(0, 300); }
save(); console.log(JSON.stringify(o).slice(0, 4000)); if (b) await b.close(); process.exit(0);
