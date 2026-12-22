// generic: open a standard report by name, try to add a column matching COLRE, read rows matching ROWRE
export async function tryReport(ctx,X,name,opts){ const {H,p,o,R,waitFor,QBO}=ctx; const key=String(name).replace(/\W+/g,'_'); const out=R['rep_'+key]={};
  try{
    await p.goto(QBO+'/app/standardreports',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Standard reports/,150); await p.waitForTimeout(10000);
    const L=()=>(name instanceof RegExp? p.getByText(name):p.getByText(name,{exact:true})).locator('visible=true').first(); let link=L();
    for(let i=0;i<12&&!(await link.count());i++){ await p.mouse.wheel(0,2000); await p.waitForTimeout(1200); link=L(); }
    if(!(await link.count())) out.taxNames=(await X.txt()).split(' | ').filter(s=>/tax/i.test(s)).slice(0,40);
    if(!(await link.count())){ out.err='not in list'; return out; }
    await link.scrollIntoViewIfNeeded(); await link.click(); await p.waitForTimeout(25000); out.url=p.url(); out.title=(await link.innerText().catch(()=>''))||null;
    if(opts.period){ const per=p.locator('input[aria-label*="period" i],[aria-label*="Report period" i]').locator('visible=true').first(); out.periodField=await per.count(); }
    out.btns=await p.evaluate(()=>[...document.querySelectorAll('button,[role=button]')].filter(e=>e.offsetParent).map(e=>((e.innerText||'').trim()||e.getAttribute('aria-label')||'').replace(/\s+/g,' ')).filter(Boolean).slice(0,60));
    if(opts.shot0) await H.shot(o,opts.shot0,opts.what0,{fullPage:true});
    if(opts.colre){
      const cz=p.locator('button,[role=button]').filter({hasText:/^\s*Customi[sz]e\s*$/}).locator('visible=true').first(); if(await cz.count()){ await cz.click(); await p.waitForTimeout(6000); }
      for(const lab of [/^Rows\/Columns$/,/^Change columns$/]){ const l=p.getByText(lab).locator('visible=true').first(); if(await l.count()){ await l.click().catch(()=>{}); await p.waitForTimeout(3000); } }
      out.colOptions=await p.evaluate((re)=>{ const r=new RegExp(re,'i'); return [...document.querySelectorAll('label,li,span,div')].filter(e=>e.offsetParent&&!e.children.length&&r.test(e.textContent)).map(e=>e.textContent.trim()).slice(0,20); },opts.colre);
      out.allCols=await p.evaluate(()=>[...document.querySelectorAll('input[type=checkbox]')].filter(e=>e.offsetParent||e.closest('label')?.offsetParent).map(e=>(e.getAttribute('aria-label')||e.closest('label')?.innerText||'').trim()).filter(Boolean).slice(0,80));
      if(opts.shot1) await H.shot(o,opts.shot1,opts.what1);
      const want=(out.colOptions||[]).find(t=>new RegExp(opts.colre,'i').test(t));
      if(want){ const cb=p.getByLabel(want,{exact:true}).locator('visible=true').first(); if(await cb.count()) await cb.check({force:true}).catch(async()=>cb.click({force:true})); else await p.getByText(want,{exact:true}).locator('visible=true').first().click({force:true}); out.ticked=want; await p.waitForTimeout(1500);
        const run=p.locator('button').filter({hasText:/^\s*Run report\s*$/}).locator('visible=true').first(); if(await run.count()) await run.click(); else await p.keyboard.press('Escape'); await p.waitForTimeout(20000); }
      else await p.keyboard.press('Escape');
    }
    const t=await X.txt(); if(opts.rowre){ const re=new RegExp(opts.rowre,'g'); out.rows=[]; let m; while((m=re.exec(t))&&out.rows.length<8) out.rows.push(t.slice(Math.max(0,m.index-250),m.index+350)); }
    if(opts.findre) out.found=(t.match(new RegExp(opts.findre,'g'))||[]).slice(0,10);
    if(opts.shot2) await H.shot(o,opts.shot2,opts.what2,{fullPage:true});
  }catch(e){ out.err=String(e).slice(0,250); }
  return out; }
