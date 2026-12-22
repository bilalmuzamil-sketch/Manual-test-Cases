export default async({H,p,o,R,waitFor,dump,QBO})=>{
  const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  await p.goto(QBO+'/app/invoices',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/19872/i,150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{});
  const row=p.locator('tr,[role=row]').filter({hasText:/S-19872-13430/}).first(); await row.getByText('View/Edit').first().click();
  R.formLoaded=await waitFor(/Invoice no|Invoice #|Terms|Bill to/i,150); await p.waitForTimeout(10000); R.url=p.url().replace(/txnId=\d+/,m=>m);
  const t=await txt(); const i=t.search(/Invoice no|Invoice #|Customer\b/); R.form=t.slice(Math.max(0,i-300),i+6000);
  R.formFields=await p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>[(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||e.placeholder||'').replace(/\s+/g,' ').trim(),e.type==='checkbox'?e.checked:e.value]).filter(x=>x[0]||x[1]).slice(0,80));
  R.links=await p.evaluate(()=>[...document.querySelectorAll('a,button')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(x=>/ship|math|tax|address/i.test(x)).slice(0,40));
  await H.shot(o,'q02-qa1us-proof-invoice-form.png','QA 1 US: Sales → Invoices → S-19872-13430 → View/Edit (the open invoice form)',{fullPage:true});
  const m=p.getByText(/See the math/i).first(); if(await m.count()){ await m.click(); await p.waitForTimeout(6000); const t2=await txt(); const j=t2.search(/math|Tax rate|calculat/i); R.math=t2.slice(Math.max(0,j-200),j+2500); await H.shot(o,'q03-qa1us-proof-invoice-see-the-math.png','QA 1 US: the proof invoice, "See the math" opened'); }
};
