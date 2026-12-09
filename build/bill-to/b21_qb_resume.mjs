// b21_qb_resume.mjs — 9 Dec 2026: the saved Intuit session reached "Let's get you in to QuickBooks" (account picker). Click the saved account ONCE and
// report what Intuit asks next (password / code / company list). No password or code is ever typed. Pictures to the scratchpad only.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const OUT = '/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/b21/'; process.env.ALLOWSIGNIN = '1';
const q = await qbStart(OUT, process.env.WHICH || 'billto-staging-canada'); const p = q.page; const o = {}; const red = (t) => t.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>');
try { await p.goto('https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); o.before = red(await q.text()).slice(0, 200);
  const tile = p.locator('text=/Last accessed/').first(); if (await tile.count()) { await tile.click(); await p.waitForTimeout(15000); } o.after = red(await q.text()).slice(0, 400); o.url = p.url().replace(/\?.*/, ''); o.pw = await p.locator('input[type=password]:visible').count(); o.code = await p.locator('input[autocomplete=one-time-code]:visible, input[name*=code i]:visible').count(); await q.shot('after');
  if (/Choose your company|STAGING Canada/.test(o.after)) { const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; fs.writeFileSync('/tmp/intuit/qb-billto-staging-canada.json', JSON.stringify({ company: 'STAGING Canada', companyId: '9341456794918254', host: 'https://sandbox.qbo.intuit.com', cookies: dict })); fs.chmodSync('/tmp/intuit/qb-billto-staging-canada.json', 0o600); o.saved = true; }
} catch (e) { o.ERR = String(e).slice(0, 200); }
console.log(JSON.stringify(o)); await q.close(); process.exit(0);
