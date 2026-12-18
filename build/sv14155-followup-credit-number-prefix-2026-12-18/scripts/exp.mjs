import {start,custTab} from '/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/scripts/lib.mjs';
const s=await start('/tmp/qafu',{width:1600,height:1000},1); const p=s.page; const pid='4489d538-3bfa-4740-8da1-630f80fc267f';
await custTab(s,'payments'); await p.click(`[data-test-id="button_toggle_payment_expansion_${pid}"]`); await p.waitForTimeout(2500);
console.log((await p.locator('main').innerText()).replace(/\s+/g,' ').match(/\$140\.00.{0,600}/)?.[0]);
await s.close();
