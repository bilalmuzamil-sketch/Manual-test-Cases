import {toCompany} from './SW.mjs'; import fs from 'fs';
export default async(ctx)=>{ const {H,p,o,R,QBO}=ctx; const X='/tmp/claude-0/s/009377708766/scratchpad/us/qc5';
  fs.mkdirSync(X,{recursive:true});
  const cdp=await H.ctx.newCDPSession(p); await cdp.send('Emulation.setTimezoneOverride',{timezoneId:'America/Edmonton'});
  let tag='none'; const hits=[]; let pdfs=0;
  p.on('response',async r=>{ try{ const ct=r.headers()['content-type']||''; const u=r.url();
    if(/pdf/.test(ct)){ const b=await r.body(); const f=`${X}/${tag}-${++pdfs}.pdf`; fs.writeFileSync(f,b); hits.push({tag,pdf:f,u:u.split('?')[0].slice(0,120)}); return; }
    if(!/json/.test(ct)) return; const t=await r.text(); if(/4408|Water Street|19873/.test(t)){ const i=t.search(/Water Street|ShipAddr|shipAddr|shipping/i); hits.push({tag,u:u.split('?')[0].slice(0,140),len:t.length,water:/Water Street/.test(t),ship:(t.match(/"[A-Za-z]*[Ss]hip[A-Za-z]*"\s*:\s*("[^"]{0,80}"|\{[^}]{0,300}\}|null|true|false)/g)||[]).slice(0,12)}); fs.writeFileSync(`${X}/${tag}-${hits.length}.json`,t.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>')); } }catch{} });
  R.sw=await toCompany(ctx,'QA 1 CA'); if(!R.sw) throw new Error('not QA 1 CA');
  const openCust=async()=>{ await p.goto(QBO+'/app/customers',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(12000); const box=p.locator('#simple-search-input').last(); await box.fill('ZZAUTOTEST ST-QBCA Labor'); await p.keyboard.press('Enter'); await p.waitForTimeout(7000); await p.getByText('ZZAUTOTEST ST-QBCA Labor',{exact:true}).first().click({force:true}); await p.waitForTimeout(14000); };
  const openRow=async(re)=>{ const row=p.locator('tr,[role=row]').filter({hasText:re}).first(); await row.locator('text=/View\\/Edit|^View$/').first().click(); await p.waitForTimeout(18000); };
  await p.setViewportSize({width:1440,height:1290});
  await openCust(); tag='inv'; await openRow(/Invoice/); R.invUrl=p.url();
  await openCust(); tag='cm'; await openRow(/Credit Memo/); R.cmUrl=p.url(); tag='cm-idle';
  R.cmText=(await H.text()).replace(/\n+/g,' | ').slice(0,1500);
  // (b) gear / customize on the form
  R.formButtons=await p.evaluate(()=>[...document.querySelectorAll('button,a,[role=button]')].filter(e=>e.offsetParent).map(e=>((e.innerText||'').trim()||e.getAttribute('aria-label')||'').replace(/\s+/g,' ')).filter(Boolean).slice(0,80));
  // (a) Print or Preview
  tag='cm-print'; const pp=p.getByText(/^Print or Preview$/).locator('visible=true').first();
  if(await pp.count()){ await pp.click(); await p.waitForTimeout(3000); R.ppMenu=await p.evaluate(()=>[...document.querySelectorAll('[role=menu] *,.menu *,ul li')].filter(e=>e.offsetParent&&!e.children.length).map(e=>e.innerText.trim()).filter(Boolean).slice(0,20));
    const pr=p.getByText(/^(Print or Preview|Print|Preview)$/).locator('visible=true'); const n=await pr.count(); R.ppN=n;
    for(let i=0;i<n;i++){ const t=(await pr.nth(i).innerText()).trim(); if(/Print or Preview|Preview|Print/.test(t)&&i>0){ await pr.nth(i).click().catch(()=>{}); break; } }
    await p.waitForTimeout(20000); await H.shot(o,'s91-qa1ca-cm4408-print-preview.png','QA 1 CA: credit memo CM-4408-13430, Print or Preview');
    R.afterPrint=(await H.text()).replace(/\n+/g,' | ').slice(0,800);
    await p.keyboard.press('Escape'); await p.waitForTimeout(2000);
  } else R.noPP=1;
  R.hits=hits; fs.writeFileSync(X+'/hits.json',JSON.stringify(hits,null,1));
};
