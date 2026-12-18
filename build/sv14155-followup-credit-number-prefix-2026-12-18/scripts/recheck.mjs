// read-only recheck of every screen named in SV-14463 (production)
import {start,custTab,txIdByNumber} from '/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/scripts/lib.mjs';
const s=await start('/tmp/qafu',{width:1600,height:1000},1); const p=s.page; const pid='4489d538-3bfa-4740-8da1-630f80fc267f';
console.log('build',await p.evaluate(()=>document.querySelector('meta[name="app-version"]')?.content),'header',(await p.locator('[data-test-id="profile_menu_button"]').innerText().catch(()=>'?')).replace(/\s+/g,' '));
await custTab(s,'invoices'); const a=(await p.locator('main').innerText()).match(/CM\d*-44\d\d/g); console.log('3a Invoices (Open only ON):',JSON.stringify(a));
await p.click('[data-test-id="toggle_filter_open_invoices"]'); await p.waitForTimeout(3000); console.log('3b Invoices (Open only OFF):',JSON.stringify((await p.locator('main').innerText()).match(/CM\d*-44\d\d/g)));
await custTab(s,'payments'); const rows=await p.$$eval('[data-test-id^="row_payment_"]',els=>els.map(e=>e.innerText.replace(/\s+/g,' ')));console.log('payments rows',JSON.stringify(rows));
await p.click(`[data-test-id="button_toggle_payment_expansion_${pid}"]`); await p.waitForTimeout(2500); console.log('4 Payments opened row:',JSON.stringify((await p.locator('main').innerText()).match(/CM\d*-44\d\d/g)));
await p.click(`[data-test-id="button_remove_payment_${pid}"]`); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1200);
console.log('5 Reverse window:',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').match(/Deposits and credits given back.{0,80}/)?.[0]); await p.click('[data-test-id="button_cancel_dialog"]'); await p.waitForTimeout(1000);
await custTab(s,'invoices'); const inv=await txIdByNumber(s,'S1-2056'); await p.click(`[data-test-id="checkbox_transaction_${inv}"]`); await p.waitForTimeout(500); await p.click('[data-test-id="button_new_payment"]'); await p.waitForSelector('[data-test-id="button_make_payment"]',{timeout:20000}); await p.waitForTimeout(2000);
console.log('6 New Payment window:',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').match(/(Deposit|Credit) [A-Z]+\d*-\d+/g)); await p.click('[data-test-id="button_close_payment_dialog"]'); await p.waitForTimeout(1000);
await custTab(s,'deposits'); console.log('7 Deposits tab:',JSON.stringify(await p.$$eval('[data-test-id^="deposit_number_"]',els=>els.map(e=>e.innerText))));
await s.close();
