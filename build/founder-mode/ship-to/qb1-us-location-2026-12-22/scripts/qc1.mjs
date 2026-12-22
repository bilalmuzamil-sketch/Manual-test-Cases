import {toCompany} from './SW.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  R.switched=await toCompany(ctx,'QA 1 CA'); if(!R.switched) throw new Error('could not reach QA 1 CA');
  await p.goto(QBO+'/app/invoices',{waitUntil:'domcontentloaded',timeout:60000}); R.found=await waitFor(/19873/,150);
  { const t=await txt(); const i=t.search(/DATE\s+NO\./); R.list=t.slice(i,i+1500); }
  await H.shot(o,'c11-qa1ca-invoices-list.png','QA 1 CA: Sales → Invoices list');
  if(R.found){ const row=p.locator('tr,[role=row]').filter({hasText:/19873/}).first(); await row.getByText('View/Edit').first().click(); await waitFor(/Invoice no|Bill to/i,150); await p.waitForTimeout(10000);
    R.invFields=await p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>[(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||'').replace(/\s+/g,' ').trim(),e.type==='checkbox'?e.checked:e.value]).filter(x=>x[1]!==''&&x[1]!==false&&!/^Invoice [SP]/.test(x[0])).slice(0,60));
    R.invLinks=await p.evaluate(()=>[...document.querySelectorAll('a,button')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(x=>/ship|math|tax|address/i.test(x)).slice(0,20));
    { const t=await txt(); const i=t.lastIndexOf('Subtotal'); R.invTotals=t.slice(i,i+500); }
    await H.shot(o,'c12-qa1ca-sd-invoice-form.png','QA 1 CA: the South Dallas invoice S13430-19873 opened (View/Edit)',{fullPage:true}); }
  // credit memo: via customer
  await p.goto(QBO+'/app/customers',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(12000);
  const box=p.locator('#simple-search-input').last(); if(await box.count()){ await box.fill('ZZAUTOTEST ST-QBCA'); await p.keyboard.press('Enter'); await p.waitForTimeout(7000); }
  const l=p.getByText('ZZAUTOTEST ST-QBCA Labor',{exact:true}).first(); R.custFound=await l.count();
  if(R.custFound){ await l.click({force:true}); await p.waitForTimeout(12000); const t=await txt(); const i=t.search(/Transaction List|DATE\s+TYPE/); R.custTx=t.slice(Math.max(0,i),i+1500); await H.shot(o,'c13-qa1ca-customer-transactions.png','QA 1 CA: customer ZZAUTOTEST ST-QBCA Labor, Transaction List',{fullPage:true});
    const cm=p.locator('tr,[role=row]').filter({hasText:/Credit Memo/}).first(); if(await cm.count()){ await cm.click(); await waitFor(/Credit Memo|Credit memo/,120); await p.waitForTimeout(10000);
      R.cmFields=await p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>[(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||'').replace(/\s+/g,' ').trim(),e.type==='checkbox'?e.checked:e.value]).filter(x=>x[1]!==''&&x[1]!==false).slice(0,50));
      R.cmLinks=await p.evaluate(()=>[...document.querySelectorAll('a,button')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(x=>/ship|math|tax|address/i.test(x)).slice(0,20));
      { const t=await txt(); const i=t.lastIndexOf('Subtotal'); R.cmTotals=t.slice(i,i+400); }
      await H.shot(o,'c14-qa1ca-sd-credit-memo-form.png','QA 1 CA: the credit memo for the South Dallas invoice (open form)',{fullPage:true}); } }
};
