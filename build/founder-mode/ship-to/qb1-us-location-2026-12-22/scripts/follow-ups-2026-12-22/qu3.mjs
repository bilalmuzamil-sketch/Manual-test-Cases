import {toCompany} from './SW.mjs'; import {mk} from './qx.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const X=mk(ctx,'/tmp/claude-0/s/009377708766/scratchpad/us/qu3'); await X.tz();
  const bodies=[]; p.on('response',async r=>{ try{ if(!/json/.test(r.headers()['content-type']||'')) return; const t=await r.text(); if(/S-2090[12]|CM-4411/.test(t)&&t.length<3000000) bodies.push(t); }catch{} });
  const txnOf=(ref)=>{ for(const t of bodies){ let i=t.indexOf(ref); while(i>=0){ const win=t.slice(Math.max(0,i-1500),i+1500); const m=win.match(/"(?:txnId|TxnId|transactionId|id)"\s*:\s*"?(\d{2,6})"?/g); if(m) return m.map(x=>x.match(/(\d+)/)[1]); i=t.indexOf(ref,i+1); } } return null; };
  R.sw=await toCompany(ctx,'QA 1 US'); if(!R.sw) throw new Error('not QA 1 US'); await p.setViewportSize({width:1440,height:1290});
  const vis=async()=>p.evaluate(()=>[...document.querySelectorAll('a,button,[role=button],span,label')].filter(e=>e.offsetParent&&!e.children.length&&/ship|history|math|audit|location of sale/i.test(e.textContent)).map(e=>e.textContent.trim()).filter((v,i,a)=>a.indexOf(v)===i).slice(0,25));
  const fields=async()=>p.evaluate(()=>[...document.querySelectorAll('input,textarea')].filter(e=>e.offsetParent&&e.value&&e.type!=='hidden'&&e.type!=='checkbox').map(e=>[(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||e.id||'').replace(/\s+/g,' ').slice(0,50),e.value.replace(/\n/g,' / ')]).slice(0,40));
  const docs=[['oakInv','/app/invoices','S-20901-13430',/Add shipping info/i,'s101','QA 1 US: Sales → Invoices → S-20901-13430 → View/Edit, as opened (ShopView Ship To: ZZAUTOTEST QBUS Oakland Yard, 1 Frank H Ogawa Plaza, Suite 300, Oakland, California 94612)','s102','QA 1 US: invoice S-20901-13430 after pressing "Add shipping info"'],
    ['oakCm','/app/sales','CM-4411-13430',/Shipping information/i,'s104','QA 1 US: Sales → All sales → CM-4411-13430 → View/Edit, as opened (store credit for S-20901)','s105','QA 1 US: credit memo CM-4411-13430 after pressing "+ Shipping information"'],
    ['txInv','/app/invoices','S-20902-13430',/Add shipping info/i,'s106','QA 1 US: Sales → Invoices → S-20902-13430 → View/Edit, as opened (ShopView Ship To Austin, Texas; ShopView tax "ZZAUTOTEST Ship To US TX 12%" mapped to QuickBooks "Out of scope")','s107','QA 1 US: invoice S-20902-13430 after pressing "Add shipping info"']];
  for(const [tag,list,ref,linkRe,sa,wa,sb,wb] of docs){ const kind=/CM-/.test(ref)?'creditmemo':'invoice'; const S=R[tag]={ref}; try{
    X.net.tag=tag; await p.goto(QBO+list,{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(new RegExp(ref),150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{}); await X.closeTour();
    const row=p.locator('tr,[role=row]').filter({hasText:ref}).first(); await row.getByText('View/Edit').first().click({timeout:20000}).catch(async()=>{ await row.getByText('View/Edit').first().click({force:true}); });
    await p.waitForTimeout(30000); S.url=p.url();
    S.head=(await X.txt()).match(/(Invoice|Credit memo|Credit Memo)[^|]{0,40}/i)?.[0]; S.links=await vis(); S.before=await fields(); await H.shot(o,sa+'-'+tag+'-as-opened.png',wa,{fullPage:true});
    const l=p.getByText(linkRe).locator('visible=true').first(); S.linkFound=await l.count(); if(S.linkFound){ S.linkText=(await l.innerText()).trim(); await l.click(); await p.waitForTimeout(6000); S.after=await fields(); S.links2=await vis(); await H.shot(o,sb+'-'+tag+'-shipping-shown.png',wb,{fullPage:true}); }
    S.totals=(await X.txt()).match(/Subtotal[^]{0,400}/)?.[0];
    if(kind==='invoice'){ const m=p.getByText(/^See the math$/).locator('visible=true').first(); if(await m.count()){ await m.click(); await p.waitForTimeout(4000); S.math=(await X.txt()).match(/(Sales tax rate|See the math)[^]{0,700}/)?.[0]; await H.shot(o,(tag==='oakInv'?'s103':'s108')+'-'+tag+'-see-the-math.png',`QA 1 US: ${tag==='oakInv'?'S-20901':'S-20902'}, "See the math" opened`); await p.keyboard.press('Escape'); await p.waitForTimeout(1500); }
      const hb=p.locator('button[aria-label*="istory" i],button[aria-label*="activity" i]').locator('visible=true').first(); S.histBtn=await hb.count(); if(S.histBtn&&tag==='txInv'){ await hb.click(); await p.waitForTimeout(6000); S.hist=(await X.txt()).slice(-1500); await H.shot(o,'s109-txInv-history.png','QA 1 US: invoice S-20902-13430, the history button beside the title'); } }
  }catch(e){ S.err=String(e).slice(0,200); } }
  // tax reports from Sales Tax → Sales tax returns → Reports
  try{ await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Overview/,150); await p.waitForTimeout(8000);
    await p.getByText('Sales tax returns',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(12000);
    const rb=p.locator('button').filter({hasText:/^\s*Reports\s*$/}).locator('visible=true').first(); await rb.click(); await p.waitForTimeout(3000);
    R.repMenu=await p.evaluate(()=>[...document.querySelectorAll('[role=menuitem],[role=option],li,a')].filter(e=>e.offsetParent).map(e=>(e.innerText||'').trim()).filter(t=>t&&t.length<60&&/tax|sales|report/i.test(t)).slice(0,20));
    await H.shot(o,'s113-qa1us-sales-tax-returns-reports-menu.png','QA 1 US: Sales Tax → Sales tax returns → Reports (menu open)');
    const items=[...new Set(R.repMenu)].filter(t=>/liabilit|taxable|by agency|detail|summary/i.test(t)).slice(0,3); R.repTried=items; let n=114;
    for(const it of items){ const S=R['rep_'+it.replace(/\W+/g,'_')]={};
      try{ await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Overview/,150); await p.waitForTimeout(6000); await p.getByText('Sales tax returns',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(10000);
        await p.locator('button').filter({hasText:/^\s*Reports\s*$/}).locator('visible=true').first().click(); await p.waitForTimeout(2500);
        const pg=ctx.H.ctx.waitForEvent('page',{timeout:8000}).catch(()=>null); await p.getByText(it,{exact:true}).locator('visible=true').first().click(); const np=await pg; const P=np||p; await P.waitForTimeout(30000);
        S.url=P.url(); const t=(await P.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | ').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>');
        S.found=(t.match(/Out of scope[^|]*|California Department[^|]*|Arizona Department[^|]*|S-2090\d[^|]*|Texas[^|]*/g)||[]).slice(0,14); const i=t.search(/Out of scope|S-20902|California Department/); S.ctx=i<0?t.slice(0,1500):t.slice(Math.max(0,i-600),i+1200);
        const f=`s${n++}-qa1us-${it.toLowerCase().replace(/\W+/g,'-')}.png`; if(np){ await np.screenshot({path:'/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-us-location-2026-12-22/'+f,fullPage:true}); S.shotFile=f+' (new tab, not masked: check)'; await np.close(); } else await H.shot(o,f,'QA 1 US: Sales Tax → Sales tax returns → Reports → '+it,{fullPage:true}); }catch(e){ S.err=String(e).slice(0,200); } }
  }catch(e){ R.repErr=String(e).slice(0,200); }
  R.net=X.net.hits;
};
