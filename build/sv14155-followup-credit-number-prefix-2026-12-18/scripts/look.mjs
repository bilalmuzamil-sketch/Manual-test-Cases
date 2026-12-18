// read-only: what number does each production/staging screen show for a credit / deposit. env ENV=prod|staging, CID, INV, CREDIT
import {start,EV,custTab,txIdByNumber} from '/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/scripts/lib.mjs';
const E=process.env; const s=await start('/tmp/qafu',{width:1600,height:1100},1); const p=s.page;
await custTab(s,'invoices');
const credTxt=await p.evaluate(()=>[...document.querySelectorAll('tr')].filter(r=>/Credit/i.test(r.innerText)&&/-\$|\(\$/.test(r.innerText)).map(r=>r.innerText.replace(/\s+/g,' ').slice(0,140)));
console.log('INVOICES TAB credit rows',JSON.stringify(credTxt));
await custTab(s,'deposits'); console.log('DEPOSITS TAB',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^="deposit_number_"]')].map(e=>e.innerText).slice(0,8))));
await custTab(s,'payments'); console.log('PAYMENTS TAB',(await p.locator('main').innerText().catch(()=>'')).replace(/\s+/g,' ').match(/Payments.{0,400}/)?.[0]);
await s.close();
