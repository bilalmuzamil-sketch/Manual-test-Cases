import {toCompany} from './SW.mjs'; import {mk} from './qx.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const X=mk(ctx,'/tmp/claude-0/s/009377708766/scratchpad/us/qc9'); await X.tz();
  R.sw=await toCompany(ctx,'QA 1 CA'); if(!R.sw) throw new Error('not QA 1 CA'); await p.setViewportSize({width:1440,height:1290});
  await X.openCust('ZZAUTOTEST ST-QBCA PartSale');
  R.rows=await p.evaluate(()=>[...document.querySelectorAll('tr,[role=row]')].map(r=>r.innerText.replace(/\s+/g,' ').trim()).filter(t=>/Invoice|Credit/.test(t)).slice(0,8));
  const row=p.locator('tr,[role=row]').filter({hasText:/Invoice/}).filter({hasText:/P13430/}).first(); X.net.tag='psinv';
  if(await row.count()){ await row.locator('text=/View\\/Edit|^View$/').first().click(); await p.waitForTimeout(25000); R.psInvUrl=p.url(); R.psInvForm=await X.form(); await H.shot(o,'s97-qa1ca-part-sale-invoice-P13430-438.png','QA 1 CA: part sale invoice P13430-438 (ShopView Ship To: ZZAUTOTEST QBCA PS Yard, 1435 Ellis Street, Unit 5, Kelowna, British Columbia V1Y 2A3)',{fullPage:true}); }
  await X.openCust('ZZAUTOTEST ST-QBCA PartSale'); X.net.tag='pscm';
  const row2=p.locator('tr,[role=row]').filter({hasText:/Credit Memo/}).first(); if(await row2.count()){ await row2.locator('text=/View\\/Edit|^View$/').first().click(); await p.waitForTimeout(25000); R.psCmUrl=p.url(); R.psCmForm=await X.form(); await H.shot(o,'s98-qa1ca-part-sale-credit-memo-CM-4410.png','QA 1 CA: credit memo CM-4410-13430 for the part sale (no shipping box on the form)',{fullPage:true}); }
  // report names
  await p.goto(QBO+'/app/standardreports',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Standard reports/,150); await p.waitForTimeout(12000);
  for(let i=0;i<6;i++){ await p.mouse.wheel(0,3000); await p.waitForTimeout(1500); }
  const t=await X.txt(); R.reportNames=t.split(' | ').filter(s=>/transaction|sales|tax|ship/i.test(s)).slice(0,80);
  R.net=X.net.hits;
};
