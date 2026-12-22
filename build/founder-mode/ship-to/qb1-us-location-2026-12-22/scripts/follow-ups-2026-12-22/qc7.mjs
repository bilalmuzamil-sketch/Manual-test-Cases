import {toCompany} from './SW.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const cdp=await H.ctx.newCDPSession(p); await cdp.send('Emulation.setTimezoneOverride',{timezoneId:'America/Edmonton'});
  R.sw=await toCompany(ctx,'QA 1 CA'); if(!R.sw) throw new Error('not QA 1 CA'); await p.setViewportSize({width:1440,height:1290});
  const sales=async()=>{ await p.goto(QBO+'/app/settings?p=Sales',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(20000);
    const nav=p.locator('[role=tab],[role=tablist] *,nav a,nav button,li a,li button').filter({hasText:/^\s*Sales\s*$/}).locator('visible=true');
    for(let i=0;i<await nav.count();i++){ await nav.nth(i).click().catch(()=>{}); if(await waitFor(/Sales form content/i,40)) break; }
    await waitFor(/Sales form content/i,150); await p.waitForTimeout(4000); const t=await txt(); const i=t.search(/Shipping \| (On|Off)/); return i<0?'?':t.slice(i,i+14); };
  const setShip=async(on)=>{ await p.getByText('Preferred invoice terms').first().click(); await p.waitForTimeout(5000);
    const cand=await p.evaluate(()=>[...document.querySelectorAll('input[type=checkbox],[role=switch],button[aria-pressed],button[role=switch]')].map((e,i)=>({i,lab:(e.getAttribute('aria-label')||e.id||'')+' / '+(e.closest('div')?.parentElement?.innerText||'').replace(/\s+/g,' ').slice(0,60),on:e.checked??e.getAttribute('aria-checked')})).filter(x=>/ship/i.test(x.lab)));
    R['cand'+on]=cand;
    let sw=p.locator('input[type=checkbox][aria-label*="hipping"],[role=switch][aria-label*="hipping"],input[type=checkbox][id*="hipping" i]').first();
    if(!(await sw.count())){ const lab=p.getByText('Shipping',{exact:true}).locator('visible=true').first(); sw=lab.locator('xpath=ancestor::*[.//input[@type="checkbox"] or .//*[@role="switch"]][1]').locator('input[type=checkbox],[role=switch]').first(); }
    R['swFound'+on]=await sw.count(); if(!R['swFound'+on]) return false;
    const cur=await sw.isChecked().catch(async()=>(await sw.getAttribute('aria-checked'))==='true'); if(cur!==on) await sw.click({force:true}); await p.waitForTimeout(1500);
    if(on) await H.shot(o,'s93-qa1ca-sales-shipping-on-before-save.png','QA 1 CA: Account and settings → Sales → Sales form content opened, Shipping switched On, before Save');
    { const sv=p.locator('button').filter({hasText:/^\s*Save\s*$/}).locator('visible=true'); R.saveN=await sv.count(); if(R.saveN) await sv.first().click(); else await p.getByText('Save',{exact:true}).locator('visible=true').first().click(); } await p.waitForTimeout(8000); return true; };
  R.before=await sales(); await H.shot(o,'s93a-qa1ca-sales-before.png','QA 1 CA: Account and settings → Sales, before the change');
  if(/Off/.test(R.before)){ R.changed=await setShip(true); R.afterOn=await sales(); await H.shot(o,'s94-qa1ca-sales-shipping-on.png','QA 1 CA: Account and settings → Sales after Shipping was turned On'); }
  await p.goto(QBO+'/app/creditmemo?txnId=500',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/CM-4408-13430/,150); await p.waitForTimeout(15000);
  { const t=await txt(); R.cmWater=/Water Street/.test(t); R.cmShip=(t.match(/[^|]{0,30}(Shipping to|Ship to|Ship via|Shipping address)[^|]{0,60}/gi)||[]).slice(0,8); }
  await H.shot(o,'s95-qa1ca-cm4408-form-after-shipping-on.png','QA 1 CA: credit memo CM-4408-13430 opened with Shipping On',{fullPage:true});
  await p.goto(QBO+'/app/invoice?txnId=499',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/S13430-19873/,150); await p.waitForTimeout(15000);
  { const t=await txt(); R.invWater=/Water Street/.test(t); R.invShip=(t.match(/[^|]{0,30}(Shipping to|Ship to|Ship via|Shipping address)[^|]{0,60}/gi)||[]).slice(0,8); }
  await H.shot(o,'s96-qa1ca-invoice-19873-with-shipping-on.png','QA 1 CA: invoice S13430-19873 opened with Shipping On',{fullPage:true});
  if(R.changed && !R.cmWater && process.env.KEEP!=='1'){ await sales(); R.reverted=await setShip(false); R.afterRevert=await sales(); }
};
