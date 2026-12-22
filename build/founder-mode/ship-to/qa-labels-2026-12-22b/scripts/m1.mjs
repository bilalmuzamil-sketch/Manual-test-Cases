import {boot,obs,saveObs,st,saveSt,API,OUT} from './L.mjs';
import fs from 'fs';
const o=obs(); const S=st(); const N=o.notes; const step=async(name,fn)=>{ try{ await fn(); }catch(e){ N['ERR_'+name]=String(e).split('\n')[0].slice(0,250); saveObs(o); } };
let H=await boot(); let p=H.p;
const reviewApi=async()=>(await H.call('GET','/organizations/settings')).body?.data?.requireReview;
const toggleTo=async(want,tag)=>{
  await H.go('/administration/settings',6000); await p.locator('[data-test-id=tab_settings]').click(); await H.wait(2500);
  const tg=p.locator('[data-test-id=input_require_review]'); await tg.scrollIntoViewIfNeeded();
  const before=await reviewApi(); await H.shot(o,`${tag}-1-settings-before.png`,`Settings → Work Orders: Require Review Before Completion before the change (API value ${before})`);
  if(before!==want){ await tg.click(); await H.wait(1500);
    const dlg=await p.evaluate(()=>{const d=document.querySelector('.q-dialog'); return d?d.innerText.replace(/\s+/g,' ').trim().slice(0,400):null;}); N[tag+'_confirmText']=dlg;
    if(dlg){ await H.shot(o,`${tag}-2-confirm-window.png`,'The confirmation window the toggle opens'); const btns=p.locator('.q-dialog button'); const n=await btns.count(); let clicked=null;
      for(let i=n-1;i>=0;i--){ const t=(await btns.nth(i).innerText()).trim(); if(t && !/cancel|close/i.test(t)){ await btns.nth(i).click(); clicked=t; break; } } N[tag+'_confirmClicked']=clicked; await H.wait(3000); } }
  const after=await reviewApi(); await tg.scrollIntoViewIfNeeded(); await H.shot(o,`${tag}-3-settings-after.png`,`Settings → Work Orders: Require Review Before Completion after the change (API value ${after})`);
  o.settings.push({tag,want,before,after,at:new Date().toISOString(),via:'Settings → Work Orders toggle'}); saveObs(o);
  if(after!==want){ const s=(await H.call('GET','/organizations/settings')).body.data; const RO=['id','organizationId','internalWorkOrdersFirstEnabledAt','internalWorkOrdersFirstClosedAt','internalWorkOrdersAvailable','hasInternalCustomers','quickbooksConnectedAnyLocation','accountingHubEnabled']; for(const k of RO) delete s[k]; s.requireReview=want; const r=await H.call('POST','/organizations/settings/change',s); const a2=await reviewApi(); o.settings.push({tag:tag+'-api-fallback',want,status:r.status,after:a2,at:new Date().toISOString()}); saveObs(o); if(a2!==want) throw new Error('setting not changed '+tag); }
};
const barState=async()=>p.evaluate(()=>{ const pick=s=>{const e=document.querySelector(s); return e?{vis:!!e.offsetParent,text:(e.innerText||'').replace(/\s+/g,' ').trim(),disabled:e.disabled||e.getAttribute('aria-disabled')||null,cls:(e.className||'').toString().match(/disabled|loading|busy/g)||null}:null;};
  return {bulkCreate:pick('[data-test-id=button_bulk_create_invoice]'),bar:[...document.querySelectorAll('[data-test-id^=button_bulk]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-test-id')+' = '+e.innerText.replace(/\s+/g,' ').trim()),
    header:pick('[data-test-id=button_create_invoice_header]'),finance:pick('[data-test-id=button_create_invoice]'),shipTo:(()=>{const e=document.querySelector('[data-test-id=select_ship_to]'); if(!e) return null; const f=e.closest('.q-field'); return {disabled:e.disabled, readonly:e.readOnly, fieldCls:(f?.className||'').match(/disabled|readonly|loading|focused/g), shown:(f?.innerText||'').replace(/\s+/g,' ').trim().slice(0,80)};})(),
    toasts:[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.replace(/\s+/g,' ').trim())}; });
