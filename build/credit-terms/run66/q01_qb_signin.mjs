// q01_qb_signin.mjs — 7 Dec 2026, run 66: sign in to QuickBooks (Intuit) with the account the QA lead gave (creds in /tmp/intuit/creds.json, chmod 600, never written out),
// to reach the STAGING Canada sandbox company that Staging syncs to. If Intuit asks for a one-time code, the script waits (up to 6 min) for /tmp/intuit/code.txt, which is
// filled from the QA lead's inbox. The signed-in browser state is saved to /tmp/intuit/state.json (chmod 600) for the next scripts. Screenshots go to ./qb/q01/.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./qb/'+(process.env.QDIR||'q01')+'/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const cr = JSON.parse(fs.readFileSync('/tmp/intuit/creds.json', 'utf8')); const o = { steps: [] };
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, ignoreHTTPSErrors: true, locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36' });
const p = await ctx.newPage(); p.setDefaultTimeout(30000); let n = 0; const shot = async (t) => { const f = OUT + String(++n).padStart(2, '0') + '-' + t + '.png'; await p.screenshot({ path: f }).catch(() => {}); return f; };
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); const txt = async () => (await p.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300);
const vis = async (sel) => { const l = p.locator(sel).first(); return (await l.count()) && (await l.isVisible().catch(() => false)) ? l : null; };
try {
  await p.goto(cr.url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(6000); o.steps.push(['open', p.url().slice(0, 80), await txt()]); await shot('open');
  const em = await vis('input[type=email], input[name*=Email i], input[id*=identifier i], input[autocomplete=username]'); if (em) { await em.fill(cr.user); const c = p.getByRole('button', { name: /^(Continue|Next|Sign in)$/i }).first(); await c.click(); await p.waitForTimeout(6000); }
  o.steps.push(['after-email', p.url().slice(0, 80), await txt()]); await shot('after-email'); if (/not a robot|reCAPTCHA/i.test(await txt())) throw new Error('CAPTCHA shown - needs a person; stopped (no attempt to get past it)');
  const pw = await vis('input[type=password]'); if (pw) { await pw.fill(cr.password); const c = p.getByRole('button', { name: /^(Continue|Sign in|Next)$/i }).first(); await c.click(); await p.waitForTimeout(8000); }
  o.steps.push(['after-password', p.url().slice(0, 80), await txt()]); await shot('after-password'); save();
  // one-time code, if asked: prefer the e-mail option
  for (let round = 0; round < 2; round++) { const t = await txt(); if (!/(code|verify|verification|confirm it's you|security)/i.test(t)) break;
    const emailOpt = p.getByText(/(email|e-mail)/i).first(); if (await emailOpt.count()) { await emailOpt.click().catch(() => {}); await p.waitForTimeout(1500); }
    const send = p.getByRole('button', { name: /(Continue|Send|Text|Email)/i }).first(); if (await send.count() && !(await vis('input[autocomplete=one-time-code], input[name*=code i], input[id*=code i]'))) { await send.click().catch(() => {}); await p.waitForTimeout(5000); }
    o.steps.push(['code-asked', p.url().slice(0, 80), await txt()]); await shot('code-asked'); save(); fs.writeFileSync('/tmp/intuit/waiting.txt', new Date().toISOString());
    let code = null; for (let i = 0; i < 72 && !code; i++) { await p.waitForTimeout(5000); if (fs.existsSync('/tmp/intuit/code.txt')) code = fs.readFileSync('/tmp/intuit/code.txt', 'utf8').trim(); }
    if (!code) { o.steps.push(['no-code-in-time']); break; } fs.unlinkSync('/tmp/intuit/code.txt');
    const ci = await vis('input[autocomplete=one-time-code], input[name*=code i], input[id*=code i], input[type=tel]'); if (ci) { await ci.fill(code); await p.getByRole('button', { name: /(Continue|Verify|Submit|Confirm)/i }).first().click().catch(() => {}); await p.waitForTimeout(9000); }
    o.steps.push(['after-code', p.url().slice(0, 80), await txt()]); await shot('after-code'); save(); }
  // skip "remember / add phone" prompts
  for (let i = 0; i < 3; i++) { const sk = p.getByRole('button', { name: /^(Skip|Not now|Skip for now|Maybe later|Remind me later)$/i }).first(); if (await sk.count()) { await sk.click().catch(() => {}); await p.waitForTimeout(4000); } }
  for (const u of ['https://app.sandbox.qbo.intuit.com/app/homepage', 'https://app.qbo.intuit.com/app/homepage']) { await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(() => {}); await p.waitForTimeout(12000); o.steps.push(['qbo', u, p.url().slice(0, 120), await txt()]); await shot('qbo'); save(); if (/STAGING Canada|Dashboard|Home|Sales/i.test(await txt()) && /qbo/.test(p.url())) break; }
  await ctx.storageState({ path: '/tmp/intuit/state.json' }); fs.chmodSync('/tmp/intuit/state.json', 0o600); o.saved = true;
} catch (e) { o.ERR = String(e).slice(0, 300); await shot('error'); }
try { fs.unlinkSync('/tmp/intuit/waiting.txt'); } catch {}
save(); console.log(JSON.stringify(o).slice(0, 4000)); await b.close(); process.exit(0);
