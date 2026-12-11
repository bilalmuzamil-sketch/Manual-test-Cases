// b23_qb_find.mjs — 11 Dec 2026: find QuickBooks invoices by number with the top "Navigate" search (the Invoices list has no own search box any more).
// For each NUMS entry: type it in #global-search-input, read the result rows, open the matching invoice and keep customer/total/page text.
// Read-only; no password typed; pictures in the scratchpad only (never committed); facts (names of people and emails removed) to b23/out.json.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const H = 'https://sandbox.qbo.intuit.com'; const CID = process.env.CID || '9341456794918254'; process.env.ALLOWSIGNIN = '1';
const OUT = '/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/b23/';
const NUMS = (process.env.NUMS || 'S2-43583').split(','); const red = (t) => t.replace(/Welcome, [^!]*!/g, 'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>');
const q = await qbStart(OUT, process.env.WHICH || 'billto-1211'); const p = q.page; const o = { at: new Date().toISOString(), found: {} };
const save = () => { fs.mkdirSync('b23', { recursive: true }); fs.writeFileSync('b23/out.json', JSON.stringify(o, null, 1)); };
try { await p.goto(`${H}/login?deeplinkcompanyid=${CID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  o.cid = (await p.context().cookies()).find((c) => c.name === 'qbo.currentcompanyid')?.value; o.url = p.url().replace(/\?.*/, ''); if (o.cid !== CID || !/qbo\.intuit\.com\/app/.test(p.url())) throw new Error('not in company ' + o.cid + ' ' + o.url);
  await p.getByRole('button', { name: 'I Understand' }).click().catch(() => {});
  for (const n of NUMS) { const r = {}; await p.goto(`${H}/app/homepage`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(10000);
    const s = p.locator('#global-search-input'); await p.keyboard.press('Escape').catch(() => {}); await s.click({ force: true }).catch(() => {}); await s.fill(n); await p.waitForTimeout(7000); r.dropdown = red(await q.text()).match(/(Invoice|Transactions)[^]{0,600}/)?.[0]?.slice(0, 600); r.pic = await q.shot(n + '-search');
    await p.keyboard.press('Enter'); await p.waitForTimeout(12000); const t = red(await q.text()); r.page = p.url().replace(/\?.*/, ''); r.hits = [...t.matchAll(new RegExp(`Invoice[^]{0,40}?${n.replace('-', '\\-')}[^]{0,160}`, 'g'))].map((m) => m[0]).slice(0, 6); r.count = r.hits.length; r.pic2 = await q.shot(n + '-results');
    const link = p.getByText(n, { exact: true }).first(); if (await link.count()) { await link.click().catch(() => {}); await p.waitForTimeout(12000); const it = red(await q.text()); r.invoice = { txn: (p.url().match(/txnId=(\d+)/) || [])[1], customer: (it.match(/Customer (.{0,60}?) (Customer email|Email)/) || [])[1], total: (it.match(/(Balance due|Total) \$?([\d,]+\.\d\d)/) || [])[0], text: it.slice(0, 900) }; r.pic3 = await q.shot(n + '-invoice'); }
    o.found[n] = r; save(); console.log(n, r.count, JSON.stringify(r.hits).slice(0, 300), r.invoice?.customer, r.invoice?.total); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
save(); console.log('END', o.cid, o.ERR || ''); await q.close(); process.exit(0);
