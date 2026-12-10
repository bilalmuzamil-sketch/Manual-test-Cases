// mailpic.mjs — 10 Dec 2026: render a received invoice email (read with the Gmail connector) as an evidence picture: date, subject, To, attachments.
// The QA lead's mailbox name is shown as "qa-lead" (the plus-tag stays visible); never committed with the real address. Usage: node mailpic.mjs <json>
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; const { chromium } = pkg;
const J = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const esc = (x) => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const br = await chromium.launch(); const pg = await (await br.newContext({ viewport: { width: 1440, height: 300 }, deviceScaleFactor: 2 })).newPage();
for (const m of J) { const html = `<html><body style="font-family:Inter,Arial;margin:0;background:#f5f6f8"><div style="background:#1f2937;color:#fff;padding:14px 22px;font-size:20px">Screenshot ${m.n}: ${esc(m.title)}</div><div style="padding:18px 22px;font:16px Arial">
 <div style="background:#fff;border:1px solid #ccc;padding:14px;line-height:1.8"><b>Received</b> ${esc(m.date)} (UTC) · <b>From</b> Iron Ridge Truck &amp; Trailer Repair &lt;reply@shopview.com&gt;<br><b>Subject</b> ${esc(m.subject)}<br>
 <b>To</b> <span style="background:#d1fadf;outline:2px solid #16a34a;padding:0 4px">${m.to.map(esc).join(' · ')}</span><br><b>Attachments</b> <span style="background:#d1fadf;outline:2px solid #16a34a;padding:0 4px">${m.att.map(esc).join(' · ')}</span></div>
 <div style="margin-top:10px;color:#555;font-size:14px">${esc(m.note || '')}</div></div></body></html>`;
  await pg.setViewportSize({ width: 1440, height: 300 }); await pg.setContent(html); await pg.screenshot({ path: m.file, fullPage: true }); }
await br.close();
