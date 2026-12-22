import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const [,,target]=process.argv; const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const L=(...a)=>console.log(...a);
await p.goto(BASE+'/customers/ac451dff-502d-4852-9587-49fa0e73369e',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
L('url',p.url(),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,300)); L('ids',(await s.ids()).filter(x=>/edit|customer/i.test(x)).slice(0,15).join(' | '));
const eb=(await s.ids()).find(x=>/button_edit_customer|edit_customer/.test(x)); if(eb){ await p.click(`[data-test-id="${eb.split('«')[0]}"]`); await p.waitForTimeout(3000); }
L('dlg ids',(await s.ids()).filter(x=>/tax/i.test(x)).join(' | '));
const t=p.locator('[data-test-id*="tax"]').filter({hasNot:p.locator('xx')}); 
const sel=(await s.ids()).map(x=>x.split('«')[0]).find(x=>/select.*tax|tax.*select/i.test(x)); L('sel',sel);
if(sel&&target){ await p.click(`[data-test-id="${sel}"]`); await p.waitForTimeout(1200); const opts=await p.locator('.q-menu .q-item').allInnerTexts(); L('opts',JSON.stringify(opts.slice(0,20)));
  await p.locator('.q-menu .q-item').filter({hasText:new RegExp('^\\s*'+target.replace(/[+%]/g,m=>'\\'+m)+'\\s*$')}).first().click(); await p.waitForTimeout(800);
  L('val',await p.locator(`[data-test-id="${sel}"]`).inputValue().catch(()=>''), (await p.locator(`[data-test-id="${sel}"]`).locator('xpath=ancestor::label').innerText().catch(()=>'')).replace(/\s+/g,' ').slice(0,80));
  await p.screenshot({path:EV+'/prod-customer-tax-'+target.replace(/\W/g,'')+'.png'});
  await p.locator('[data-test-id="button_confirm_dialog"], [data-test-id="button_save_customer"]').first().click(); await p.waitForTimeout(4000); L('log',s.log.filter(x=>/customer|compan/.test(x)).join(' ; ')); }
await s.close();
