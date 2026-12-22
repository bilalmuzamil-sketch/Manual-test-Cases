import {boot,obs,saveObs,st,API} from './L.mjs';
const o=obs(); const S=st(); o.notes2={}; const N=o.notes2;
const step=async(name,fn)=>{ try{ await fn(); }catch(e){ N['ERR_'+name]=String(e).split('\n').slice(0,3).join(' | ').slice(0,300); saveObs(o); } };
let H=await boot(); let p=H.p; N.marker=H.marker;
const reviewApi=async()=>(await H.call('GET','/organizations/settings')).body?.data?.requireReview;
const toggleTo=async(want,tag)=>{
  await H.go('/administration/settings',6000); await p.locator('[data-test-id=tab_settings]').click(); await H.wait(2500);
  const tg=p.locator('[data-test-id=input_require_review]'); await tg.scrollIntoViewIfNeeded();
  const before=await reviewApi(); await H.shot(o,`${tag}-1-before.png`,`Settings → Work Orders tab: "Require Review Before Completion" before the change (server value ${before})`);
  let ui=null; if(before!==want){ await tg.click(); await p.waitForTimeout(1500);
    const btn=p.locator('.q-dialog button',{hasText: want?'Turn On':'Turn Off'}); if(await btn.count()){ await H.shot(o,`${tag}-2-confirm.png`,'The confirmation window the switch opens'); await btn.first().click(); ui='confirmed'; } }
  let after; for(let i=0;i<15;i++){ after=await reviewApi(); if(after===want) break; await p.waitForTimeout(1000); }
  if(after!==want){ const s=(await H.call('GET','/organizations/settings')).body.data; for(const k of ['id','organizationId','internalWorkOrdersFirstEnabledAt','internalWorkOrdersFirstClosedAt','internalWorkOrdersAvailable','hasInternalCustomers','quickbooksConnectedAnyLocation','accountingHubEnabled']) delete s[k]; s.requireReview=want; await H.call('POST','/organizations/settings/change',s); after=await reviewApi(); ui='api-fallback'; }
  await H.go('/administration/settings',5000); await p.locator('[data-test-id=tab_settings]').click(); await H.wait(2500); await p.locator('[data-test-id=input_require_review]').scrollIntoViewIfNeeded();
  const shown=await p.locator('[data-test-id=input_require_review]').getAttribute('aria-checked');
  await H.shot(o,`${tag}-3-after-reload.png`,`Settings → Work Orders tab after the change and a page reload: switch shows ${shown}, server value ${after}`);
  o.settings.push({pass:2,tag,want,before,after,switchShownAfterReload:shown,how:ui,at:new Date().toISOString()}); saveObs(o); if(after!==want) throw new Error('setting not set '+tag); };
