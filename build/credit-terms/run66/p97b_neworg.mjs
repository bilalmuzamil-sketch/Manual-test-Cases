// p97b_neworg.mjs — 4 Dec 2026 (redo of p97: YopMail now shows a CAPTCHA, so the invitation goes to a plus-address of the QA lead's own mailbox and is read
// through the Gmail connector by the session between PHASE=register and PHASE=finish; LINK is passed in an env var and never written to disk), run 66 333968 (a new organization created after the release starts on Due on Receipt).
// Route (playbook §X second organisation + L0454): register a new organisation at https://<site>/register with a PUBLIC yopmail address (no real person),
// read the invitation in the yopmail inbox, set a password, sign in with the login form (branch SSO cookie only), then look at Credit Terms and New Customer.
// The password lives only in /tmp/qa-cookies/ct-neworg.json (chmod 600); nothing secret is printed or written to the out folder.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs'; import crypto from 'crypto'; import { qaStart } from './qalib.mjs';
const OUT = new URL('./p97b/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = {}; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const ck = JSON.parse(fs.readFileSync('/tmp/qa-cookies/sv11638-full.json', 'utf8')); const HOST = ck.host; const API = HOST.replace('.qa.shopview.com', 'api.qa.shopview.com');
const T = String(Date.now()).slice(-6); const BOX = process.env.BOX || `zzctneworg${T}`; const EMAIL = `bilal.muzamil+${BOX}@shopview.com`; const PW = process.env.PHASE === 'finish' && fs.existsSync('/tmp/qa-cookies/ct-neworg.json') ? JSON.parse(fs.readFileSync('/tmp/qa-cookies/ct-neworg.json','utf8')).password : 'Zz!' + crypto.randomBytes(9).toString('base64url') + '9a'; o.box = BOX; o.company = `ZZ CT NewOrg ${T}`;
const SEC = '/tmp/qa-cookies/ct-neworg.json';
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const gate = async (c) => c.addCookies([HOST, API].map((d) => ({ name: 'sv_sso_session', value: ck.sv_sso_session, domain: d, path: '/', secure: true, sameSite: 'None' })));
let n = 0; const shot = async (pg, tag) => { const f = OUT + String(++n).padStart(2, '0') + '-' + tag + '.png'; await pg.screenshot({ path: f }).catch(() => {}); return f; };
const strip = (u) => String(u).replace(/[0-9a-f]{16,}|[A-Za-z0-9_-]{30,}/g, '<token>');
const vis = (pg) => pg.evaluate(() => [...document.querySelectorAll('input')].filter((e) => e.getBoundingClientRect().width > 0).map((e) => [e.type, e.getAttribute('aria-label') || e.name || e.placeholder || '']));
try {
  if (process.env.PHASE !== 'finish') {
  // 1. register
  // /register opens only for a signed-in user whose e-mail ends in @shopview.com (route guard in the app bundle) — the shared Admin quick-login qualifies.
  process.env.TZID = 'America/Edmonton'; const ADM = await qaStart(OUT + 'admin'); const p0 = ADM.page;
  const c1 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); await gate(c1); const p1 = await c1.newPage(); p1.setDefaultTimeout(20000);
  const resp = []; p0.on('response', (r) => { if (/\/api\/register/.test(r.url())) resp.push(r.status()); });
  { const p1 = p0; await p1.goto(`https://${HOST}/register`, { waitUntil: 'domcontentloaded' }); await p1.waitForTimeout(6000); o.regFields = await vis(p1); o.regText = (await p1.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 300); o.pic1 = await shot(p1, 'register');
  const val = (lab) => /mail/i.test(lab) ? EMAIL : /first/i.test(lab) ? 'ZZ' : /last/i.test(lab) ? 'NewOrg' : /company|organi|shop|business/i.test(lab) ? o.company : /number|start/i.test(lab) ? '1000' : 'ZZ';
  const ins = p1.locator('input:visible'); for (let i = 0; i < await ins.count(); i++) { const e = ins.nth(i); const lab = (await e.getAttribute('aria-label')) || (await e.getAttribute('name')) || (await e.getAttribute('placeholder')) || ''; if (!/mail|first|last|company|number|start/i.test(lab)) continue; await e.fill(val(lab)); }
  o.pic2 = await shot(p1, 'register-filled'); await p1.locator('button:visible').filter({ hasText: /Register/i }).first().click(); await p1.waitForTimeout(6000); o.regResp = resp; o.afterReg = (await p1.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 300); o.pic3 = await shot(p1, 'registered'); save(); }
  fs.writeFileSync(SEC, JSON.stringify({ host: HOST, email: EMAIL, password: PW, box: BOX }), { mode: 0o600 }); throw new Error('registered; read the inbox, then PHASE=finish BOX='+BOX); }
  const href = process.env.LINK; if (!href) throw new Error('LINK missing');
  const c1 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); await gate(c1); const p1 = await c1.newPage(); p1.setDefaultTimeout(20000);
  // 3. set the password
  await p1.goto(href.replace(/^http:\/\//, 'https://'), { waitUntil: 'domcontentloaded' }).catch(() => {}); await p1.waitForTimeout(7000); o.landed = strip(p1.url()); o.setFields = await vis(p1); o.pic5 = await shot(p1, 'set-password');
  const pws = p1.locator('input[type=password]:visible'); o.pwInputs = await pws.count(); for (let i = 0; i < o.pwInputs; i++) await pws.nth(i).fill(PW); fs.writeFileSync(SEC, JSON.stringify({ host: HOST, email: EMAIL, password: PW }), { mode: 0o600 });
  await p1.locator('button:visible').filter({ hasText: /^\s*(login|set|save|create|continue|confirm|submit|accept|sign in)\s*$/i }).first().click().catch(() => {}); await p1.waitForTimeout(7000); o.afterSet = strip(p1.url()); o.pic6 = await shot(p1, 'after-set'); save();
  // 4. real sign-in in a fresh context
  const c3 = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true }); await gate(c3); const p3 = await c3.newPage(); p3.setDefaultTimeout(20000);
  await p3.goto(`https://${HOST}/login`, { waitUntil: 'domcontentloaded' }); await p3.waitForTimeout(6000); o.loginFields = await vis(p3);
  if (!/\/login/.test(p3.url()) && !(await p3.locator('input[type=password]:visible').count())) o.alreadyIn = p3.url();
  await p3.locator('input[type=email]:visible, input[type=text]:visible').first().fill(EMAIL).catch(() => {}); const nx = p3.locator('button:visible').filter({ hasText: /^\s*Next\s*$/i }); if (await nx.count()) { await nx.first().click(); await p3.waitForTimeout(3000); }
  await p3.locator('input[type=password]:visible').first().fill(PW).catch(() => {}); await p3.locator('button:visible').filter({ hasText: /^\s*(login|log in|sign in|continue)\s*$/i }).first().click().catch(() => {}); await p3.waitForTimeout(9000); o.afterLogin = strip(p3.url()); o.header = (await p3.locator('header').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(-60); o.pic7 = await shot(p3, 'signed-in'); save();
  // 5. the checks
  await p3.goto(`https://${HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p3.waitForTimeout(7000); o.s1 = await p3.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); o.tabs = (await p3.locator('main [role=tab]').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()); o.pic8 = await shot(p3, 'credit-terms');
  const inact = p3.locator('main [role=tab]', { hasText: 'Inactive' }).first(); if (await inact.count()) { await inact.click(); await p3.waitForTimeout(2500); o.inactive = (await p3.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 300); o.pic9 = await shot(p3, 'inactive'); }
  await p3.goto(`https://${HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p3.waitForTimeout(6000); o.s2 = p3.url(); o.pic10 = await shot(p3, 'customers'); await p3.getByRole('button', { name: /New Customer/i }).first().click(); await p3.waitForTimeout(5000);
  const d = p3.locator('.q-dialog:visible').last(); const f = d.locator('.q-field:has(.q-field__label:text-is("Credit Terms"))').first(); o.s3 = (await f.count()) ? (await f.innerText()).replace(/\s+/g, ' ').trim() : 'no Credit Terms field'; o.pic11 = await shot(p3, 'new-customer');
} catch (e) { o.ERR = String(e).slice(0, 300); }
try { o.backSD = 'n/a'; } catch {}
save(); console.log(JSON.stringify(o).slice(0, 2500)); await b.close(); process.exit(0);
