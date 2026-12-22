import {toCompany} from './SW.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const cdp=await H.ctx.newCDPSession(p); await cdp.send('Emulation.setTimezoneOverride',{timezoneId:'America/Edmonton'});
  R.sw=await toCompany(ctx,'QA 1 CA'); if(!R.sw) throw new Error('not QA 1 CA');
  await p.setViewportSize({width:1440,height:1290});
  const openCm=async()=>{ await p.goto(QBO+'/app/creditmemo?txnId=500',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/CM-4408-13430|Credit Memo/,150); await p.waitForTimeout(12000); };
  const vis=async()=>{ const t=await txt(); return {water:/Water Street/.test(t), ship:(t.match(/[^|]{0,40}[Ss]hip[^|]{0,60}/g)||[]).slice(0,12)}; };
  // (b) the form's own gear
  await openCm(); R.b0=await vis();
  const gears=p.locator('button[aria-label="Settings"]').locator('visible=true'); R.gearN=await gears.count();
  if(R.gearN>1){ await gears.nth(R.gearN-1).click(); await p.waitForTimeout(4000); const t=await txt(); const i=t.search(/Customi[sz]e|Choose what you use|Your company/); R.gearPanel=t.slice(Math.max(0,i-100),i+1200); R.gearShip=(t.match(/[^|]{0,40}[Ss]hipping[^|]{0,60}/g)||[]).slice(0,10); await H.shot(o,'s92-qa1ca-cm4408-form-gear.png','QA 1 CA: credit memo CM-4408-13430, the gear on the form opened'); await p.keyboard.press('Escape'); await p.waitForTimeout(1500); }
  // (c) Sales → Sales form content → Shipping
  await p.goto(QBO+'/app/settings?p=Sales',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(20000);
  await p.getByText('Sales',{exact:true}).locator('visible=true').first().click().catch(()=>{}); await waitFor(/Sales form content/i,200); await p.waitForTimeout(4000);
  { const t=await txt(); const i=t.search(/Shipping \|/); R.shipBefore=t.slice(i,i+30); }
  if(/Shipping \| Off/.test(R.shipBefore)){
    await p.getByText('Preferred invoice terms').first().click(); await p.waitForTimeout(4000);
    R.editFields=await p.evaluate(()=>[...document.querySelectorAll('input[type=checkbox],[role=switch]')].filter(e=>(e.offsetParent||e.closest('label')?.offsetParent)).map(e=>[(e.getAttribute('aria-label')||e.closest('label')?.innerText||e.parentElement?.innerText||'').replace(/\s+/g,' ').trim().slice(0,60),e.checked??e.getAttribute('aria-checked')]).slice(0,30));
    let sw=p.locator('input[type=checkbox][aria-label*="Shipping" i],[role=switch][aria-label*="Shipping" i]').first();
    if(!(await sw.count())){ const row=p.locator('div,label').filter({hasText:/^Shipping$/}).last(); sw=row.locator('xpath=..').locator('input[type=checkbox],[role=switch]').first(); }
    R.swFound=await sw.count();
    if(R.swFound){ await sw.click({force:true}); await p.waitForTimeout(1500); await H.shot(o,'s93-qa1ca-sales-shipping-on-before-save.png','QA 1 CA: Account and settings → Sales → Sales form content, Shipping switched On, before Save');
      await p.getByRole('button',{name:/^Save$/}).locator('visible=true').first().click(); await p.waitForTimeout(7000); }
    { const t=await txt(); const i=t.search(/Shipping \|/); R.shipAfter=t.slice(i,i+30); }
    await H.shot(o,'s94-qa1ca-sales-shipping-after-save.png','QA 1 CA: Sales form content after Save');
  }
  await openCm(); R.c1=await vis(); R.c1Links=await p.evaluate(()=>[...document.querySelectorAll('a,button,label')].filter(e=>e.offsetParent).map(e=>(e.innerText||'').trim()).filter(x=>/ship/i.test(x)).slice(0,10));
  await H.shot(o,'s95-qa1ca-cm4408-form-after-shipping-on.png','QA 1 CA: credit memo CM-4408-13430 opened after Shipping was turned On',{fullPage:true});
};
