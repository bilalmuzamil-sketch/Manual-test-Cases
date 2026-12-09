// Copied 2026-12-09 from branch claude/test-execution-defects-cdrjsq (another session). Tool only: its comments are facts, not rules; this session follows only its own CLAUDE.md.
// b14_qb_host_invoices.mjs — 9 Dec 2026: read a QuickBooks company's Invoices list (number · date · customer · amount) on either sign-in host.
// HOST=qbo (regular, qbo.intuit.com) or sandbox (sandbox.qbo.intuit.com); PICK = company name in "Choose your company"; WHICH = newest /tmp/intuit/qb-billto-<x>.json. No password typed. Read-only.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const HOST = process.env.HOST === 'qbo' ? 'https://qbo.intuit.com' : 'https://sandbox.qbo.intuit.com'; const PICK = process.env.PICK || 'CAN Staging';
const slug = (process.env.HOST === 'qbo' ? 'qbo-' : 'sbx-') + PICK.toLowerCase().replace(/[^a-z0-9]+/g, '-'); const OUT = new URL(`./b14-${slug}/`, import.meta.url).pathname; process.env.ALLOWSIGNIN = '1';
const q = await qbStart(OUT, process.env.WHICH || 'billto'); const p = q.page; const o = { at: new Date().toISOString(), host: HOST, PICK };
const red = (t) => t.replace(/Welcome, [^!]*!/g, 'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '<email>');
try { await p.goto(`${HOST}/login?deeplinkcompanyid=1`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  o.chooser = red(await q.text()).match(/QuickBooks Online (.*?) Use a different account/)?.[1] || null;
  await p.getByText(PICK, { exact: true }).first().click(); await p.waitForURL(/qbo\.intuit\.com\/app/, { timeout: 90000 }).catch(() => {}); await p.waitForTimeout(12000);
  const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; o.cid = dict['qbo.currentcompanyid'];
  o.company = (red(await q.text()).match(/Skip to Main Content (.{0,40}?) (B|C) Create/) || [])[1];
  fs.writeFileSync(`/tmp/intuit/qb-billto-${slug}.json`, JSON.stringify({ company: PICK, companyId: o.cid, host: HOST, cookies: dict })); fs.chmodSync(`/tmp/intuit/qb-billto-${slug}.json`, 0o600);
  await p.goto(`${HOST}/app/invoices`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(18000);
  const t = red(await q.text()); o.summary = (t.match(/Invoices (\$[\d,.]+Unpaid.{0,160})/) || [])[1];
  o.rows = [...t.matchAll(/(\d\d\/\d\d\/\d\d) ([A-Z]{1,3}\d*-\d{1,6}) (.{1,60}?) (-?\$[\d,]+\.\d\d)/g)].slice(0, 25).map((m) => [m[2], m[1], m[3], m[4]]);
  o.prefixes = Object.entries((t.match(/\b[A-Z]{1,3}\d*-\d{1,6}\b/g) || []).reduce((a, n) => { const k = n.split('-')[0]; a[k] = (a[k] || 0) + 1; return a; }, {})); o.allNums = [...new Set(t.match(new RegExp('\\b(' + (process.env.PFX || 'SMQ123|S4|S1|P4') + ')-\\d{1,6}\\b', 'g')) || [])].slice(0, 30); o.numRows = o.allNums.map((n) => { const k = t.indexOf(n + ' '); const pre = t.slice(Math.max(0, k - 12), k).match(/(\d\d\/\d\d\/\d\d) ?$/)?.[1]; const amt = t.slice(k, k + 140).match(/-?\$[\d,]+\.\d\d/)?.[0]; return [n, pre || '?', amt || '?']; });
  await q.shot('invoices');
} catch (e) { o.ERR = String(e).slice(0, 200); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await q.close(); process.exit(0);
