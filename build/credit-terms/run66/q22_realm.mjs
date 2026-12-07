// q22_realm.mjs — 7 Dec 2026: learn the company id (realmId) of sandbox "STAGING Canada" from Intuit's consent screen (opened from Staging Lethbridge's own connect
// link), WITHOUT connecting anything: the return to app.staging.shopview.com is aborted and no final "Connect" is pressed. Then open the sandbox company with the
// developer portal's own link form  sandbox.qbo.intuit.com/login?deeplinkcompanyid=<id>.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q22/', import.meta.url).pathname; const q = await qbStart(OUT, 'stgcan'); const p = q.page; const o = { reqs: [] }; const CO = process.env.COMPANY || 'STAGING Canada';
await p.context().route(/^https:\/\/(app|api)\.staging\.shopview\.com\//, (r) => { o.blockedReturn = r.request().url().replace(/code=[^&]*/, 'code=…').slice(0, 200); r.abort(); });
p.on('request', (r) => { const u = r.url(); if (/intuit\.com/.test(u) && /realm|company|consent|authoriz|grant|connect/i.test(u + (r.postData() || ''))) o.reqs.push([r.method(), u.replace(/client_id=[^&]*/, 'client_id=…').slice(0, 220), (r.postData() || '').slice(0, 400)]); });
try { await p.goto(fs.readFileSync('/tmp/intuit/leth-authurl.txt', 'utf8').trim(), { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000);
  const cb = p.locator('[role=combobox]:visible, input:visible').first(); await cb.click(); await p.waitForTimeout(2000); await p.getByRole('option', { name: new RegExp('^\\s*' + CO + '\\s*$') }).first().click(); await p.waitForTimeout(2500); o.pic1 = await q.shot('picked');
  await p.getByRole('button', { name: /^Next$/ }).click(); await p.waitForTimeout(15000); o.after = { url: p.url().replace(/client_id=[^&]*/, 'client_id=…').slice(0, 300), text: (await q.text()).slice(0, 700) }; o.pic2 = await q.shot('after-next');
  const m = JSON.stringify(o).match(/realm[_ ]?[Ii]d["=:\\]+\s*"?(\d{10,})/); o.realm = m ? m[1] : null;
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await q.close(); process.exit(0);
