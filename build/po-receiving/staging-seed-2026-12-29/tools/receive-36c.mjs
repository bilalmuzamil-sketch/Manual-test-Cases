// PR-INV-036 control: receives PO I2-1731 (1 PR-INV-36 Filter, $8.00) on vendor invoice PR-INV-36-C as PR-INV-36 Tester, then pictures its row.
// node receive-36c.mjs --dry   shows the receive screen and the list, saves nothing in the app
// node receive-36c.mjs         receives; only between 12:00 and 14:00 location time (America/Edmonton is UTC-6 in this app: 18:00 to 20:00 UTC)
import { runCase } from './caselib.mjs'; import { uiReceive } from './shot.mjs'; import * as S from './seedlib.mjs'; import fs from 'fs';
const dry=process.argv.includes('--dry'), PO='279d0683-74cc-4eba-b46a-4fdeb01bb6c1', INV='PR-INV-36-C', SP='/tmp/claude-0/s/009377708766/scratchpad/pr29/';
const hh=+new Intl.DateTimeFormat('en-US',{timeZone:'America/Edmonton',hour:'numeric',hourCycle:'h23'}).format(new Date());
if(!dry&&(hh<12||hh>=14)){ console.log('STOP: location time is not 12:00 to 14:00, now hour',hh); process.exit(1); }
await S.sess(); const o=await S.orderView(PO); const left=Number(o.items?.[0]?.quantity_remaining||0), d=await S.deliveries(INV); console.log('PO',o.order_number,'left',left,'invoices with this number',d.length);
const LIST='/parts/deliveries?search=PR-INV-36';
await runCase('PR-INV-036',async c=>{ const p=c.page;
 if(dry){ await c.go(`/order/${PO}?receive=1`,6000); console.log((await c.text()).slice(0,600)); for(const s of [`input_invoice_${PO}`,`date_input_invoice_date_${PO}`,`button_receive_po_${PO}`]) console.log(s,await p.locator(`[data-test-id=${s}]`).count()); await p.screenshot({path:SP+'dry-receive.png'}); await c.go(LIST,4000); console.log((await c.text()).slice(0,900)); await p.screenshot({path:SP+'dry-list.png'}); return; }
 if(left===1&&!d.length){ const r=await uiReceive(p,PO,INV,{note:'ZZAUTOTEST'}); console.log(new Date().toISOString(),JSON.stringify(r).slice(0,900)); if(!r.ok) throw new Error('not received'); const F=new URL('./recs.json',import.meta.url); const R=JSON.parse(fs.readFileSync(F)); R.inv36c={receivedAt:new Date().toISOString()}; fs.writeFileSync(F,JSON.stringify(R,null,1)); }
 await c.go(LIST,5000); await p.getByText(INV,{exact:true}).first().waitFor({timeout:15000}); console.log((await c.text()).slice(0,900)); await c.snap('vendor-invoices-PR-INV-36-C','Vendor Invoices searched for PR-INV-36: PR-INV-36-C (I2-1731) with Date Received, Invoice Date and Due Date'); });
