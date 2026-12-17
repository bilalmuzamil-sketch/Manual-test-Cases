// mailtable.mjs — 17 Dec 2026: picture of what each test mailbox received, as a table that names each mailbox by its CONTACT NAME only (never an
// address — Rule 82, the QA lead's mailbox is never committed). Read the mail with the Gmail connector first, then describe it in a JSON spec:
// { "title": "Screenshot 3: …", "sub": "Staging portal …, mailbox read <date/time>. Email addresses are left out of this picture.",
//   "boxes": [ { "name": "BT-S16-3 Payer Contact", "rows": [["10:17:47", "New Invoice Ready - …: \"…\""]], "verdict": "…", "kind": "good|bad" } ] }
// An empty rows list prints "No email". Usage: node mailtable.mjs <spec.json> <out.png>
import { chromium } from '/home/user/Manual-test-Cases/build/bill-to/e2e/node_modules/playwright/index.mjs'; import fs from 'fs';
const [specF, out] = process.argv.slice(2); const S = JSON.parse(fs.readFileSync(specF, 'utf8'));
const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const box = (b) => { const c = b.kind === 'bad' ? '#c62828' : '#1b8a3a'; const rows = b.rows.length ? b.rows.map(([t, s]) => `<tr><td>${esc(t)}</td><td>${esc(s)}</td></tr>`).join('') : '<tr><td colspan=2><i>No email</i></td></tr>';
  return `<div class=box style="border-left:8px solid ${c}"><h2>${esc(b.name)}</h2><table><tr><th>Time (UTC)</th><th>Subject</th></tr>${rows}</table><div class=v style="color:${c}">${b.kind === 'bad' ? '✗' : '✓'} ${esc(b.verdict)}</div></div>`; };
const html = `<html><body style="font-family:Inter,Arial,sans-serif;background:#f6f7f9;margin:0;padding:28px"><style>h1{font-size:21px;margin:0 0 6px}p.sub{color:#555;font-size:14px;margin:0 0 18px}
.box{background:#fff;border:1px solid #ddd;border-radius:12px;padding:16px 24px;margin-bottom:16px}h2{font-size:16px;margin:0 0 8px}table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;padding:8px;border-bottom:1px solid #eee;vertical-align:top}th{color:#555;width:110px}.v{font-weight:700;font-size:15px;margin-top:10px}</style>
<h1>${esc(S.title)}</h1><p class=sub>${esc(S.sub)}</p>${S.boxes.map(box).join('')}</body></html>`;
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const p = await (await b.newContext({ viewport: { width: 1056, height: 400 }, deviceScaleFactor: 2 })).newPage();
await p.setContent(html); await p.screenshot({ path: out, fullPage: true }); await b.close(); console.log('mailtable', out);