const A=S.woA, B=S.woB; let delayOn=false; const timings=[];
const setDelay=async(on)=>{ if(on && !delayOn){ await p.route(u=>/\/ship-to/.test(u.toString()) , async route=>{ const r=route.request(); if(r.method()==='GET') return route.continue(); const t=Date.now(); await new Promise(z=>setTimeout(z,5000)); await route.continue(); timings.push({m:r.method(),u:r.url().replace(API,''),delayedMs:Date.now()-t}); }); delayOn=true; } if(!on && delayOn){ await p.unroute(u=>true).catch(()=>{}); await p.unrouteAll({behavior:'ignoreErrors'}).catch(()=>{}); delayOn=false; } };
const pickShipTo=async(name)=>{ await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(700); await p.locator('.q-menu .q-item',{hasText:name}).first().click(); };
const tickAll=async()=>{ const h=p.locator('thead [role=checkbox]').first(); const on=await h.getAttribute('aria-checked'); if(on!=='true') await h.click(); await p.waitForTimeout(800); };
try{
  await toggleTo(false,'00-review-off');
  // (a) lines bar on WO-A
  await step('a',async()=>{ await H.go(`/workorders/${A.id}/lines`,7000); N.a_before=await barState(); await H.shot(o,'a1-woA-lines-nothing-ticked.png',`ZZAUTOTEST work order ${A.number} Lines tab, nothing ticked (line 1 Complete $100, line 2 Approved)`);
    const rows=p.locator('tbody [role=checkbox]'); N.a_rowCheckboxes=await rows.count(); await rows.nth(N.a_rowCheckboxes-1).click(); await p.waitForTimeout(1200); N.a_tickUnfinished=await barState(); await H.shot(o,'a2-woA-tick-unfinished-line.png','Ticked only the unfinished line (line 2): the bar above the lines');
    await rows.nth(N.a_rowCheckboxes-1).click(); await p.waitForTimeout(800); await rows.nth(0).click(); await p.waitForTimeout(1200); N.a_tickCompleteOnly=await barState(); await H.shot(o,'a3-woA-tick-completed-line-only.png','Ticked only the completed line (line 1): the bar above the lines');
    await rows.nth(0).click(); await p.waitForTimeout(800); await tickAll(); N.a_tickAll=await barState(); await H.shot(o,'a4-woA-tick-all-lines.png','Ticked every line with the box in the column header: the bar above the lines');
    const bb=await p.locator('[data-test-id=button_bulk_create_invoice]').boundingBox().catch(()=>null); if(bb) await H.shot(o,'a5-woA-lines-bar-close-up.png','Close-up of the lines bar',{clip:{x:300,y:Math.max(0,bb.y-25),width:1290,height:bb.height+50}}); });
  // (b) Ship To field on the same page while lines are ticked
  await step('b',async()=>{ await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(1200); N.b_options=await H.vis('.q-menu .q-item'); N.b_state=await barState(); await H.shot(o,'b1-woA-shipto-list-open-with-lines-ticked.png','Same page: Ship To field list open while the lines stay ticked'); await p.keyboard.press('Escape'); await p.waitForTimeout(600); });
  // (f) the ... menu
  await step('f',async()=>{ await p.locator('[data-test-id=button_work_order_nav_bar_menu]').first().click(); await p.waitForTimeout(1200); N.f_menu=await H.vis('.q-menu .q-item'); await H.shot(o,'f1-woA-dots-menu.png','The "..." menu at the top right of the work order (unfinished line present)'); await p.keyboard.press('Escape'); await p.waitForTimeout(600); });
  // (d) real save time without slowing
  await step('d',async()=>{ const t=[]; const h=async r=>{ if(/\/ship-to/.test(r.url())&&r.request().method()!=='GET') t.push({status:r.status(),ms:Math.round(r.request().timing().responseEnd)}); }; p.on('response',h);
    await pickShipTo('ZZAUTOTEST ST22b Yard'); await H.wait(2500); await pickShipTo('This customer'); await H.wait(2500); await pickShipTo('ZZAUTOTEST ST22b North'); await H.wait(2500); p.off('response',h); N.d_realSaveMs=t; });
  // (c) slowed Ship To save, 5 s
  await step('c',async()=>{ await setDelay(true); await tickAll();
    await pickShipTo('ZZAUTOTEST ST22b Yard'); await p.waitForTimeout(1000); N.c1=await barState(); await H.shot(o,'c1-during-save-lines-bar-header-shipto.png','During a slowed Ship To save (1 s after picking "ZZAUTOTEST ST22b Yard"): lines bar, header Create invoice, Ship To field'); await p.waitForTimeout(5500);
    await pickShipTo('ZZAUTOTEST ST22b North'); await p.waitForTimeout(600); await p.locator('[data-test-id=button_work_order_nav_bar_menu]').first().click(); await p.waitForTimeout(700);
    N.c2_menu=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].filter(e=>e.offsetParent).map(e=>(e.getAttribute('data-test-id')||'')+' = '+e.innerText.replace(/\s+/g,' ').trim()+(e.classList.contains('disabled')||e.getAttribute('aria-disabled')==='true'?' [DISABLED]':''))); await H.shot(o,'c2-during-save-dots-menu.png','During a slowed Ship To save: the "..." menu (Create invoice, Print Work Order)'); await p.keyboard.press('Escape'); await p.waitForTimeout(5500);
    await p.locator('text=Finance').first().click(); await H.wait(3000); await pickShipTo('ZZAUTOTEST ST22b Yard'); await p.waitForTimeout(1000); N.c3=await barState(); await H.shot(o,'c3-during-save-finance-tab.png','During a slowed Ship To save: the Finance tab Create Invoice button and the Ship To field'); await p.waitForTimeout(5500);
    // Edit Address during its save
    await p.locator('[data-test-id=select_ship_to]').click(); await p.waitForTimeout(800);
    const item=p.locator('.q-menu .q-item',{hasText:'ZZAUTOTEST ST22b North'}).first(); await item.locator('text=edit').click(); await H.wait(2000);
    N.c6_dialog=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); return d?d.innerText.replace(/\s+/g,' ').trim().slice(0,300):null;});
    await p.locator('input[aria-label="Address 2"]').fill('Unit 2'); await p.locator('[data-test-id=button_save_ship_to_address]').click(); await p.waitForTimeout(1000);
    N.c6_during=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); return d?{text:d.innerText.replace(/\s+/g,' ').trim().slice(0,400),save:(()=>{const b=d.querySelector('[data-test-id=button_save_ship_to_address]'); return b?{disabled:b.disabled,cls:(b.className||'').match(/disabled|loading/g)}:null;})()}:null;});
    await H.shot(o,'c6-during-save-edit-address.png','During a slowed save of Edit Address (1 s after Save)'); await p.waitForTimeout(6000);
    N.c6_after=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); return d?d.innerText.replace(/\s+/g,' ').trim().slice(0,300):'no window';}); await H.shot(o,'c7-after-edit-address-save.png','After the slowed Edit Address save finished');
    if(N.c6_after!=='no window'){ const b=p.locator('.q-dialog button'); const n=await b.count(); N.c6_afterButtons=[]; for(let i=0;i<n;i++) N.c6_afterButtons.push((await b.nth(i).innerText()).trim()); }
    await setDelay(false); N.c_timings=timings; saveObs(o); });
  // (e) discount window on WO-B (online)
  await step('e',async()=>{ await p.keyboard.press('Escape'); await H.go(`/workorders/${B.id}/lines`,7000); N.e_header=await barState(); await H.shot(o,'e0-woB-before.png',`ZZAUTOTEST work order ${B.number}: $100 completed line, $500 work order discount`);
    await p.locator('[data-test-id=button_create_invoice_header]').click(); const t0=Date.now(); let pickOk=null;
    try{ await p.locator('[data-test-id=select_ship_to]').click({timeout:1500}); pickOk='list opened '+(Date.now()-t0)+' ms after the click'; }catch(e){ pickOk='could not click: '+String(e).split('\n')[0].slice(0,160); }
    N.e1_pickBeforeWindow=pickOk; await H.shot(o,'e1-woB-right-after-create-invoice.png','Right after clicking Create invoice at the top: trying the Ship To field'); await p.keyboard.press('Escape').catch(()=>{}); await p.waitForTimeout(2500);
    N.e2_window=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').trim().slice(0,400)));
    await H.shot(o,'e2-woB-discount-window-open.png','The window that opened after Create invoice');
    let pick2; try{ await p.locator('[data-test-id=select_ship_to]').click({timeout:2500}); pick2='clickable'; }catch(e){ pick2='not clickable: '+String(e).split('\n').find(l=>/intercept|visible|enabled/i.test(l))?.slice(0,200); } N.e2_pickWhileOpen=pick2; await H.shot(o,'e3-woB-try-shipto-while-window-open.png','Trying the Ship To field while the window is open');
    const cancel=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); if(await cancel.count()){ await cancel.first().click(); N.e2_cancelled=true; } await H.wait(2500);
    const inv=await H.call('GET','/work-orders/view/'+B.id); N.e_afterCancel={status:inv.body?.data?.work_order?.status, invoice:inv.body?.data?.invoice?.id||inv.body?.data?.work_order?.invoice_id||null}; });
  // (e) offline
  await step('eOff',async()=>{ await H.go(`/workorders/${B.id}/lines`,7000); await H.b.ctx.setOffline(true); N.eOff_at=new Date().toISOString();
    await pickShipTo('ZZAUTOTEST ST22b Yard'); await p.waitForTimeout(2500); N.eOff1=await barState(); await H.shot(o,'e4-offline-after-picking-shipto.png','Offline: 2.5 s after picking "ZZAUTOTEST ST22b Yard"');
    await p.locator('[data-test-id=button_create_invoice_header]').click({timeout:4000}).catch(e=>N.eOff_clickErr=String(e).split('\n')[0]); await p.waitForTimeout(3000);
    N.eOff2={state:await barState(),dialogs:await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').trim().slice(0,300)))}; await H.shot(o,'e5-offline-create-invoice-after-pick.png','Offline: after picking a Ship To, then clicking Create invoice');
    const c=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); if(await c.count()) await c.first().click(); await p.waitForTimeout(1000); });
  await step('eOff2',async()=>{ // fresh page while still offline is impossible; reopen online, then go offline and click Create invoice first
    await H.b.ctx.setOffline(false); await H.go(`/workorders/${B.id}/lines`,7000); N.eOff2_shipToShown=(await barState()).shipTo; await H.b.ctx.setOffline(true);
    await p.locator('[data-test-id=button_create_invoice_header]').click({timeout:4000}).catch(e=>N.eOff3_clickErr=String(e).split('\n')[0]); await p.waitForTimeout(3000);
    N.eOff3={state:await barState(),dialogs:await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').trim().slice(0,300)))}; await H.shot(o,'e6-offline-create-invoice-first.png','Offline: Create invoice clicked first (no Ship To pick)');
    const c=p.locator('.q-dialog button',{hasText:/^\s*Cancel\s*$/}); if(await c.count()) await c.first().click(); await p.waitForTimeout(800); });
} finally {
  saveObs(o); try{ await H.b.browser.close(); }catch{}   // closed while still offline: nothing queued can resume
  H=await boot(); p=H.p;
  await toggleTo(true,'09-review-restored');
  const v=await H.call('GET','/work-orders/view/'+B.id); N.woB_final={status:v.body?.data?.work_order?.status,invoice:v.body?.data?.invoice?.id||v.body?.data?.work_order?.invoice_id||null,shipTo:JSON.stringify(v.body?.data?.work_order?.ship_to||v.body?.data?.ship_to||null).slice(0,200)};
  const inv=await H.call('GET','/work-orders/snapshot?'+new URLSearchParams({work_order_id:B.id,'pagination[page]':1,'pagination[rowsPerPage]':50,search:''})); N.woB_historyEvents=(inv.body?.data?.collection||[]).map(x=>x.event_id);
  saveObs(o); await H.b.browser.close();
}
console.log(JSON.stringify({settings:o.settings,notes:N},null,1).slice(0,12000));
