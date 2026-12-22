import { open, ST, OUT } from './B.mjs'; import fs from 'fs';
const key=process.argv[2]; const B=await open(); const p=B.page; const out={key};
const txt=async()=>p.evaluate(()=>document.body.innerText.replace(/\s+/g,' '));
const ids=async(sel='button,input,textarea,[role=tab],a')=>p.evaluate((sel)=>[...document.querySelectorAll(sel)].filter(e=>e.offsetParent).map(e=>[e.tagName,e.getAttribute('data-test-id'),e.getAttribute('aria-label'),(e.innerText||e.value||'').replace(/\s+/g,' ').trim().slice(0,30)].join('|')).slice(0,140),sel);
try{
 out.loc=await B.toHD();
 if(key==='10005787'){ const W=ST[key].records.wos.A; out.bar=await B.as(key); await B.go(`/workorders/${W.id}`,7000); out.text=(await txt()).slice(0,700);
   await B.snap(key,'02-customer-card','Work order '+W.number+' for ST-S-10005787 Customer: the customer card at the left (Customer, Contact, Phone, Authorizer, Bill To) as it shows before Ship To; today it has no expand control'); }
 if(key==='10005789'){ out.bar=await B.as(key); await B.go('/reports/sales-tax/invoices?range=custom&range=2026-12-01&range=2026-12-22',9000); out.url1=p.url(); out.ids=await ids();
   const s=p.locator('input[placeholder*="Search" i], input[aria-label*="Search" i]').filter({hasNot:p.locator('[placeholder^="Search customers"]')}); out.nSearch=await s.count();
   await p.locator('[data-test-id=page_search_toggle]').first().click(); await p.waitForTimeout(1200); const box=p.locator('input:focus, [data-test-id*=page_search] input, input[placeholder*="Search" i]:visible').last(); out.nBox=await box.count(); await box.fill('ST-S-10005789'); await p.waitForTimeout(5000);
   out.text=(await txt()).slice(0,2200); await B.snap(key,'02-sales-tax-report','Reports → Sales Tax, Invoices tab, date range 12/01/2026 to 12/22/2026, searched for ST-S-10005789: the two paid invoices of ST-S-10005789 Customer (S2-48473 and S2-48474, paid in cash 12:01 UTC), before Ship To');
   const [dl]=await Promise.all([p.waitForEvent('download',{timeout:60000}).catch(e=>null), p.locator('[data-test-id=export_sales_tax_report]').first().click()]);
   if(dl){ const fn=dl.suggestedFilename(); const dest=`${OUT}/${key}/03-sales-tax-export-${fn}`; await dl.saveAs(dest); out.export={file:`${key}/03-sales-tax-export-${fn}`, at:new Date().toISOString(), bytes:fs.statSync(dest).size}; } else { await p.waitForTimeout(4000); out.exportText=(await txt()).slice(0,500); }
 }
 if(key==='10005797'){ const R=ST[key].records; out.bar=await B.as(key); await B.go(`/customers/${R.company_id}/vehicles`,7000); await p.locator('text=ST-S-10005797 Unit').first().click(); await p.waitForTimeout(7000); await B.dismiss(); out.assetUrl=p.url(); out.ids=await ids('button');
   const ed=p.locator('main button:has(i:text-matches("^edit")), main button[aria-label*="Edit" i], main [data-test-id*="edit" i]').first(); out.nEdit=await ed.count();
   await B.snap(key,'01-asset-page','Asset ST-S-10005797 Unit page for ST-S-10005797 Customer');
   await ed.click(); await p.waitForTimeout(3000); out.dlg=(await p.evaluate(()=>document.querySelector('.q-dialog')?.innerText.replace(/\s+/g,' ')))?.slice(0,600);
   const notes=p.locator('.q-dialog textarea, .q-dialog [data-test-id$=notes] textarea, .q-dialog [data-test-id$=notes]').first(); await notes.fill('ST-S-10005797 change'); await p.waitForTimeout(800);
   await B.snap(key,'01b-edit-asset-notes-typed','Edit Asset window with "ST-S-10005797 change" typed in Notes, not saved');
   await p.locator('.q-dialog [data-test-id$=close_dialog]').first().click(); await p.waitForTimeout(2500);
   out.after=(await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,600);
   await B.snap(key,'02-edit-asset-after-close','What happens right after clicking the close X of Edit Asset with unsaved Notes, before Ship To');
   // leave nothing saved: if a confirm dialog is up, choose the option that discards
   const disc=p.locator('.q-dialog button:has-text("Discard"), .q-dialog button:has-text("Leave"), .q-dialog button:has-text("Yes"), .q-dialog button:has-text("Close")'); out.nDisc=await disc.count(); if(out.nDisc){ out.discLabel=await disc.first().innerText(); await disc.first().click(); await p.waitForTimeout(2000); }
   const v=await B.fetch('GET',`/api/vehicles/view/${R.vehicle_id}`); out.notesAfter=v.body?.data?.notes ?? v.body?.data?.vehicle?.notes ?? ('status '+v.status);
   // 10005595 look: New Customer with no Country and a Canadian postal code (same rights: Customers View + Create & Edit)
   await B.go('/customers',6000); await p.locator('button:has-text("New Customer")').first().click(); await p.waitForTimeout(3000);
   await p.locator('[data-test-id=input_customer_name]').fill('ST-S-10005595 Shop'); await p.locator('[data-test-id=input_customer_postal_code]').fill('T2G 0P6');
   const cs=p.locator('[data-test-id=select_country]'); const field=cs.locator('xpath=ancestor::label[1]');
   out.clearIcon=await field.locator('i:text("cancel"), .q-field__focusable-action').count();
   if(out.clearIcon){ await field.locator('i:text("cancel"), .q-field__focusable-action').first().click(); await p.waitForTimeout(800); }
   out.countryAfterClear=(await field.innerText()).replace(/\s+/g,' ');
   const snapKey='10005595'; await B.snap(snapKey,'01-new-customer-no-country','New Customer window as ST-S-10005797 Tester (Customers → View and Create & Edit): name ST-S-10005595 Shop, postal code T2G 0P6, Country '+(out.clearIcon?'cleared with its clear icon':'has no clear icon'));
   await p.locator('.q-dialog button:has-text("Save")').first().click(); await p.waitForTimeout(4000);
   out.afterSave=(await txt()).slice(0,500); out.dialogOpen=await p.locator('.q-dialog').count();
   await B.snap(snapKey,'02-after-save','Right after clicking Save in New Customer with no Country');
   const f=await B.fetch('GET','/api/customers?search=ST-S-10005595&limit=10'); out.saved=(f.body?.data?.collection||[]).map(c=>({id:c.id,name:c.name,country:c.country_code??c.country,postal:c.postal_code}));
 }
 if(key==='10005776'){ out.bar=await B.as(key); await B.go('/accounting/sales/invoices',9000); out.ids=await ids(); out.list=(await txt()).slice(0,1200);
   const s=p.locator('main input[type=search], main input[placeholder*="Search" i]').first(); if(await s.count()){ await s.fill('48476'); await p.waitForTimeout(4000); }
   const row=p.locator('text=/48476/').first(); out.nRow=await row.count(); if(out.nRow){ await row.click(); await p.waitForTimeout(7000); }
   out.url=p.url(); out.text=(await txt()).slice(0,1500);
   await B.snap(key,'02-accountinghub-invoice','AccountingHub → Sales → Invoices: invoice S2-48476 for ST-S-10005776 Customer (one $100.00 line), before Ship To',{full:true}); }
 if(key==='10005772'){ await B.go('/reports/unexported-items',9000);
   if(!/Heavy Duty/.test(await p.locator('[data-test-id=profile_menu_button]').first().innerText())){ await p.locator('[data-test-id=profile_menu_button]').first().click(); await p.waitForTimeout(1500); out.menu=(await p.evaluate(()=>[...document.querySelectorAll('.q-menu')].map(m=>m.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,500);
     const sel=p.locator('.q-menu [data-test-id$=location], .q-menu label:has-text("Location"), .q-menu .q-select').first(); if(await sel.count()){ await sel.click(); await p.waitForTimeout(1200); }
     const opt=p.locator('.q-menu .q-item:has-text("Staging Heavy Duty - 9919")').first(); out.nOpt=await opt.count(); if(out.nOpt){ await opt.click(); await p.waitForTimeout(6000); } await B.go('/reports/unexported-items',8000); }
   out.locLabel=(await p.locator('[data-test-id=profile_menu_button]').first().innerText()).replace(/\s+/g,' '); out.ids=await ids('input,button,[role=tab]'); out.text=(await txt()).slice(0,1500);
   await B.snap(key,'01-unexported-items','Reports → QB Unexported at Staging Heavy Duty - 9919, as the staging admin, about 45 minutes after invoice S2-48482 was made (11:22:43 UTC): S2-48482 is not listed');
   const s=p.locator('main input').first(); if(await s.count()){ await s.fill('S2-48482'); await p.waitForTimeout(4000); out.searchText=(await txt()).slice(0,800); await B.snap(key,'01b-unexported-items-search','Reports → Unexported Items searched for S2-48482: nothing listed'); } }
}catch(e){ out.err=String(e).slice(0,500); try{ await p.screenshot({path:`err-${key}.png`}); out.errText=(await txt()).slice(0,600);}catch{} }
finally{ fs.writeFileSync(`s3-${key}.json`,JSON.stringify(out,null,1)); await B.close(); }
console.log(JSON.stringify(out).slice(0,3500));
