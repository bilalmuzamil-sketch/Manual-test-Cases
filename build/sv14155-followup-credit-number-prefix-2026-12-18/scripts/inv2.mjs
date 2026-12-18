import {start,custTab} from '/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/scripts/lib.mjs';
const s=await start('/tmp/qafu',{width:1600,height:1000},1); const p=s.page;
await custTab(s,'invoices'); console.log('toggles',(await s.ids()).filter(x=>/toggle|open|filter/i.test(x)).join(' | '));
const tg=await p.$('[data-test-id*="open" i]'); if(tg){ await tg.click(); await p.waitForTimeout(3000); }
console.log((await p.locator('main').innerText()).replace(/\s+/g,' ').match(/CM\d*-44\d\d[^$]{0,60}/g));
await s.close();
