// Copied 2026-12-09 from branch claude/test-execution-defects-cdrjsq (another session). Tool only: its comments are facts, not rules; this session follows only its own CLAUDE.md.
// b05_qb_pick.mjs — 9 Dec 2026, Bill To prep: the QA lead's Intuit session reaches 6 sandbox companies (QA 1 CA · QA 1 US · QA 2 CA · QA 2 US · Sandbox Company US f5a8 · STAGING Canada).
// Picks company PICK from the chooser (no password typed), records its company id, and searches its Customers list for qb1 Fort Worth's customer names. Session saved to /tmp/intuit/qb-billto-<slug>.json.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const PICK = process.env.PICK || 'QA 1 US'; const slug = PICK.toLowerCase().replace(/[^a-z0-9]+/g, '-'); const OUT = new URL(`./b05-${slug}/`, import.meta.url).pathname; process.env.ALLOWSIGNIN = '1';
const q = await qbStart(OUT, process.env.WHICH || 'billto'); const p = q.page; const o = { at: new Date().toISOString(), PICK };
const names = process.env.NAMES ? JSON.parse(process.env.NAMES) : ['A & J Truck & Trailer Repair', 'Adwin Ko', 'Abercrombie International Group', 'Benjamin Yeung'];
try { await p.goto('https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  await p.getByText(PICK, { exact: true }).first().click(); await p.waitForURL(/qbo\.intuit\.com\/app/, { timeout: 90000 }).catch(() => {}); await p.waitForTimeout(15000);
  o.url = p.url().replace(/[?#].*/, ''); o.onCompany = /qbo\.intuit\.com\/app/.test(p.url());
  const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; o.cid = dict['qbo.currentcompanyid'] || (p.url().match(/companyId=(\d+)/) || [])[1];
  if (o.onCompany) { fs.writeFileSync(`/tmp/intuit/qb-billto-${slug}.json`, JSON.stringify({ company: PICK, companyId: o.cid, cookies: dict })); fs.chmodSync(`/tmp/intuit/qb-billto-${slug}.json`, 0o600);
    await p.goto('https://sandbox.qbo.intuit.com/app/customers', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
    const t = await q.text(); o.listHas = names.map((n) => [n, t.includes(n)]); o.sample = (t.match(/Customers.{0,600}/) || [''])[0].slice(0, 600);
    const sb = p.locator('input[placeholder="Search"]').filter({ visible: true }).last(); o.search = [];
    for (const n of names) { try { await sb.fill(n); await p.waitForTimeout(4000); const tt = await q.text(); o.search.push([n, (tt.split(n).length - 1)]); } catch (e) { o.search.push([n, 'err ' + String(e).slice(0, 60)]); } }
    o.pic = await q.shot('customers'); }
  else o.page = (await q.text()).slice(0, 300);
} catch (e) { o.ERR = String(e).slice(0, 200); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await q.close(); process.exit(0);
