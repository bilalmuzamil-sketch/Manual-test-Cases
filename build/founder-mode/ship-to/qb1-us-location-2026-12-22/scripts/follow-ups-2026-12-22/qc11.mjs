import {toCompany} from './SW.mjs'; import {mk} from './qx.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const X=mk(ctx,'/tmp/claude-0/s/009377708766/scratchpad/us/qc11'); await X.tz();
  R.sw=await toCompany(ctx,'QA 1 CA'); if(!R.sw) throw new Error('not QA 1 CA'); await p.setViewportSize({width:1600,height:1200});
  await p.goto(QBO+'/app/standardreports',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Standard reports/,150); await p.waitForTimeout(10000);
  let link=p.getByText('Transaction List by Date',{exact:true}).locator('visible=true').first(); for(let i=0;i<10&&!(await link.count());i++){ await p.mouse.wheel(0,2000); await p.waitForTimeout(1200); }
  await link.scrollIntoViewIfNeeded(); await link.click(); await waitFor(/Transaction List by Date/,150); await p.waitForTimeout(30000);
  R.body=(await X.txt()).slice(0,2500); R.hasCm=/CM-4408/.test(await X.txt());
  const cz=p.locator('button').filter({hasText:/^\s*Customi[sz]e\s*$/}).locator('visible=true'); R.czN=await cz.count();
  // pick the report's own Customize (the one in the report toolbar, right of the date range)
  let clicked=false; for(let i=0;i<R.czN&&!clicked;i++){ const b=cz.nth(i); const box=await b.boundingBox(); if(box&&box.y>80&&box.y<400){ await b.click(); clicked=true; R.czIdx=i; } }
  await p.waitForTimeout(6000); R.panel=(await X.txt()).slice(-3500);
  const s=p.locator('input[placeholder*="Search" i]').locator('visible=true'); R.searchN=await s.count();
  for(let i=0;i<R.searchN;i++){ const ph=await s.nth(i).getAttribute('placeholder'); if(/column|field/i.test(ph||'')){ await s.nth(i).fill('ship'); await p.waitForTimeout(3000); R.searched=ph; } }
  R.shipOpts=await p.evaluate(()=>[...document.querySelectorAll('label,li,span,div,p')].filter(e=>e.offsetParent&&!e.children.length&&/ship/i.test(e.textContent)).map(e=>e.textContent.trim()).filter((v,i,a)=>a.indexOf(v)===i).slice(0,20));
  await H.shot(o,'s99a-qa1ca-transaction-list-by-date-customize.png','QA 1 CA: Reports → Transaction List by Date → Customize (report panel), columns searched for "ship"');
  const want=R.shipOpts.find(t=>/ship(ping)?\s*(to|address)/i.test(t)); if(want){ const cb=p.getByLabel(want,{exact:true}).locator('visible=true').first(); if(await cb.count()) await cb.check({force:true}).catch(async()=>cb.click({force:true})); else await p.getByText(want,{exact:true}).locator('visible=true').first().click({force:true}); R.ticked=want; await p.waitForTimeout(2000);
    const ap=p.locator('button').filter({hasText:/^\s*(Apply|Run report|Done|Save)\s*$/}).locator('visible=true').first(); if(await ap.count()){ R.applyBtn=(await ap.innerText()).trim(); if(R.applyBtn!=='Save') await ap.click(); } await p.waitForTimeout(20000);
    const t=await X.txt(); R.water=/Water Street/.test(t); R.ellis=/Ellis Street/.test(t); const i=t.search(/CM-4408/); R.cmRow=i<0?null:t.slice(Math.max(0,i-300),i+500);
    await H.shot(o,'s99b-qa1ca-transaction-list-by-date-with-shipping-column.png','QA 1 CA: Transaction List by Date with the shipping column added',{fullPage:true}); }
};
