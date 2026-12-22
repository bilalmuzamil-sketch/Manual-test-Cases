import {boot,obs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const US='fa9c21cd-8dcb-433f-9823-0644aae803ea'; const SF=X+'/refund-state.json';
const S=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(S,null,1)); S.log=S.log||[];
const C=async(m,path,body)=>{ const r=await H.call(m,path,body,US); S.log.push({t:new Date().toISOString(),m,path,status:r.status,resp:JSON.stringify(r.body).slice(0,200)}); save(); if(r.status>=300) throw new Error(path+' '+r.status+' '+JSON.stringify(r.body).slice(0,300)); return r.body; };
const dlg=async()=>(await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,1500);
const pickSel=async(tid,re)=>{ const s=p.locator(`[data-test-id="${tid}"]`).first(); await s.click(); await p.waitForTimeout(1200); const opts=p.getByRole('option').locator('visible=true'); const n=await opts.count(); const t=[]; for(let i=0;i<n;i++) t.push((await opts.nth(i).innerText()).trim()); const i=t.findIndex(x=>re.test(x)); if(i<0) throw new Error(tid+' options '+JSON.stringify(t)); await opts.nth(i).click(); await p.waitForTimeout(800); return t[i]; };
try{
  for(let t=0;t<2;t++){ await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(5000); await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); const it=p.locator('.q-menu .q-item',{hasText:'Change Location'}).first(); const ml=(await it.innerText()).replace(/\s+/g,' '); if(/ZZAUTOTEST Ship To US/.test(ml)){ await p.keyboard.press('Escape'); break; } await it.click(); await p.waitForTimeout(2000); await p.getByText('ZZAUTOTEST Ship To US',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(7000); }
  if(!S.company){ const b=await C('POST','/customers/create',{name:'ZZAUTOTEST ST-QBUS Refund',notes:'ZZAUTOTEST Ship To US cash refund check 22 Dec 2026',credit_term:'Net 30',country_code:'US',address_1:'1 Frank H Ogawa Plaza',city:'Oakland',state_or_province:'California',postal_code:'94612'}); S.company=b?.data?.id||b?.data?.company_id; save(); }
  if(!S.contact){ const b=await C('POST','/contacts/create',{company_id:S.company,first_name:'ZZAUTOTEST',last_name:'QBUS Refund'}); S.contact=b?.data?.contact_id||b?.data?.id; save(); }
  if(!S.vehicle){ const b=await C('POST','/vehicles/create',{company_id:S.company,customer_id:S.contact,unit:'ZZAUTOTEST QBUS R',vin:'1FTBR3U84RKA22233'}); S.vehicle=b?.data?.id; save(); }
  if(!S.wo){ const b=await C('POST','/work-orders/create',{company_id:S.company,vehicle_id:S.vehicle,workplace_id:US,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true,type:'service',mileage:1000}); S.wo=b?.data?.work_order_id||b?.data?.id; save(); await C('POST','/work-orders/change-contact',{work_order_id:S.wo,contact_id:S.contact}); }
  const v0=(await C('GET','/work-orders/view/'+S.wo)).data.work_order; S.woNumber=v0.display_number; if((v0.workplace_id||v0.work_place_id)&&(v0.workplace_id||v0.work_place_id)!==US) throw new Error('wrong location'); save();
  if(!S.line){ const l=await C('POST','/work-orders/lines/create',{work_order_id:S.wo,line_name:'ZZAUTOTEST QBUS Refund Labor',description:'ZZAUTOTEST labor for the cash refund check',status:'authorized',is_authorized_to_repair:true,is_diagnosis:false,is_parts_required_are_authorized:true,is_warranty:false,time_estimate:1,fixed_price:1,fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0}); S.line=l.data.line_id; save();
    await C('POST','/work-orders/lines/change-story',{line_id:S.line,tech_story:'ZZAUTOTEST labor',work_order_id:S.wo}); await C('POST','/work-orders/lines/change-status',{line_id:S.line,work_order_id:S.wo,status:'complete'}); }
  if(!S.invoiced){ await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/lines`); await p.waitForTimeout(8000);
    if(await p.locator('[data-test-id=button_mark_reviewed]:visible').count()){ await p.locator('[data-test-id=button_mark_reviewed]').click(); await p.waitForTimeout(5000); }
    await p.locator('[data-test-id=button_create_invoice_header]').click(); await p.waitForTimeout(9000); S.afterCreate=await dlg(); S.invoiced=1; save(); }
  const v1=(await C('GET','/work-orders/view/'+S.wo)).data.work_order; S.inv={status:v1.status,total:v1.total_cost,balance:v1.invoice_balance,tax:v1.total_tax_cost}; save();
  if(!S.paid && Number(v1.invoice_balance)>0){ await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/finance`); await p.waitForTimeout(9000);
    if(!(await p.locator('[data-test-id=title_new_payment]:visible').count())){ await p.locator('[data-test-id=button_new_payment]').click(); await p.waitForTimeout(4000); }
    S.payMethod=await pickSel('select_payment_method',/^Cash$/i); const ref=p.locator('.q-dialog input[aria-label="Reference number"]').first(); await ref.fill('ST-QBUS cash');
    await p.waitForTimeout(1500); S.payDlg=await dlg(); save(); await H.shot(o,'r01-us-new-customer-payment-cash.png','ZZAUTOTEST Ship To US: New Customer Payment, Cash, reference "ST-QBUS cash", before Make payment');
    await p.locator('.q-dialog [data-test-id$=make_payment]').last().click(); await p.waitForTimeout(8000); S.paid=1; save(); }
  const v2=(await C('GET','/work-orders/view/'+S.wo)).data.work_order; S.afterPay={status:v2.status,balance:v2.invoice_balance}; save();
  if(!S.refunded){ await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/finance`); await p.waitForTimeout(9000);
    await p.locator('[data-test-id=button_wo_invoice_menu]').click(); await p.waitForTimeout(1500); await p.locator('.q-menu .q-item').filter({hasText:/^\s*Issue Credit\s*$/}).first().click(); await p.waitForTimeout(4000);
    S.cr1=await dlg(); save();
    const parts=p.locator('[data-test-id=checkbox_credit_memo_type_parts]'); if(await parts.count() && (await parts.getAttribute('aria-checked'))==='true'){ await parts.click(); await p.waitForTimeout(1000); }
    const amt=p.locator('.q-dialog input[aria-label="Amount"]').first(); if(await amt.count()) await amt.fill(String(v1.total_cost)); S.amtShown=await amt.count();
    await p.locator('[data-test-id=radio_credit_memo_outcome_refund]').click(); await p.waitForTimeout(1500);
    S.refundMethod=await pickSel('select_credit_memo_payment_method',/^Cash$/i);
    const rs=p.locator('.q-dialog textarea[aria-label="Reason"], .q-dialog input[aria-label="Reason"]').first(); if(await rs.count()) await rs.fill('ZZAUTOTEST labor returned, cash refund');
    await p.waitForTimeout(1500); S.cr2=await dlg(); save(); await H.shot(o,'r02-us-issue-credit-issue-refund-cash.png','ZZAUTOTEST Ship To US: Issue Credit window, Issue Refund, Cash, before confirming');
    const conf=p.locator('.q-dialog button').filter({hasText:/Issue Refund|Issue Credit|Confirm/}).last(); S.confirm=await conf.innerText(); await conf.click(); await p.waitForTimeout(9000); S.cr3=await dlg(); S.refunded=1; save();
    await H.shot(o,'r03-us-after-refund.png','ZZAUTOTEST Ship To US: Finance tab after the refund',{fullPage:true}); }
  await p.waitForTimeout(25000); S.unexported=((await H.call('GET','/bookkeeping/unexported-items?limit=50',undefined,US)).body?.data?.collection||[]).map(i=>[i.number,i.typeLabel,i.customer,(i.errorMessage||'').slice(0,200),i.createdAt]); save();
}catch(e){ S.err=String(e).slice(0,400); save(); await H.shot(o,'r99-error.png','error').catch(()=>{}); }
console.log(JSON.stringify({...S,log:S.log.slice(-3)},null,1).slice(0,5000)); await H.b.browser.close();
