// p75_po_probe.mjs — 4 Dec 2026, run 66: prove polib.mjs — a Net 30 vendor (Public API), New PO, receive it with Invoice Date Oct 5, 2026, open the vendor invoice (expect due Nov 4, 2026) and its edit window.
import { qaStart } from './qalib.mjs'; import { PO } from './polib.mjs'; import fs from 'fs';
const OUT = new URL('./p75/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {}; const T = String(Date.now() % 10000).padStart(4, '0'); const po = PO(s, OUT);
await p.goto(`https://${s.HOST}/parts/orders`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); });
const vn = `ZZ CT PO Probe ${T}`; o.v = await po.vendor(vn, 'Net 30'); await p.waitForTimeout(2000);
try { o.po = await po.newPO(vn, `ZZPN${T}`); o.rcv = await po.receive(vn, `ZZINV${T}`, '10/05/2026', 'probe'); o.fin = await po.finish(`ZZINV${T}`, '10/05/2026', 'probe'); o.vi = await po.openVI(`ZZINV${T}`, 'probe'); o.edit = await po.editOpen('probe'); } catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3500)); await s.close(); process.exit(0);
