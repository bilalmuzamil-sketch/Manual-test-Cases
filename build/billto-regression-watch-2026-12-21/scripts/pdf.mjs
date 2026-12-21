import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,wp,wo,tag]=process.argv; const s=await boot(wp); const p=s.page;
await p.goto(`${BASE}/workorders/${wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
await p.setViewportSize({width:1600,height:1400}); await p.waitForTimeout(1000);
const R={};
const parts=await p.$$eval('[data-test-id^="invoice-"]',els=>els.map(e=>e.getAttribute('data-test-id')));
for(const k of ['invoice-summary-parts','invoice-summary-total']) if(parts.includes(k)) R[k]={sel:`[data-test-id="${k}"]`};
// part rows in the PARTS table of the preview
R.partsTable={sel:'[data-test-id="table_invoice_finance"]'};
await shotWithRects(p,EV+`/${tag}-finance.png`,R,2).catch(e=>console.log('shot err',e.message));
const [dl]=await Promise.all([p.waitForEvent('download',{timeout:30000}).catch(()=>null), p.click('[data-test-id="button_download_invoice"]')]);
if(dl){ const f=EV+`/${tag}-invoice.pdf`; await dl.saveAs(f); console.log('pdf',f); } else console.log('no download; log', s.log.slice(-5).join(';'));
await s.close();
