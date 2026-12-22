import {boot,obs,saveObs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const LOC='b3c8c820-f815-4cf1-8938-10956c5ee71a'; const SF=X+'/sd-state.json'; const S=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(S,null,1));
const dlgText=async()=>(await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,1500);
try{
  for(let t=0;t<2;t++){ await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(5000); await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); const it=p.locator('.q-menu .q-item',{hasText:'Change Location'}).first(); const ml=(await it.innerText()).replace(/\s+/g,' '); if(/South Dallas/.test(ml)){ await p.keyboard.press('Escape'); break; } await it.click(); await p.waitForTimeout(2000); await p.getByText(/South Dallas Service Cent/).locator('visible=true').last().click(); await p.waitForTimeout(7000); }
  S.unexportedBeforeCredit=((await H.call('GET','/bookkeeping/unexported-items?limit=50',undefined,LOC)).body?.data?.collection||[]).map(i=>[i.number,i.typeLabel,i.customer,i.errorMessage]); save();
  await p.goto('https://qb1.qa.shopview.com/reports/unexported-items'); await p.waitForTimeout(8000); S.unexpUrl=p.url(); await H.shot(o,'a03-sd-unexported-items-after-invoice.png','South Dallas Service Center: Reports → Unexported Items after the invoice',{fullPage:true});
  if(!S.credited){
    await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/finance`); await p.waitForTimeout(9000);
    await H.shot(o,'a04-sd-finance-invoice.png','South Dallas: work order Finance tab with the invoice (Ship To shown on the invoice?)',{fullPage:true});
    await p.locator('[data-test-id=button_wo_invoice_menu]').click(); await p.waitForTimeout(1500); S.menu=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim())); save();
    await p.locator('.q-menu .q-item').filter({hasText:/^\s*Issue Credit\s*$/}).first().click(); await p.waitForTimeout(4000);
    S.dlg1=await dlgText(); save();
    const parts=p.locator('[data-test-id=checkbox_credit_memo_type_parts]'); if(await parts.count() && (await parts.getAttribute('aria-checked'))==='true'){ await parts.click(); await p.waitForTimeout(1000); }
    const amt=p.locator('.q-dialog input[aria-label="Amount"]').first(); if(await amt.count()){ await amt.fill('100'); }
    await p.locator('[data-test-id=radio_credit_memo_outcome_hold]').click().catch(()=>{});
    const rs=p.locator('.q-dialog textarea[aria-label="Reason"], .q-dialog input[aria-label="Reason"]').first(); if(await rs.count()) await rs.fill('ZZAUTOTEST labor credit, QA 1 CA check');
    await p.waitForTimeout(1500); S.dlg2=await dlgText(); save();
    await H.shot(o,'a05-sd-issue-credit-window.png','South Dallas: Issue Credit window, Issue Store Credit, Amount 100, before confirming');
    const conf=p.locator('.q-dialog [data-test-id$=issue_credit_memo], .q-dialog button').filter({hasText:/Issue Credit|Issue Store Credit|Confirm|Save/}).last(); S.confirm=await conf.innerText(); await conf.click(); await p.waitForTimeout(8000); S.dlg3=await dlgText(); S.credited=1; save();
    await H.shot(o,'a06-sd-after-credit.png','South Dallas: after the store credit',{fullPage:true}); }
  await p.waitForTimeout(30000);
  S.unexportedAfterCredit=((await H.call('GET','/bookkeeping/unexported-items?limit=50',undefined,LOC)).body?.data?.collection||[]).map(i=>[i.number,i.typeLabel,i.customer,i.errorMessage,i.createdAt]); save();
  await p.goto('https://qb1.qa.shopview.com/reports/unexported-items'); await p.waitForTimeout(8000); await H.shot(o,'a07-sd-unexported-items-after-credit.png','South Dallas: Reports → Unexported Items after the credit',{fullPage:true});
}catch(e){ S.errA2=String(e).slice(0,400); save(); await H.shot(o,'a98-error.png','error').catch(()=>{}); }
console.log(JSON.stringify({unexpUrl:S.unexpUrl,unexportedBeforeCredit:S.unexportedBeforeCredit,menu:S.menu,dlg1:S.dlg1,dlg2:S.dlg2,confirm:S.confirm,dlg3:S.dlg3,unexportedAfterCredit:S.unexportedAfterCredit,errA2:S.errA2},null,1).slice(0,5000)); await H.b.browser.close();
