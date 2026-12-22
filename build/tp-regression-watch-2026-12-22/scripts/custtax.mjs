import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const [,,target]=process.argv; const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const L=(...a)=>console.log(...a);
await p.goto(BASE+'/customers/ac451dff-502d-4852-9587-49fa0e73369e/work-orders',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
await p.click('[data-test-id="button_edit_customer"]'); await p.waitForTimeout(3000);
const ids=(await s.ids()); L('tax ids',ids.filter(x=>/tax/i.test(x)).join(' | '));
const sel=ids.map(x=>x.split('«')[0]).find(x=>/select.*tax|tax.*select/i.test(x)&&!/exempt/i.test(x)); L('sel',sel, ids.find(x=>x.startsWith(sel)), 'current:', (await p.locator('[data-test-id="'+sel+'"]').locator('xpath=ancestor::label').innerText().catch(()=>'?')).replace(/\s+/g,' '));
if(sel&&target){ await p.click(`[data-test-id="${sel}"]`); await p.waitForTimeout(1200); const opts=(await p.locator('.q-menu .q-item').allInnerTexts()).map(x=>x.trim()); L('opts',JSON.stringify(opts));
  const i=opts.findIndex(o=>o===target); if(i<0) throw new Error('no option'); await p.locator('.q-menu .q-item').nth(i).click(); await p.waitForTimeout(800);
  L('now',(await s.ids()).find(x=>x.startsWith(sel)));
  await p.screenshot({path:EV+'/prod-customer-tax-'+target.replace(/\W/g,'')+'.png'});
  await p.locator('.q-dialog button').filter({hasText:/^\s*Save\s*$/}).first().click(); await p.waitForTimeout(4000); L('log',s.log.filter(x=>!/sentry|touch|change-location|collect/.test(x)).join(' ; ')); }
await s.close();
