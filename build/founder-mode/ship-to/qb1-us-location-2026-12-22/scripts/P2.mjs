import {boot,obs,saveObs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const US='fa9c21cd-8dcb-433f-9823-0644aae803ea'; const SF=X+'/proof-state.json'; const S=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(S,null,1));
const vis=async sel=>p.evaluate(s=>[...document.querySelectorAll(s)].filter(e=>e.offsetParent).map(e=>((e.getAttribute('data-test-id')||'')+' = '+(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).slice(0,140)),sel);
try{
  for(let t=0;t<2;t++){ await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(5000); await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); const it=p.locator('.q-menu .q-item',{hasText:'Change Location'}).first(); const ml=(await it.innerText()).replace(/\s+/g,' '); if(/ZZAUTOTEST Ship To US/.test(ml)){ await p.keyboard.press('Escape'); break; } await it.click(); await p.waitForTimeout(2000); await p.getByText('ZZAUTOTEST Ship To US',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(7000); }
  await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/lines`); await p.waitForTimeout(8000);
  await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/finance`); await p.waitForTimeout(9000);
  S.finButtons=await vis('main button'); save();
  const big=p.locator('[data-test-id*=invoice i]:visible').filter({hasText:/Invoice/}).last(); S.bigLabel=await big.innerText().catch(()=>null); save();
  await big.click(); await p.waitForTimeout(4000);
  S.invoiceDialog=await vis('.q-dialog input, .q-dialog button, .q-dialog .q-checkbox, .q-dialog .q-toggle'); S.invoiceDialogText=(await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,1500); save();
  await H.shot(o,'p02-proof-create-invoice-dialog.png','Finance tab: after pressing the Create Invoice button (dialog, if any), before confirming');
  for(const cb of await p.locator('.q-dialog .q-checkbox, .q-dialog .q-toggle').all()){ const t=(await cb.innerText()).toLowerCase(); if(/email|send/.test(t) && (await cb.getAttribute('aria-checked'))==='true'){ await cb.click(); S.uncheck=(S.uncheck||[]).concat(t); } }
  const conf=p.locator('.q-dialog button').filter({hasText:/^(Create Invoice|Create|Confirm|Save|Yes)$/}).last(); if(await conf.count()){ S.confirmLabel=await conf.innerText(); await conf.click(); } await p.waitForTimeout(8000);
  S.afterInvoiceUrl=p.url(); save();
  const v=(await H.call('GET','/work-orders/view/'+S.wo,undefined,US)).body?.data; S.after={status:v.work_order?.status,invoice:v.work_order?.invoice_number||v.invoice?.number,total:v.work_order?.total,balance:v.invoice_balance,keys:Object.keys(v.work_order||{}).filter(k=>/invoice|quick|qb|sync|ship/i.test(k)).map(k=>k+'='+JSON.stringify(v.work_order[k]).slice(0,80))}; save();
  await H.shot(o,'p03-proof-after-invoice.png','After Create Invoice',{fullPage:true});
}catch(e){ S.err2=String(e).slice(0,400); save(); await H.shot(o,'p99-error.png','error').catch(()=>{}); }
console.log(JSON.stringify({finButtons:S.finButtons,bigLabel:S.bigLabel,reviewDialog:S.reviewDialog,afterReview:S.afterReview,invoiceDialog:S.invoiceDialog,invoiceDialogText:S.invoiceDialogText,uncheck:S.uncheck,confirmLabel:S.confirmLabel,after:S.after,err2:S.err2},null,1).slice(0,4000)); await H.b.browser.close();
