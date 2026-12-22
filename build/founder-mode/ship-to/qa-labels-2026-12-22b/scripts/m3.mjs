import {boot,obs,saveObs,st,API} from './L.mjs';
const o=obs(); const S=st(); o.notes3={}; const N=o.notes3;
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
  o.settings.push({pass:3,tag,want,before,after,switchShownAfterReload:shown,how:ui,at:new Date().toISOString()}); saveObs(o); if(after!==want) throw new Error('setting not set '+tag); };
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
const vis=sel=>p.locator(sel).locator('visible=true');
const tab=async name=>{ await p.locator('.q-tab:visible',{hasText:name}).first().click(); await H.wait(3000); };
const tickRow=async i=>{ const rows=p.locator('tbody tr.line-row, tbody tr'); const hdr=p.locator('tbody').locator('text=/^(ZZAUTOTEST fixed price line|Service - Detail interior and exterior)$/').nth(i); const bb=await hdr.boundingBox(); await p.mouse.move(bb.x-60,bb.y+8); await p.waitForTimeout(500); await p.mouse.click(327,bb.y+bb.height/2); await p.waitForTimeout(1200); };
try{
  await step('eReview',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); N.e_start=await state(); const mr=vis('button:has-text("Mark Reviewed")'); N.mr=await mr.count();
    if(!N.mr){ await tab('Finance'); N.mrFin=await vis('button:has-text("Mark Reviewed")').count(); }
    await H.shot(o,'e0a-woB-review-mark-reviewed-button.png',`ZZAUTOTEST work order ${B.number} in Review ($100 completed line, $500 work order discount): the Mark Reviewed button`);
    await vis('button:has-text("Mark Reviewed")').first().click(); await H.wait(3000); N.e_afterMark=await state();
    if(N.e_afterMark.dialogs.length){ await H.shot(o,'e0b-mark-reviewed-window.png','Window after Mark Reviewed'); const ok=p.locator('.q-dialog button:visible').filter({hasNotText:/cancel|close/i}); N.e_markWinButtons=await p.locator('.q-dialog button:visible').allInnerTexts(); await ok.last().click(); await H.wait(3000); }
    N.e_statusAfterReview=(await H.call('GET','/work-orders/view/'+B.id)).body?.data?.work_order?.status; await H.go(`/workorders/${B.id}/lines`,6000); N.e_ready=await state(); await H.shot(o,'e0c-woB-ready-to-invoice.png',`${B.number} after Mark Reviewed: the top Create Invoice button`); });
  await step('finB',async()=>{ await tab('Finance'); N.finB=await state(); N.finB_buttons=await H.vis('main button'); await H.shot(o,'fin1-woB-finance-tab.png',`${B.number} Finance tab: its Create Invoice button`); await tab('Lines'); });
  await step('e',async()=>{ await vis('[data-test-id=button_create_invoice_header]').first().click(); const t0=Date.now(); let r1;
    try{ await p.locator('[data-test-id=select_ship_to]').click({timeout:1500}); r1='Ship To list opened '+(Date.now()-t0)+' ms after Create Invoice'; }catch(e){ r1='Ship To not clickable within 1.5 s: '+(String(e).match(/[^\n]*intercepts pointer events[^\n]*|not enabled|not visible|Timeout \d+ms exceeded/)||[''])[0].slice(0,200); }
    N.e1_pickBeforeWindow=r1; N.e1_state=await state(); await H.shot(o,'e1-right-after-create-invoice.png','Straight after clicking the top Create Invoice: trying the Ship To field'); await p.keyboard.press('Escape').catch(()=>{}); await p.waitForTimeout(2500);
    N.e2_state=await state(); await H.shot(o,'e2-discount-window-open.png','The window that opens after Create Invoice');
    let r2; try{ await p.locator('[data-test-id=select_ship_to]').click({timeout:2500}); r2='clickable'; }catch(e){ r2='not clickable: '+(String(e).match(/[^\n]*intercepts pointer events[^\n]*|not enabled|not visible|Timeout \d+ms exceeded/)||[''])[0].slice(0,200); }
    N.e2_pickWhileOpen=r2; N.e2_afterTry=await state(); await H.shot(o,'e3-try-shipto-while-window-open.png','Trying the Ship To field while the window is open');
    const c=p.locator('.q-dialog button:visible',{hasText:/^\s*Cancel\s*$/}); N.e2_cancel=await c.count(); if(N.e2_cancel) await c.first().click(); else await p.keyboard.press('Escape'); await H.wait(2500); N.e2_afterCancel=await state(); });
  await step('eOff1',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); await H.b.ctx.setOffline(true); N.eOff1_at=new Date().toISOString();
    await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(900); N.eOff1_list=await H.vis('.q-menu .q-item'); await p.locator('.q-menu .q-item:visible').filter({hasText:'ZZAUTOTEST ST22b Yard'}).first().click({timeout:5000});
    await p.waitForTimeout(800); N.eOff1_08s=await state(); await H.shot(o,'e4-offline-just-after-picking-shipto.png','Offline: under a second after picking "ZZAUTOTEST ST22b Yard"'); await p.waitForTimeout(3000); N.eOff1_4s=await state(); await H.shot(o,'e4b-offline-4s-after-picking.png','Offline: about 4 s after picking');
    await vis('[data-test-id=button_create_invoice_header]').first().click({timeout:4000}).catch(e=>N.eOff1_clickErr=(String(e).match(/[^\n]*intercepts pointer events[^\n]*|not enabled|Timeout \d+ms exceeded/)||[''])[0].slice(0,200)); await p.waitForTimeout(3000);
    N.eOff1_afterCreate=await state(); await H.shot(o,'e5-offline-after-pick-then-create-invoice.png','Offline: Ship To picked, then Create Invoice clicked');
    const c=p.locator('.q-dialog button:visible',{hasText:/^\s*Cancel\s*$/}); if(await c.count()) await c.first().click(); await p.waitForTimeout(800); });
  await H.b.ctx.setOffline(false).catch(()=>{});
  await step('eOff2',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); N.eOff2_onlineStart=await state(); await H.b.ctx.setOffline(true);
    await vis('[data-test-id=button_create_invoice_header]').first().click({timeout:4000}).catch(e=>N.eOff2_clickErr=String(e).split('\n')[0]); await p.waitForTimeout(3000);
    N.eOff2=await state(); await H.shot(o,'e6-offline-create-invoice-first.png','Offline: Create Invoice clicked first, no Ship To pick');
    const c=p.locator('.q-dialog button:visible',{hasText:/^\s*Cancel\s*$/}); if(await c.count()) await c.first().click(); await p.waitForTimeout(800); });
  await H.b.ctx.setOffline(false).catch(()=>{});
  { const v=await H.call('GET','/work-orders/view/'+B.id); N.woB_afterE={status:v.body?.data?.work_order?.status,invoice:v.body?.data?.invoice?.id||null}; saveObs(o); }
  await toggleTo(false,'r3-review-off');
  await step('a',async()=>{ await H.go(`/workorders/${A.id}/lines`,7000);
    await tickRow(1); N.a_line2=await state(); await H.shot(o,'a2-woA-only-unfinished-line-ticked.png','Only line 2 (Approved, not finished) ticked');
    await tickRow(1); await tickRow(0); N.a_line1=await state(); await H.shot(o,'a3-woA-only-completed-line-ticked.png','Only line 1 (Complete) ticked');
    await tickRow(1); N.a_both=await state(); await H.shot(o,'a4-woA-both-lines-ticked.png','Both lines ticked one by one');
    await H.shot(o,'a5-woA-lines-bar-close-up.png','Close-up of the bar above the lines with both lines ticked',{clip:{x:300,y:70,width:1290,height:70}});
    await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(1000); await H.shot(o,'b1-woA-shipto-list-open-while-lines-ticked.png','Same page, both lines still ticked: the Customer card Ship To list open'); await p.keyboard.press('Escape'); await p.waitForTimeout(500);
    await pickShipTo('ZZAUTOTEST ST22b Yard'); await H.wait(2500); N.b_afterPick=await state(); await H.shot(o,'b2-woA-picked-shipto-lines-still-ticked.png','Picked "ZZAUTOTEST ST22b Yard" without leaving the page: the lines stay ticked and the bar keeps Create Invoice');
    await p.locator('[data-test-id=button_bulk_close_selection]').click(); await p.waitForTimeout(600); });
  await step('finA',async()=>{ await tab('Finance'); N.finA=await state(); N.finA_buttons=await H.vis('main button'); await H.shot(o,'fin2-woA-finance-tab-unfinished-line.png',`${A.number} (one unfinished line) Finance tab`);
    await delay(true); await pickShipTo('ZZAUTOTEST ST22b North'); await p.waitForTimeout(1000); N.c3=await state(); await H.shot(o,'c3-slowed-save-finance-tab.png','Finance tab during a slowed Ship To save: its Create Invoice button and the Ship To field'); await p.waitForTimeout(6000); N.c3_after=await state(); await delay(false); });
  await step('c6',async()=>{ await H.go(`/workorders/${A.id}/lines`,6000); await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(800);
    await p.locator('.q-menu .q-item:visible',{hasText:'ZZAUTOTEST ST22b North'}).first().locator('text=edit').first().click(); await H.wait(2000);
    await p.locator('.q-dialog input[aria-label="Address 2"]').fill('Unit 2'); await delay(true); await p.locator('[data-test-id=button_save_ship_to_address]').click(); await p.waitForTimeout(1200);
    N.c6_choice=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); return d?d.innerText.replace(/\s+/g,' ').trim().slice(0,300):null;}); await H.shot(o,'c6b-edit-address-update-open-work-orders-question.png','After Save in Edit Address: the question about open work orders using this address');
    await p.locator('.q-dialog button:visible',{hasText:'Just The Saved Address'}).first().click(); await p.waitForTimeout(1000);
    N.c6_during=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>({text:d.innerText.replace(/\s+/g,' ').trim().slice(0,250),buttons:[...d.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.innerText.replace(/\s+/g,' ').trim()+(b.disabled||b.classList.contains('disabled')?' [disabled]':'')+(b.querySelector('.q-spinner')?' [spinner]':'')),inputsDisabled:[...d.querySelectorAll('input')].filter(i=>i.disabled).length})));
    await H.shot(o,'c6c-edit-address-during-slowed-save.png','Edit Address 1 s after choosing "Just The Saved Address", save slowed by 5 s'); await p.waitForTimeout(6500); N.c6_after=await state(); await H.shot(o,'c6d-after-edit-address-save.png','After the slowed Edit Address save finished'); await delay(false); });
  N.c_saves=saves.slice();
} finally {
  await delay(false).catch(()=>{}); await H.b.ctx.setOffline(false).catch(()=>{}); saveObs(o);
  try{ await H.b.browser.close(); }catch{}
  H=await boot(); p=H.p;
  await toggleTo(true,'r3x-review-restored');
  // (h) part sale menu and (g) new customer, review now ON again
  N.reviewFinal=await reviewApi(); N.woA_final=(await H.call('GET','/work-orders/view/'+A.id)).body?.data?.work_order?.status; N.woB_final=(await H.call('GET','/work-orders/view/'+B.id)).body?.data?.work_order?.status;
  saveObs(o); await H.b.browser.close();
}
console.log(JSON.stringify({settings:o.settings.filter(s=>s.pass===3),notes3:N},null,1).slice(0,20000));
