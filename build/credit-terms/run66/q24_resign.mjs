// q24_resign.mjs — 7 Dec 2026: STAGING Canada (9341456794918254) asks the remembered account to sign in again. Click the remembered account; if a password box shows,
// type the QA lead's Intuit password (given by him, /tmp/intuit/creds.json — never printed or committed). STOP at any robot check / one-time code (never bypassed).
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const ID = process.env.CID || '9341456794918254'; const OUT = new URL('./qb/'+(process.env.QDIR||'q24')+'/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {};
const cr = JSON.parse(fs.readFileSync('/tmp/intuit/creds.json', 'utf8')); const PW = cr.password || cr.pass || cr.pw;
const state = async (tag) => { const t = await q.text(); const r = { url: p.url().replace(/[?#].*/, '').slice(0, 100), text: t.slice(0, 300), captcha: /robot|captcha/i.test(t) || (await p.locator('iframe[src*="recaptcha"]').count()) > 0, code: /verification code|enter the code|one-time|we sent a code/i.test(t), pw: await p.locator('input[type=password]:visible').count() }; r.pic = await q.shot(tag); return r; };
try { await p.goto(`https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=${ID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); o.s1 = await state('signin');
  if (!/sandbox\.qbo\.intuit\.com\/app/.test(p.url())) {
    const tile = p.getByText(/bilal\.muzamil@shopview\.com/i).first(); if (await tile.count()) { await tile.click(); await p.waitForTimeout(9000); } o.s2 = await state('after-tile');
    if (!o.s2.captcha && !o.s2.code && o.s2.pw) { await p.locator('input[type=password]:visible').first().fill(PW); await p.getByRole('button', { name: /^(sign in|continue|next)$/i }).first().click(); await p.waitForTimeout(15000); o.s3 = await state('after-password'); }
    const last = o.s3 || o.s2; if (last && !last.captcha && !last.code) { await p.waitForTimeout(10000); }
  }
  o.final = await state('final'); o.onSandbox = /sandbox\.qbo\.intuit\.com\/app/.test(p.url());
  if (o.onSandbox) { o.company = (await q.text()).slice(20, 60); const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; o.cur = dict['qbo.currentcompanyid'];
    fs.writeFileSync('/tmp/intuit/qb-stgcanada.json', JSON.stringify({ company: 'STAGING Canada', companyId: ID, cookies: dict })); fs.chmodSync('/tmp/intuit/qb-stgcanada.json', 0o600); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await q.close(); process.exit(0);
