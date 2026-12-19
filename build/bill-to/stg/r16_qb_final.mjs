// r16_qb_final.mjs — 19 Dec 2026 FINAL PASS copy of r16_qb.mjs (pictures to /tmp/claude-0/final-relday-pics/qb/; sed-made, logic unchanged).
// r16_qb.mjs — 16 Dec 2026, Bill To release day on Staging (v26.50.2-abda213), run 62 item 296813 (case 10000846): is invoice S2-43583 still exactly ONE
// invoice in QuickBooks company "STAGING Canada" (sandbox 9341456794918254), unchanged since 9 Dec 17:58:31Z (before values: stg/BEFORE-VALUES-STAGING.md §5)?
// Uses the QA lead's saved Intuit session (/tmp/intuit/qb-<WHICH>.json, never committed). L0822: a saved session can LOOK alive — judge by the page URL.
// No password is ever typed and no robot check is ever touched: if Intuit shows its sign-in page we stop and say so. Read-only.
// Output: facts JSON + pictures in /tmp/claude-0/stg-relday-pics/qb/ (QuickBooks pictures are never committed).
import { qbStart } from '../../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const H = 'https://sandbox.qbo.intuit.com', CID = '9341456794918254', N = process.env.NUM || 'S2-43583'; process.env.ALLOWSIGNIN = '1';
const OUT = '/tmp/claude-0/final-relday-pics/qb/'; fs.mkdirSync(OUT, { recursive: true });
const red = (t) => t.replace(/Welcome, [^!]*!/g, 'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>');
const o = { at: new Date().toISOString(), which: process.env.WHICH || 'billto-1211' }; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const q = await qbStart(OUT, o.which); const p = q.page;
try {
  await p.goto(`${H}/login?deeplinkcompanyid=${CID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  o.url = p.url().replace(/\?.*/, ''); o.cid = (await p.context().cookies()).find((c) => c.name === 'qbo.currentcompanyid')?.value; o.pic0 = await q.shot('landing');
  if (/accounts\.intuit\.com|\/signin|sign-in/i.test(p.url()) || /Sign in|Enter your password|Let's make sure it's you|verification code/i.test(await q.text())) { o.signin = true; throw new Error('Intuit sign-in page shown: the saved QuickBooks session is not alive'); }
  if (o.cid !== CID || !/qbo\.intuit\.com\/app/.test(p.url())) throw new Error('not in company STAGING Canada: ' + o.cid + ' ' + o.url);
  await p.getByRole('button', { name: 'I Understand' }).click().catch(() => {});
  await p.goto(`${H}/app/homepage`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(10000); o.company = red(await q.text()).match(/STAGING Canada/)?.[0] || null;
  const s = p.locator('#global-search-input'); await p.keyboard.press('Escape').catch(() => {}); await s.click({ force: true }).catch(() => {}); await s.fill(N); await p.waitForTimeout(7000); o.pic1 = await q.shot('search');
  await p.keyboard.press('Enter'); await p.waitForTimeout(12000); const t = red(await q.text()); o.results = { url: p.url().replace(/\?.*/, ''), text: t.slice(0, 2500) };
  o.results.hits = [...t.matchAll(new RegExp(`Invoice[^]{0,40}?${N.replace('-', '\\-')}[^]{0,200}`, 'g'))].map((m) => m[0]).slice(0, 8); o.results.lastModified = [...t.matchAll(/20\d\d-\d\d-\d\dT[\d:.]+Z/g)].map((m) => m[0]);
  o.pic2 = await q.shot('results');
  const link = p.getByText(N, { exact: true }).first(); if (await link.count()) { await link.click().catch(() => {}); await p.waitForTimeout(12000); const it = red(await q.text());
    o.invoice = { txn: (p.url().match(/txnId=(\d+)/) || [])[1], customer: (it.match(/Customer (.{0,60}?) (Customer email|Email)/) || [])[1], total: (it.match(/(Balance due|Total) \$?([\d,]+\.\d\d)/g) || []).slice(0, 4), text: it.slice(0, 1500) }; o.pic3 = await q.shot('invoice');
    const more = p.getByRole('button', { name: /^More$/ }).first(); if (await more.count()) { await more.click().catch(() => {}); await p.waitForTimeout(2500); const ah = p.getByText(/Audit history/i).first(); if (await ah.count()) { await ah.click().catch(() => {}); await p.waitForTimeout(12000); o.audit = red(await q.text()).slice(0, 2000); o.pic4 = await q.shot('audit'); } } }
} catch (e) { o.ERR = String(e).slice(0, 300); }
save(); console.log(JSON.stringify({ url: o.url, cid: o.cid, signin: o.signin, ERR: o.ERR, hits: o.results?.hits, lm: o.results?.lastModified, inv: o.invoice && { txn: o.invoice.txn, customer: o.invoice.customer, total: o.invoice.total } }, null, 1)); await q.close(); process.exit(0);
