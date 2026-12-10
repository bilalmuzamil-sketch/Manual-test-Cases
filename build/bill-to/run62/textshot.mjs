// textshot.mjs — 10 Dec 2026: picture of a small text file (e.g. IBS batch_export.csv) with chosen lines highlighted; prints the 2x boxes of those lines.
// Usage: node textshot.mjs <file> <out.png> <label> <regex of lines to box>
import { createRequire } from 'module'; import fs from 'fs'; const { chromium } = createRequire(import.meta.url)('playwright');
const [file, out, label, re] = process.argv.slice(2); const lines = fs.readFileSync(file, 'utf8').replace(/\r/g, '').split('\n').filter((l, i, a) => l || i < a.length - 1); const R = new RegExp(re);
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); const html = `<html><body style="margin:14px;font:15px monospace;background:#fff"><div style="font:13px Arial;color:#555;margin-bottom:8px">${esc(label)}</div>` + lines.map((l, i) => `<div id="l${i}" style="padding:2px 6px;white-space:pre;${R.test(l) ? 'background:#fff3cd' : ''}">${esc(l) || '&nbsp;'}</div>`).join('') + '</body></html>';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 80 + 24 * lines.length }, deviceScaleFactor: 2 }); await p.setContent(html); const boxes = [];
for (let i = 0; i < lines.length; i++) if (R.test(lines[i])) { const bb = await p.locator('#l' + i).boundingBox(); boxes.push([bb.x * 2, bb.y * 2, 620 * 2, bb.height * 2].map(Math.round)); }
await p.screenshot({ path: out }); await b.close(); console.log(JSON.stringify(boxes));
