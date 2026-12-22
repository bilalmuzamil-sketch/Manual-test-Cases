import { hiDpi, APP, ver } from './lib.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22/_deployment-check';
const { browser, page } = await hiDpi('/customers');
await page.goto(APP+'/customers'); await page.waitForTimeout(7000);
const v=await ver(page); const at=new Date().toISOString();
await page.screenshot({path:OUT+'/01-customers-list.png'});
// open New Customer and look for a Ship To field
let dialogText='';
try{ await page.getByRole('button',{name:/New Customer/i}).first().click(); await page.waitForTimeout(4000); dialogText=await page.evaluate(()=>{const d=document.querySelector('.q-dialog'); return d?d.innerText:'';}); await page.screenshot({path:OUT+'/02-new-customer-window.png'}); }catch(e){ dialogText='ERR '+e; }
const res={at, version:v, newCustomerHasShipTo:/Ship To/.test(dialogText), newCustomerHasBillInvoicesTo:/Bill Invoices To/.test(dialogText), dialogStart:dialogText.replace(/\s+/g,' ').slice(0,400)};
fs.writeFileSync(OUT+'/deployment-check.json', JSON.stringify(res,null,1)); console.log(JSON.stringify(res));
await browser.close();
