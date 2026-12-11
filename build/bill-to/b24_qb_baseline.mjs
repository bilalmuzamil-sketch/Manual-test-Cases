// b24_qb_baseline.mjs — 11 Dec 2026 (QA lead: capture STAGING Canada data for every test relying on pre-release data): QuickBooks baseline of every
// "Test-SV-12289" record in STAGING Canada before Bill To reaches Staging — all transactions found by the top search (date, type, number, contact,
// balance, total, last modified, status) and the Customers list rows (name, balance). Read-only; pictures in the scratchpad only; facts to b24/out.json.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const H = 'https://sandbox.qbo.intuit.com'; const CID = '9341456794918254'; process.env.ALLOWSIGNIN = '1'; const Q = process.env.Q || 'Test-SV-12289';
const OUT = '/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/b24/'; const red = (t) => t.replace(/Welcome, [^!]*!/g, 'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>');
const q = await qbStart(OUT, process.env.WHICH || 'billto-1211'); const p = q.page; const o = { at: new Date().toISOString(), q: Q }; const save = () => { fs.mkdirSync('b24', { recursive: true }); fs.writeFileSync('b24/out.json', JSON.stringify(o, null, 1)); };
try { await p.goto(`${H}/login?deeplinkcompanyid=${CID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  o.cid = (await p.context().cookies()).find((c) => c.name === 'qbo.currentcompanyid')?.value; if (o.cid !== CID || !/qbo\.intuit\.com\/app/.test(p.url())) throw new Error('not in company / signed out: ' + p.url().replace(/\?.*/, ''));
  await p.getByRole('button', { name: 'I Understand' }).click().catch(() => {});
  if (!process.env.CUSTONLY) {
  const s = p.locator('#global-search-input'); await s.click({ force: true }); await s.fill(Q); await p.keyboard.press('Enter'); await p.waitForTimeout(14000);
  o.tx = []; for (let pg = 1; pg <= 15; pg++) { const rows = await p.locator('table tbody tr').evaluateAll((trs) => trs.map((tr) => [...tr.querySelectorAll('td')].map((td) => td.innerText.replace(/\s+/g, ' ').trim()))); o.tx.push(...rows.map((r) => r.map(red))); o.txPages = pg; await q.shot('tx-page-' + pg); save();
    const next = p.locator('button[aria-label*="ext page" i], [data-testid*="next" i]').first(); if (!(await next.count()) || (await next.isDisabled().catch(() => true))) break; await next.click(); await p.waitForTimeout(6000); }
  o.txSummary = red((await q.text()).match(/\d+ - \d+ of \d+ Items/)?.[0] || ''); }
  await p.goto(`${H}/app/customers`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); const cs = p.locator('input[placeholder*="earch" i]:visible:not(#global-search-input)').first(); o.custSearch = await cs.count();
  if (o.custSearch) { await cs.fill(Q); await p.keyboard.press('Enter'); await p.waitForTimeout(10000); } o.custTotals = red((await q.text()).match(/\$[\d,]+ 1 estimate.{0,200}recently paid/)?.[0] || ''); o.customers = await p.locator('table tbody tr').evaluateAll((trs) => trs.map((tr) => [...tr.querySelectorAll('td')].map((td) => td.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)));
  o.customers = o.customers.map((r) => r.map(red)); o.custSummary = red((await q.text()).match(/\d+ - \d+ of \d+/)?.[0] || ''); await q.shot('customers');
} catch (e) { o.ERR = String(e).slice(0, 300); }
save(); console.log(JSON.stringify({ tx: o.tx?.length, pages: o.txPages, txSummary: o.txSummary, customers: o.customers?.length, custSummary: o.custSummary, ERR: o.ERR })); await q.close(); process.exit(0);
