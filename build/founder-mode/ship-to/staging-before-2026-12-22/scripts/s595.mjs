import { open, ST } from './B.mjs'; import fs from 'fs';
const B=await open(); const p=B.page; const out={}; const R=ST['10005797'].records;
try{
 await B.go('/dashboard',3000); out.bar=await B.bar();
 const vl=await B.fetch('GET',`/api/vehicles?company_id=${R.company_id}`); out.asset797=(vl.body?.data?.collection||[]).filter(v=>v.unit==='ST-S-10005797 Unit').map(v=>({id:v.id,notes:v.notes}));
 await B.go('/customers',6000); await p.locator('button:has-text("New Customer")').first().click(); await p.waitForTimeout(3000);
 await p.locator('[data-test-id=input_customer_name]').fill('ST-S-10005595 Shop'); await p.locator('[data-test-id=input_customer_postal_code]').fill('T2G 0P6');
 const field=p.locator('[data-test-id=select_country]').locator('xpath=ancestor::label[1]'); await field.hover(); await p.waitForTimeout(600);
 const clr=field.locator('i[aria-label="Clear"]'); out.clr=await clr.count(); if(out.clr){ await clr.first().evaluate(e=>{ e.dispatchEvent(new MouseEvent('mousedown',{bubbles:true})); e.click(); }); await p.waitForTimeout(800); }
 out.countryAfterClear=(await field.innerText()).replace(/\s+/g,' ');
 await B.snap('10005595','01-new-customer-no-country','New Customer window as ST-S-10005797 Tester (Customers → View and Customers → Create & Edit): name ST-S-10005595 Shop, ZIP/Postal Code T2G 0P6, Country cleared with its Clear icon, before Save');
 await p.locator('.q-dialog button:has-text("Save")').first().click(); await p.waitForTimeout(4500);
 out.dialogOpen=await p.locator('.q-dialog').count(); out.dlgText=(await p.evaluate(()=>[...document.querySelectorAll('.q-dialog, .q-notification')].map(d=>d.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,700); out.url=p.url();
 await B.snap('10005595','02-after-save','Right after clicking Save in New Customer with Country cleared');
 const f=await B.fetch('GET','/api/customers?search=ST-S-10005595&limit=10'); out.saved=(f.body?.data?.collection||[]).map(c=>({id:c.id,name:c.name,country:c.country_code??c.country,postal:c.postal_code}));
 if(out.saved.length){ const v=await B.fetch('GET','/api/customers/view/'+out.saved[0].id); const co=v.body?.data?.company||v.body?.data; out.savedDetail={country_code:co?.country_code,postal_code:co?.postal_code,state:co?.state_or_province}; }
}catch(e){ out.err=String(e).slice(0,400); try{ await p.screenshot({path:'err-595.png'}); }catch{} }
finally{ fs.writeFileSync('s595.json',JSON.stringify(out,null,1)); fs.appendFileSync('/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22/SEED-LOG.jsonl', JSON.stringify({t:new Date().toISOString(),op:'look-10005595-new-customer-no-country',...out})+'\n'); await B.close(); }
console.log(JSON.stringify(out).slice(0,2500));
