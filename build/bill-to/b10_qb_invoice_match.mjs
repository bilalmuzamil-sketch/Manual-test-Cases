// b10_qb_invoice_match.mjs — 9 Dec 2026, Bill To prep (QA lead's method: match an ALREADY-exported record's number + amount, never export a new one).
// Opens QuickBooks company PICK via the chooser (no password), reads its Invoices list and reports which qb1 Fort Worth invoice numbers (S3-…, P3-…, S12289-…) appear, with amounts. Read-only.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const PICK = process.env.PICK || 'QA 1 CA'; const slug = PICK.toLowerCase().replace(/[^a-z0-9]+/g, '-'); const OUT = new URL(`./b10-${slug}/`, import.meta.url).pathname; process.env.ALLOWSIGNIN = '1';
const q = await qbStart(OUT, process.env.WHICH || 'billto'); const p = q.page; const o = { at: new Date().toISOString(), PICK };
try { await p.goto('https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  if (!/qbo\.intuit\.com\/app/.test(p.url())) { await p.getByText(PICK, { exact: true }).first().click(); await p.waitForURL(/qbo\.intuit\.com\/app/, { timeout: 90000 }).catch(() => {}); await p.waitForTimeout(12000); }
  const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; o.cid = dict['qbo.currentcompanyid'];
  o.company = ((await q.text()).match(/Skip to Main Content (.{0,40}?) (B|C) Create/) || [])[1];
  fs.writeFileSync(`/tmp/intuit/qb-billto-${slug}.json`, JSON.stringify({ company: PICK, companyId: o.cid, cookies: dict })); fs.chmodSync(`/tmp/intuit/qb-billto-${slug}.json`, 0o600);
  await p.goto('https://sandbox.qbo.intuit.com/app/invoices', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(18000);
  const t = await q.text(); o.numbers = [...new Set((t.match(/\b(S3|P3|S12289|S2|S\d|P\d)-\d{2,6}\b/g) || []))].slice(0, 40); o.prefixes = [...new Set(o.numbers.map(n => n.split('-')[0]))];
  o.snip = t.replace(/Welcome, [^!]*!/g,'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>').slice(0, 900); o.pic = await q.shot('invoices'); o.rows = [...t.matchAll(/\b((?:S3|P3|S12289)-\d{2,6})\b(.{0,120}?)\$([\d,]+\.\d\d)/g)].slice(0, 15).map(m => [m[1], m[3]]);
} catch (e) { o.ERR = String(e).slice(0, 200); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await q.close(); process.exit(0);
