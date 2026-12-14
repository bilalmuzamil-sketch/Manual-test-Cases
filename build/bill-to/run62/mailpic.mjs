// mailpic.mjs — 14 Dec 2026: picture of an email for a test result WITHOUT the mailbox address (Rule 82 / QA lead's address never committed): renders a
// saved HTML body (from Gmail get_thread, kept in /tmp/claude-0/mail/) under a header that names the recipient by its CONTACT NAME only.
// Usage: node mailpic.mjs <body.html> <out.png> "<subject>" "<to label>" "<received>"
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; const { chromium } = pkg;
const [body, out, subj, to, when] = process.argv.slice(2); const html = fs.readFileSync(body, 'utf8');
const head = `<div style="font-family:Arial;border-bottom:1px solid #ccc;padding:12px 20px;background:#f5f5f5"><div style="font-size:18px;font-weight:bold">${subj}</div><div>From: ShopView Customer Portal &lt;noreply@shopview.com&gt;</div><div>To: ${to}</div><div>Received: ${when}</div></div>`;
const b = await chromium.launch({ args: ['--no-sandbox'] }); const p = await (await b.newContext({ viewport: { width: 1000, height: 900 }, deviceScaleFactor: 2 })).newPage();
await p.setContent(html.replace(/<body>/, '<body>' + head)); await p.screenshot({ path: out, fullPage: true }); await b.close();
