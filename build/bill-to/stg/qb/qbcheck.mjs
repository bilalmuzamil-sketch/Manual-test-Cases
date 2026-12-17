// qbcheck.mjs — 17 Dec 2026, Bill To run 62 QuickBooks tests on STAGING: is the QA lead's saved Intuit session (/tmp/intuit/qb-<WHICH>.json, default
// stg-1217) alive, and is it in "STAGING Canada"? The case's own check: search S2-42835 → an invoice for $316.05. No password is ever typed; if the
// Intuit sign-in page shows we stop and say so (L0822: judge by the page address, not by the company cookie). Pictures → /tmp/claude-0/stgqb/qbcheck/ (never committed).
import { qb } from '../../qbread.mjs'; import fs from 'fs';
const OUT = '/tmp/claude-0/stgqb/qbcheck'; fs.mkdirSync(OUT, { recursive: true });
const Q = await qb(OUT, 'STAGING Canada', process.env.QBWHICH || 'stg-1217'); const o = {};
try { const st = await Q.start(); o.start = { url: st.url.replace(/\?.*/, ''), cid: st.cid };
  const t = await Q.text(); o.signin = /accounts\.intuit\.com|sign-in/i.test(Q.p.url()) || /Enter your password|Let's get you in|verification code/i.test(t); await Q.shot('landing', 'landing');
  if (!o.signin) { const r = await Q.invoice('S2-42835', false, { searchTitle: 'QuickBooks search S2-42835' }); o.check = { found: r.found, customer: r.listCustomer, amount: r.listAmount }; }
} catch (e) { o.ERR = String(e).slice(0, 300); }
console.log(JSON.stringify(o)); await Q.close(); process.exit(0);
