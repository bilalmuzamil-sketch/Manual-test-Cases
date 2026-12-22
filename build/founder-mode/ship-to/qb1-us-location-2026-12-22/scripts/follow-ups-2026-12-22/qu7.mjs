import {toCompany} from './SW.mjs'; import {mk} from './qx.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const X=mk(ctx,'/tmp/claude-0/s/009377708766/scratchpad/us/qu7'); await X.tz();
  R.sw=await toCompany(ctx,'QA 1 US'); if(!R.sw) throw new Error('switch'); await p.setViewportSize({width:1440,height:1290});
  const open=async(q)=>{ await p.goto(QBO+'/app/homepage',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(15000);
    const box=p.locator('input[placeholder*="Navigate" i],input[placeholder*="Search" i]').locator('visible=true').first(); await box.click(); await box.fill(q); await p.waitForTimeout(8000);
    await p.locator('[role=option],li,a,div,button').filter({hasText:/Standard/}).filter({hasText:new RegExp(q,'i')}).locator('visible=true').last().click(); await p.waitForTimeout(30000); };
  const setDates=async(from,to)=>{ const f=p.getByLabel(/^From$/).locator('visible=true').first(); const t=p.getByLabel(/^To$/).locator('visible=true').first(); R.dateFields=[await f.count(),await t.count()];
    if(await f.count()){ await f.fill(from); await f.press('Tab'); } if(await t.count()){ await t.fill(to); await t.press('Tab'); } await p.waitForTimeout(2000);
    const run=p.locator('button').filter({hasText:/^\s*Run report\s*$/}).locator('visible=true').first(); if(await run.count()) await run.click(); await p.waitForTimeout(25000); };
  // 1. Sales Tax Liability: drill into "No Tax Agency"
  try{ await open('Sales tax liability'); await H.shot(o,'s114-qa1us-sales-tax-liability-report.png','QA 1 US: top search "Sales tax liability" → Reports: Standard | Sales Tax Liability Report (1 Jan–22 Dec 2026)',{fullPage:true});
    const t0=await X.txt(); const i0=t0.search(/No Tax Agency/); R.noAgency=i0<0?null:t0.slice(i0,i0+300);
    const link=p.locator('a,button,[role=link],span').filter({hasText:/^\s*\$20\.25\s*$/}).locator('visible=true').first(); R.linkN=await link.count();
    if(R.linkN){ await link.click(); await p.waitForTimeout(30000); const t=await X.txt(); R.drillUrl=p.url(); const i=t.search(/S-20902|S-20901|Num|Transaction/); R.drill=t.slice(Math.max(0,i-300),i+2500); R.drillFound=(t.match(/S-\d{5}-13430[^|]*|\| [^|]*TX[^|]*|Out of scope[^|]*/g)||[]).slice(0,20); await H.shot(o,'s115-qa1us-sales-tax-liability-no-tax-agency-drilldown.png','QA 1 US: Sales Tax Liability Report → the "No Tax Agency" tax collected amount ($20.25) clicked',{fullPage:true}); }
  }catch(e){ R.e1=String(e).slice(0,200); }
  // 2. Taxable Sales Detail for 22 Dec 2026
  try{ await open('Taxable sales detail'); await setDates('12/22/2026','12/22/2026'); const t=await X.txt(); const i=t.search(/S-20902/); R.tsd=i<0?t.slice(t.search(/Taxable Sales Detail/),t.search(/Taxable Sales Detail/)+2500):t.slice(Math.max(0,i-1200),i+800); R.tsdFound=(t.match(/S-2090\d-13430|Out of scope[^|]*|Texas[^|]*/g)||[]).slice(0,10);
    await H.shot(o,'s116-qa1us-taxable-sales-detail-22-dec.png','QA 1 US: top search "Taxable sales detail" → Taxable Sales Detail, From and To 12/22/2026',{fullPage:true}); }catch(e){ R.e2=String(e).slice(0,200); }
};