const state=async()=>p.evaluate(()=>{ const pick=s=>{const e=document.querySelector(s); return e?{vis:!!e.offsetParent,text:(e.innerText||'').replace(/\s+/g,' ').trim(),disabled:!!(e.disabled||e.classList.contains('disabled')),loading:!!e.querySelector('.q-spinner,.q-btn__content--hidden, svg.q-spinner')}:null;};
  const f=document.querySelector('[data-test-id=select_ship_to]')?.closest('.q-field');
  return {bulk:[...document.querySelectorAll('[data-test-id^=button_bulk]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-test-id')+' = '+e.innerText.replace(/\s+/g,' ').trim()+(e.disabled||e.classList.contains('disabled')?' [disabled]':'')),
    bulkCreate:pick('[data-test-id=button_bulk_create_invoice]'),header:pick('[data-test-id=button_create_invoice_header]'),finance:pick('[data-test-id=button_create_invoice]'),
    shipTo:f?{disabled:f.classList.contains('q-field--disabled'),spinner:!!document.querySelector('.q-field .q-spinner, [data-test-id=select_ship_to] ~ * .q-spinner'),shown:f.innerText.replace(/\s+/g,' ').trim().slice(0,90)}:null,
    toasts:[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.replace(/\s+/g,' ').trim()),dialogs:[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').trim().slice(0,300))}; });
const pickShipTo=async(name,t=15000)=>{ await p.locator('[data-test-id=select_ship_to]').click({timeout:t}); await p.waitForTimeout(700); await p.locator('.q-menu .q-item',{hasText:name}).first().click({timeout:t}); };
const rowBox=i=>p.locator('tbody .q-checkbox').nth(i);
const saves=[]; const pend={};
p.on('request',r=>{ if(/\/ship-to(\/|$|\?)/.test(r.url())&&r.method()!=='GET') pend[r.url()+r.postData()]=Date.now(); });
p.on('response',r=>{ const q=r.request(); if(/\/ship-to(\/|$|\?)/.test(r.url())&&q.method()!=='GET'){ const k=r.url()+q.postData(); saves.push({u:r.url().replace(API,''),status:r.status(),ms:pend[k]?Date.now()-pend[k]:null,body:(q.postData()||'').slice(0,160)}); } });
let delayOn=false; const delay=async on=>{ if(on&&!delayOn){ await p.route(/\/ship-to/, async route=>{ if(route.request().method()==='GET') return route.continue(); await new Promise(z=>setTimeout(z,5000)); await route.continue().catch(()=>{}); }); delayOn=true; } if(!on&&delayOn){ await p.unrouteAll({behavior:'ignoreErrors'}); delayOn=false; } };
const A=S.woA,B=S.woB;
try{
  // ---- (e) with review ON: mark woB reviewed so Create Invoice works
  await step('eReview',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); N.e_start=await state(); const mr=p.locator('button',{hasText:'Mark Reviewed'}); N.e_markReviewedShown=await mr.count();
    if(N.e_markReviewedShown){ await H.shot(o,'e0a-woB-review-before-mark-reviewed.png',`ZZAUTOTEST work order ${B.number} in Review: $100 completed line and a $500 work order discount`); await mr.first().click(); await H.wait(3000);
      const d=await state(); N.e_afterMarkClick=d; if(d.dialogs.length){ await H.shot(o,'e0b-mark-reviewed-window.png','Window after Mark Reviewed'); const ok=p.locator('.q-dialog button',{hasText:/Mark Reviewed|Confirm|Yes|OK/}); if(await ok.count()) await ok.last().click(); await H.wait(3000);} }
    const v=await H.call('GET','/work-orders/view/'+B.id); N.e_statusAfterReview=v.body?.data?.work_order?.status; await H.go(`/workorders/${B.id}/lines`,6000); N.e_ready=await state(); await H.shot(o,'e0c-woB-ready-to-invoice.png',`${B.number} after Mark Reviewed: top Create Invoice button`); });
  await step('e',async()=>{ await p.locator('[data-test-id=button_create_invoice_header]').click(); const t0=Date.now(); let r1;
    try{ await p.locator('[data-test-id=select_ship_to]').click({timeout:1500}); r1='Ship To list opened '+(Date.now()-t0)+' ms after Create Invoice'; }catch(e){ r1='Ship To not clickable within 1.5 s: '+(String(e).match(/intercepts pointer events|not enabled|not visible|Timeout/)||[''])[0]; }
    N.e1_pickBeforeWindow=r1; N.e1_state=await state(); await H.shot(o,'e1-right-after-create-invoice.png','Immediately after clicking the top Create Invoice, trying the Ship To field'); await p.waitForTimeout(2500);
    N.e2_state=await state(); await H.shot(o,'e2-discount-window-open.png','The window that opens after Create Invoice');
    let r2; try{ await p.locator('[data-test-id=select_ship_to]').click({timeout:2500}); r2='clickable'; }catch(e){ r2='not clickable: '+(String(e).match(/[^\n]*intercepts pointer events[^\n]*|not enabled|not visible|Timeout \d+ms exceeded/)||[''])[0].slice(0,200); }
    N.e2_pickWhileOpen=r2; N.e2_afterTry=await state(); await H.shot(o,'e3-try-shipto-while-window-open.png','Trying to click the Ship To field while the window is open');
    const c=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); N.e2_cancelCount=await c.count(); if(N.e2_cancelCount) await c.first().click(); await H.wait(2500); N.e2_afterCancel=await state(); });
  await step('eOff1',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); await H.b.ctx.setOffline(true); N.eOff1_at=new Date().toISOString();
    await pickShipTo('ZZAUTOTEST ST22b Yard'); await p.waitForTimeout(800); N.eOff1_08s=await state(); await H.shot(o,'e4-offline-just-after-picking-shipto.png','Offline: 0.8 s after picking "ZZAUTOTEST ST22b Yard"'); await p.waitForTimeout(3000); N.eOff1_4s=await state(); await H.shot(o,'e4b-offline-4s-after-picking.png','Offline: about 4 s after picking');
    await p.locator('[data-test-id=button_create_invoice_header]').click({timeout:4000}).catch(e=>N.eOff1_clickErr=(String(e).match(/[^\n]*intercepts pointer events[^\n]*|not enabled|Timeout \d+ms exceeded/)||[''])[0].slice(0,200)); await p.waitForTimeout(3000);
    N.eOff1_afterCreate=await state(); await H.shot(o,'e5-offline-after-pick-then-create-invoice.png','Offline: Ship To picked, then Create Invoice clicked');
    const c=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); if(await c.count()) await c.first().click(); await p.waitForTimeout(800); });
  await H.b.ctx.setOffline(false).catch(()=>{});
  await step('eOff2',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); N.eOff2_onlineStart=await state(); await H.b.ctx.setOffline(true);
    await p.locator('[data-test-id=button_create_invoice_header]').click({timeout:4000}).catch(e=>N.eOff2_clickErr=String(e).split('\n')[0]); await p.waitForTimeout(3000);
    N.eOff2=await state(); await H.shot(o,'e6-offline-create-invoice-first.png','Offline: Create Invoice clicked first, no Ship To pick');
    const c=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); if(await c.count()) await c.first().click(); await p.waitForTimeout(800); });
  await H.b.ctx.setOffline(false).catch(()=>{});
  { const v=await H.call('GET','/work-orders/view/'+B.id); N.woB_afterE={status:v.body?.data?.work_order?.status,invoiced:!!(v.body?.data?.invoice?.id)}; saveObs(o); }
  // ---- review OFF window
  await toggleTo(false,'r2-review-off');
  await step('a',async()=>{ await H.go(`/workorders/${A.id}/lines`,7000); N.a0=await state(); await H.shot(o,'a1-woA-nothing-ticked.png',`ZZAUTOTEST work order ${A.number}: line 1 Complete ($100), line 2 Approved (not finished); nothing ticked`);
    await rowBox(1).click(); await p.waitForTimeout(1200); N.a_line2=await state(); await H.shot(o,'a2-woA-only-unfinished-line-ticked.png','Only line 2 (not finished) ticked');
    await rowBox(1).click(); await p.waitForTimeout(800); await rowBox(0).click(); await p.waitForTimeout(1200); N.a_line1=await state(); await H.shot(o,'a3-woA-only-completed-line-ticked.png','Only line 1 (Complete) ticked');
    await rowBox(1).click(); await p.waitForTimeout(1200); N.a_both=await state(); await H.shot(o,'a4-woA-both-lines-ticked.png','Both lines ticked one by one');
    await H.shot(o,'a5-woA-lines-bar-close-up.png','Close-up of the bar above the lines with both lines ticked',{clip:{x:300,y:70,width:1290,height:70}});
    await p.locator('[data-test-id=button_bulk_close_selection]').click(); await p.waitForTimeout(800); await p.locator('thead .q-checkbox').first().click(); await p.waitForTimeout(1000); N.a_header=await state(); await H.shot(o,'a6-woA-header-tick-box.png','Every line ticked with the box in the column header');
    await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(1000); N.b_list=await H.vis('.q-menu .q-item'); await H.shot(o,'b1-woA-shipto-list-open-while-lines-ticked.png','Same page, lines still ticked: the Customer card Ship To list open'); await p.keyboard.press('Escape'); await p.waitForTimeout(500);
    await pickShipTo('ZZAUTOTEST ST22b Yard'); await H.wait(2500); N.b_afterPick=await state(); await H.shot(o,'b2-woA-picked-shipto-lines-still-ticked.png','Picked "ZZAUTOTEST ST22b Yard" without leaving the page: lines bar after the save'); });
  await step('d',async()=>{ await p.locator('[data-test-id=button_bulk_close_selection]').click().catch(()=>{}); for(const n of ['This customer','ZZAUTOTEST ST22b North','ZZAUTOTEST ST22b Yard']){ await pickShipTo(n); await H.wait(2000); } N.d_saves=saves.slice(); });
  await step('c1',async()=>{ await delay(true); await p.locator('thead .q-checkbox').first().click(); await p.waitForTimeout(800);
    await pickShipTo('ZZAUTOTEST ST22b North'); await p.waitForTimeout(1000); N.c1=await state(); await H.shot(o,'c1-slowed-save-lines-bar-and-shipto.png','Ship To save slowed by 5 s, 1 s after picking: lines bar Create Invoice and the Ship To field'); await p.waitForTimeout(6000); N.c1_after=await state(); await H.shot(o,'c1b-after-slowed-save-lines-bar.png','After that save finished'); await p.locator('[data-test-id=button_bulk_close_selection]').click(); await p.waitForTimeout(800); });
  await step('c2',async()=>{ await pickShipTo('ZZAUTOTEST ST22b Yard'); await p.waitForTimeout(500); N.c2_header=await state(); await p.locator('[data-test-id=button_work_order_nav_bar_menu]').first().click({timeout:3000}); await p.waitForTimeout(600);
    N.c2_menu=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].filter(e=>e.offsetParent).map(e=>(e.getAttribute('data-test-id')||'')+' = '+e.innerText.replace(/\s+/g,' ').trim()+(e.classList.contains('disabled')||e.getAttribute('aria-disabled')==='true'?' [disabled]':'')));
    await H.shot(o,'c2-slowed-save-dots-menu.png','During a slowed Ship To save: the "..." menu at the top right (Print Work Order, Create invoice)'); await p.keyboard.press('Escape'); await p.waitForTimeout(6000); });
  await step('c3',async()=>{ await H.go(`/workorders/${A.id}/finance`,6000); N.c3_before=await state(); await pickShipTo('ZZAUTOTEST ST22b North'); await p.waitForTimeout(1000); N.c3=await state(); await H.shot(o,'c3-slowed-save-finance-tab.png','Finance tab during a slowed Ship To save: its Create Invoice button and the Ship To field',{fullPage:true}); await p.waitForTimeout(6000); });
  await step('c4',async()=>{ await H.go(`/workorders/${B.id}/lines`,6000); N.c4_before=await state(); await pickShipTo('ZZAUTOTEST ST22b North'); await p.waitForTimeout(1000); N.c4=await state(); await H.shot(o,'c4-slowed-save-top-create-invoice-woB.png',`${B.number} (ready to invoice): top Create Invoice during a slowed Ship To save`); await p.waitForTimeout(6000); });
  await step('c6',async()=>{ await H.go(`/workorders/${A.id}/lines`,6000); await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(800);
    await p.locator('.q-menu .q-item',{hasText:'ZZAUTOTEST ST22b North'}).first().locator('i,button',{hasText:'edit'}).first().click(); await H.wait(2000);
    N.c6_open=await state(); await H.shot(o,'c6a-edit-address-window.png','Edit Address window opened from the pencil beside a saved Ship To');
    await p.locator('.q-dialog input[aria-label="Address 2"]').fill('Unit 2'); await p.locator('[data-test-id=button_save_ship_to_address]').click(); await p.waitForTimeout(1000);
    N.c6_during=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); if(!d) return 'window closed'; const b=d.querySelector('[data-test-id=button_save_ship_to_address]'); const c=d.querySelector('[data-test-id=button_cancel_ship_to_address]'); return {text:d.innerText.replace(/\s+/g,' ').trim().slice(0,300),save:b?{disabled:b.disabled||b.classList.contains('disabled'),spinner:!!b.querySelector('.q-spinner')}:null,cancel:c?{disabled:c.disabled||c.classList.contains('disabled')}:null,inputsDisabled:[...d.querySelectorAll('input')].filter(i=>i.disabled).length};});
    await H.shot(o,'c6b-edit-address-during-slowed-save.png','Edit Address window 1 s after Save, save slowed by 5 s'); await p.waitForTimeout(6000); N.c6_after=await state(); await H.shot(o,'c6c-after-edit-address-save.png','After the slowed Edit Address save finished'); });
  await delay(false); N.c_saves=saves.slice();
  await step('f',async()=>{ await H.go(`/workorders/${A.id}/lines`,6000); await p.locator('[data-test-id=button_work_order_nav_bar_menu]').first().click(); await p.waitForTimeout(1000); N.f_menu=await H.vis('.q-menu .q-item'); await H.shot(o,'f1-woA-dots-menu-unfinished-line.png',`${A.number} with an unfinished line: the "..." menu`); await p.keyboard.press('Escape'); });
} finally {
  await delay(false).catch(()=>{}); await H.b.ctx.setOffline(false).catch(()=>{}); saveObs(o);
  try{ await H.b.browser.close(); }catch{}
  H=await boot(); p=H.p;
  await toggleTo(true,'r9-review-restored');
  // (h) part sale menu and (g) new customer, review now ON again
  await step('h',async()=>{ const ps=await H.call('GET','/part-sales?pagination[page]=1&pagination[rowsPerPage]=5&pagination[sortBy]=startDate&pagination[descending]=true'); const row=ps.body?.data?.partSales?.[0]; N.h_row={id:row?.id,number:row?.displayNumber||row?.number,status:row?.status};
    await H.go(`/parts/part-sale/${row.id}`,7000); const t=p.locator('[data-test-id*=part_sale_nav_bar_menu]'); N.h_trigger=await t.count(); await t.first().click(); await p.waitForTimeout(1200); N.h_menu=await H.vis('.q-menu .q-item'); await H.shot(o,'h2-part-sale-dots-menu.png','A part sale opened from Parts → Part Sales, its "..." menu open (nothing pressed)'); await p.keyboard.press('Escape'); });
  await step('g',async()=>{ await H.go('/customers',6000); const nb=p.locator('button',{hasText:'New Customer'}); N.g_btn=await nb.count(); await nb.first().click(); await H.wait(2500);
    N.g_fields=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); return [...d.querySelectorAll('input,textarea')].map(i=>i.getAttribute('aria-label')||i.closest('label')?.innerText.replace(/\s+/g,' ').trim().slice(0,50)).filter(Boolean);});
    await H.shot(o,'g1-new-customer-window.png','Customers → New Customer window, empty'); 
    const nm=p.locator('.q-dialog input[aria-label^="Name"], .q-dialog input[aria-label^="Company Name"], .q-dialog input[aria-label^="Customer Name"]').first(); N.g_nameField=await nm.getAttribute('aria-label').catch(()=>null);
    await nm.fill('ZZAUTOTEST ST22b NoAddress'); const sv=p.locator('.q-dialog button',{hasText:/^\s*(Save|Create)\s*$/}); N.g_saveBtn=await sv.count(); await H.shot(o,'g2-new-customer-name-only.png','New Customer with only the name typed, no address');
    await sv.last().click(); await H.wait(3000); N.g_after=await state(); N.g_errors=await p.evaluate(()=>[...document.querySelectorAll('.q-field--error .q-field__messages, .q-field__bottom .text-negative, [role=alert]')].map(e=>e.innerText.trim()).filter(Boolean));
    await H.shot(o,'g3-after-save-with-no-address.png','After Save with no address'); const c=await H.call('GET','/customers?search=ZZAUTOTEST%20ST22b%20NoAddress&limit=5'); N.g_created=(c.body?.data?.collection||[]).map(x=>({id:x.id,name:x.name,address_1:x.address_1??null,city:x.city??null}));
    if(N.g_after.dialogs.length){ const x=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); if(await x.count()) await x.first().click(); } });
  N.reviewFinal=await reviewApi(); N.woA_final=(await H.call('GET','/work-orders/view/'+A.id)).body?.data?.work_order?.status; N.woB_final=(await H.call('GET','/work-orders/view/'+B.id)).body?.data?.work_order?.status;
  saveObs(o); await H.b.browser.close();
}
console.log(JSON.stringify({settings:o.settings.filter(s=>s.pass===2),notes2:N},null,1).slice(0,20000));
