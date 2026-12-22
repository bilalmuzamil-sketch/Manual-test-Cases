import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const [,,wp,wo,cust,email]=process.argv; const s=await boot(wp); const p=s.page; const L=(...a)=>console.log(...a);
await p.goto(`${BASE}/customers/${cust}/contacts`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
const ed=(await s.ids()).filter(x=>/button_edit_contact_/.test(x)); L('edit buttons',ed.join(','));
await p.locator('[data-test-id^="button_edit_contact_"]').first().click(); await p.waitForTimeout(2500);
await p.fill('[data-test-id="input_email"]',email);
const cb=p.locator('[data-test-id="input_checkbox_has_portal_access"]'); L('portal access before',await cb.getAttribute('aria-checked'));
if((await cb.getAttribute('aria-checked'))!=='true'){ await cb.click(); await p.waitForTimeout(500); }
L('portal access after',await cb.getAttribute('aria-checked'));
const saveB=(await s.ids()).filter(x=>/save|confirm/i.test(x)); L('save ids',saveB.join(','));
await p.locator('[data-test-id="button_confirm_dialog"], [data-test-id="button_save"], [data-test-id="button_save_contact"]').first().click(); await p.waitForTimeout(4000);
L('log',s.log.filter(x=>!/sentry|touch|change-location/.test(x)).join(' ; '));
await p.goto(`${BASE}/workorders/${wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
L('send btn',await p.locator('[data-test-id="button_send_to_portal"]').count());
await p.click('[data-test-id="button_send_to_portal"]'); await p.waitForTimeout(2500);
L('dlg',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,800));
await p.screenshot({path:EV+'/'+(process.env.ENV==='prod'?'prod':'stg')+'-send-to-portal-dialog.png'});
await p.click('[data-test-id="button_confirm_dialog"]'); await p.waitForTimeout(5000);
L('log2',s.log.filter(x=>/approval/.test(x)).join(' ; ')); await s.close();
