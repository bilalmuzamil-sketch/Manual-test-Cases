export default async({H,p,o,R,waitFor,dump,QBO})=>{
  await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Get started|Business address|Bulk matching/i,150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{});
  if(await p.getByRole('button',{name:'Get started'}).count()){ await p.getByRole('button',{name:'Get started'}).click(); await waitFor(/Business address/i,90); }
  if(await p.getByText('Business address').count()){ await p.getByRole('button',{name:'Next'}).click(); await waitFor(/Bulk matching/i,90); await p.waitForTimeout(6000); }
  const want=[/California Department of Tax and Fee Administration/i,/Arizona Department of Revenue/i,/Arizona Department of Revenue/i]; const typed=['California','Arizona','Arizona']; R.picks=[];
  const boxes=p.locator('input[aria-label^="New Agency TypeAhead"]'); R.nBoxes=await boxes.count();
  for(let i=0;i<R.nBoxes;i++){ const b=boxes.nth(i); await b.scrollIntoViewIfNeeded(); await b.click(); await b.fill(typed[i]); await p.waitForTimeout(4000);
    const opts=await p.evaluate(()=>[...document.querySelectorAll('[role=option],[role=listbox] li,.typeahead li, ul[class*=menu] li')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,15));
    const pick=opts.find(t=>want[i].test(t)); R.picks.push({row:i,typed:typed[i],offered:opts,picked:pick||null});
    if(pick){ await p.locator('[role=option],[role=listbox] li,.typeahead li, ul[class*=menu] li').filter({hasText:pick}).locator('visible=true').first().click(); await p.waitForTimeout(1500); } else { await p.keyboard.press('Escape'); } }
  await dump('mapped'); await H.shot(o,'u05-sales-tax-step2-agencies-chosen.png','Step 2 with the new agency chosen for each old rate',{fullPage:true});
  if(R.picks.some(x=>!x.picked)) throw new Error('an agency was not found; stopped before Next');
  await p.getByRole('button',{name:'Next'}).click(); await p.waitForTimeout(15000); await dump('afterNext'); await H.shot(o,'u06-sales-tax-after-step2-next.png','After Next on step 2',{fullPage:true});
  for(let k=0;k<3;k++){ const fin=p.getByRole('button',{name:/^(Finish|Done|Save|Got it|Continue|Next)$/}); if(!(await fin.count())) break; const name=(await fin.first().innerText()).trim(); R['clicked'+k]=name; await fin.first().click(); await p.waitForTimeout(15000); await dump('after'+k); }
  await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Sales tax/i,120); await p.waitForTimeout(10000); await dump('final'); await H.shot(o,'u07-sales-tax-after-setup.png','Sales Tax page after the set-up',{fullPage:true}); };
