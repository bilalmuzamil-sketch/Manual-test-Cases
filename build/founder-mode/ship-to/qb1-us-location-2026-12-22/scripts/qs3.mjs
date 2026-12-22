export default async({H,p,o,R,waitFor,dump,QBO})=>{
  const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const tag=process.env.CO||'qa1us'; const CHANGE=process.env.AUTOOFF==='1';
  await p.goto(QBO+'/app/settings?p=Advanced',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(20000);
  await p.getByText('Advanced',{exact:true}).first().click().catch(()=>{}); R.adv=await waitFor(/Automatically apply credits/i,200);
  { const t=await txt(); const i=t.search(/Automation/); R.autoBefore=t.slice(i,i+300); }
  if(CHANGE && /apply credits \| On|apply bill payments \| On/.test(R.autoBefore)){
    const sec=p.locator('section,div').filter({hasText:/^Automation/}).filter({hasText:'Automatically apply credits'}).last();
    await p.getByText('Automatically apply credits').first().click(); await p.waitForTimeout(3000);
    R.editFields=await p.evaluate(()=>[...document.querySelectorAll('input[type=checkbox],[role=switch]')].filter(e=>e.offsetParent||e.closest('label')?.offsetParent).map(e=>[(e.getAttribute('aria-label')||e.closest('label')?.innerText||e.parentElement?.innerText||'').replace(/\s+/g,' ').trim().slice(0,80),e.checked??e.getAttribute('aria-checked')]));
    await H.shot(o,`f06-${tag}-automation-edit-before.png`,`${tag}: Advanced → Automation opened for editing, before the change`);
    for(const lab of ['Automatically apply credits','Automatically apply bill payments']){
      const sw=p.locator(`input[type=checkbox][aria-label*="${lab}" i], [role=switch][aria-label*="${lab}" i]`).first();
      if(await sw.count()){ const on=await sw.isChecked().catch(async()=>(await sw.getAttribute('aria-checked'))==='true'); if(on){ await sw.click({force:true}); R['turnedOff '+lab]=true; } }
      else { const row=p.locator('label,div').filter({hasText:new RegExp('^'+lab)}).last(); const cb=row.locator('input[type=checkbox],[role=switch]').first(); if(await cb.count()){ if(await cb.isChecked().catch(()=>false)){ await cb.click({force:true}); R['turnedOff '+lab]='row'; } } else R['notFound '+lab]=true; } }
    await p.waitForTimeout(1500); await H.shot(o,`f07-${tag}-automation-edit-after.png`,`${tag}: Automation switches turned off, before Save`);
    await p.getByRole('button',{name:/^Save$/}).locator('visible=true').first().click(); await p.waitForTimeout(6000);
    const done=p.getByRole('button',{name:/^Done$/}).locator('visible=true').first(); 
    { const t=await txt(); const i=t.search(/Automation/); R.autoAfter=t.slice(i,i+300); }
    await H.shot(o,`f08-${tag}-automation-after-save.png`,`${tag}: Advanced → Automation after Save`);
  }
  await p.getByText('Sales',{exact:true}).locator('visible=true').first().click().catch(()=>{}); R.salesLoaded=await waitFor(/Sales form content|Customize the way forms look/i,200); await p.waitForTimeout(4000);
  { const t=await txt(); const i=t.search(/Sales form content/); R.sales=t.slice(Math.max(0,i),i+1200); }
  await H.shot(o,`f09-${tag}-settings-sales.png`,`${tag}: Settings → Account and settings → Sales (Sales form content)`,{fullPage:true});
};
