// set (or clear) the IBS number on a customer through the Edit Customer dialog. args: companyId value
import {start,EV} from './lib.mjs';
const [,, cid, val]=process.argv; const s=await start(); const p=s.page;
await p.goto(`https://app.staging.shopview.com/customers/${cid}/invoices`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
await p.click('[data-test-id="button_edit_customer"]'); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1500);
const ids=(await s.ids()).filter(x=>/ibs/i.test(x)); console.log('ibs ids',ids.join(' | '));
const inp=await p.$('.q-dialog [data-test-id*="ibs" i] input, .q-dialog input[data-test-id*="ibs" i]'); if(!inp){ console.log('no ibs input'); console.log((await s.ids()).filter(x=>/input|button/.test(x)).join(' | ').slice(0,1500)); await s.close(); process.exit(1);}
console.log('was',JSON.stringify(await inp.inputValue())); await inp.fill(val||''); await p.waitForTimeout(500);
const btn=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/save/i}).last(); console.log('btn',await btn.innerText()); await btn.click(); await p.waitForTimeout(4000);
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
