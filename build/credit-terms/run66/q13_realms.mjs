// q13_realms.mjs — 7 Dec 2026: read the company list (names + company ids) Intuit's consent screen offers the QA lead's session, WITHOUT choosing one ("No, thanks"
// is not pressed either; the page is just closed). Opened from Staging Lethbridge's own connect link (/tmp/intuit/leth-authurl.txt).
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q13/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {}; const net = [];
p.on('response', async (r) => { const u = r.url(); if (/appcenter\.intuit\.com\/.*(compan|realm|connect)/i.test(u) && /json/.test(r.headers()['content-type'] || '')) { try { const t = await r.text(); net.push([u.replace(/client_id=[^&]*/, 'client_id=…').slice(0, 140), t.slice(0, 3000)]); } catch {} } });
try { await p.goto(fs.readFileSync('/tmp/intuit/leth-authurl.txt', 'utf8').trim(), { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000);
  const cb = p.locator('[role=combobox]:visible, input:visible').first(); await cb.click().catch(() => {}); await p.waitForTimeout(2500);
  o.options = await p.evaluate(() => [...document.querySelectorAll('[role=option]')].map((e) => ({ t: e.innerText.trim(), attrs: [...e.attributes].map((a) => a.name + '=' + a.value.slice(0, 60)) })));
  o.pic = await q.shot('company-list'); } catch (e) { o.ERR = String(e).slice(0, 300); }
o.net = net; fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await q.close(); process.exit(0);
