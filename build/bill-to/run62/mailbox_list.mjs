// mailbox_list.mjs — 20 Dec 2026: picture of WHAT A CONTACT'S MAILBOX GOT in a time window (read with the Gmail connector), for a test result whose
// claim is "no such email": names the contact only, never the mailbox address (Rule 82). Input JSON:
// {"title": "...", "contact": "BT-S16-3 Fleet Contact", "window": "20 Dec 2026, 00:00 to 00:14 UTC", "rows": [{"time": "00:00:58", "subject": "...", "about": "..."}], "note": "..."}
// Usage: node mailbox_list.mjs <in.json> <out.png>
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; const { chromium } = pkg;
const [inp, out] = process.argv.slice(2); const J = JSON.parse(fs.readFileSync(inp, 'utf8'));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const rows = J.rows.length ? J.rows.map((r) => `<tr><td>${esc(r.time)}</td><td>${esc(r.subject)}</td><td>${esc(r.about)}</td></tr>`).join('') : '<tr><td colspan="3"><i>No email at all in this window</i></td></tr>';
const html = `<html><body style="font-family:Arial;margin:24px;color:#222"><div style="font-size:20px;font-weight:bold">${esc(J.title)}</div>
<div style="margin:6px 0 14px">Mailbox of <b>${esc(J.contact)}</b> — every email received ${esc(J.window)} (read with the mail connector; the address is not shown)</div>
<table style="border-collapse:collapse;width:100%" border="1" cellpadding="8"><tr style="background:#eee"><th>Received (UTC)</th><th>Subject</th><th>What it is</th></tr>${rows}</table>
${J.note ? `<div style="margin-top:14px">${esc(J.note)}</div>` : ''}</body></html>`;
const b = await chromium.launch({ args: ['--no-sandbox'] }); const p = await (await b.newContext({ viewport: { width: 1000, height: 400 }, deviceScaleFactor: 2 })).newPage();
await p.setContent(html); await p.screenshot({ path: out, fullPage: true }); await b.close();
