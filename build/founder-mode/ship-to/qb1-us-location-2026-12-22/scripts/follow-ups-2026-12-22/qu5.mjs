import {toCompany} from './SW.mjs'; import {mk} from './qx.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const X=mk(ctx,'/tmp/claude-0/s/009377708766/scratchpad/us/qu5'); await X.tz();
  R.sw=await toCompany(ctx,process.env.CO||'QA 1 US'); if(!R.sw) throw new Error('switch'); await p.setViewportSize({width:1440,height:1290});
  let n=+(process.env.N0||114);
  for(const q of (process.env.QS||'Sales tax liability|Taxable sales detail|Audit log').split('|')){ const S=R['q_'+q.replace(/\W+/g,'_')]={};
    try{ await p.goto(QBO+'/app/homepage',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(15000);
      const box=p.locator('input[placeholder*="Navigate" i],input[placeholder*="Search" i],input[aria-label*="Search" i]').locator('visible=true').first(); await box.click(); await box.fill(q); await p.waitForTimeout(8000);
      S.results=await p.evaluate(()=>[...document.querySelectorAll('[role=option],[role=menuitem],li,a')].filter(e=>e.offsetParent).map(e=>(e.innerText||'').replace(/\s+/g,' ').trim()).filter(t=>t&&t.length<90).slice(0,25));
      const hit=p.locator('[role=option],li,a,div,button').filter({hasText:/Standard/}).filter({hasText:new RegExp(q,'i')}).locator('visible=true').last(); S.hitN=await hit.count();
      if(!S.hitN){ await H.shot(o,`s${n++}-${(process.env.CO||'QA 1 US').replace(/\s/g,'').toLowerCase()}-search-${q.toLowerCase().replace(/\W+/g,'-')}.png`,`${process.env.CO||'QA 1 US'}: top search "${q}"`); continue; }
      S.hitText=(await hit.innerText()).replace(/\s+/g,' ').trim(); await hit.click(); await p.waitForTimeout(35000); S.url=p.url();
      const t=await X.txt(); S.found=(t.match(/Out of scope[^|]*|California Department[^|]*|Arizona Department[^|]*|Texas[^|]*|S-2090\d[^|]*|CM-4411[^|]*/g)||[]).slice(0,16); const i=t.search(/Out of scope|S-20902|Texas|California Department/); S.ctx=i<0?t.slice(0,1800):t.slice(Math.max(0,i-700),i+1500);
      await H.shot(o,`s${n++}-${(process.env.CO||'QA 1 US').replace(/\s/g,'').toLowerCase()}-${q.toLowerCase().replace(/\W+/g,'-')}.png`,`${process.env.CO||'QA 1 US'}: top search "${q}" → ${S.hitText}`,{fullPage:true}); }catch(e){ S.err=String(e).slice(0,200); } }
};
