import {boot,obs,saveObs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const US='fa9c21cd-8dcb-433f-9823-0644aae803ea'; const R={at:new Date().toISOString(),set:[],skipped:[]};
const integ=async()=>(await H.call('GET','/bookkeeping/integration',undefined,US)).body?.data;
const plan={accountReceivableId:'Accounts Receivable (A/R)',inventoryAssetId:'Inventory Asset',receivedPaymentsId:'Undeposited Funds',refundsPaidFromId:'Checking',costOfPartsId:'Cost of Goods Sold',costOfPartsTaxId:'Cost of Goods Sold',
 customerCreditItemId:'Refunds & Allowances',feeItemId:'Services',discountItemId:'Refunds & Allowances',Labor:'Services','Shop Supplies':'Maintenance & Repair',Part:'Pump',
 Exempt:'NON','Zero Tax':'NON','Zero Rated':'NON','ZZAUTOTEST Ship To US CA 7.25%':'California','ZZAUTOTEST Ship To US TX 12%':'Out of scope',classId:'QA-ShopWide-11275-Dot1030'};
const cogs={Part:'Cost of Goods Sold'};
try{
  for(let t=0;t<2;t++){ await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(5000); await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); const it=p.locator('.q-menu .q-item',{hasText:'Change Location'}).first(); R.menuLoc=(await it.innerText()).replace(/\s+/g,' '); if(/ZZAUTOTEST Ship To US/.test(R.menuLoc)){ await p.keyboard.press('Escape'); break; } await it.click(); await p.waitForTimeout(2000); await p.getByText('ZZAUTOTEST Ship To US',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(7000); }
  R.loc=await p.evaluate(()=>localStorage.getItem('location')); if(!R.loc.includes(US)) throw new Error('not on US location: '+R.loc);
  const before=await integ(); fs.writeFileSync(X+(process.env.ONLY?'/map-before3.json':'/map-before.json'),JSON.stringify(before,null,1));
  await p.goto('https://qb1.qa.shopview.com/administration/QuickBooks'); await p.waitForTimeout(10000); R.header=await p.evaluate(()=>document.body.innerText.includes('ZZAUTOTEST Ship To US'));
  await H.shot(o,process.env.ONLY?'m07-us-quickbooks-taxes-before-tx12.png':'m01-us-quickbooks-mapping-before.png','ZZAUTOTEST Ship To US, Settings → QuickBooks before mapping (every row empty)',{fullPage:true});
  const pick=async(tid,want)=>{ const sel=p.locator(`[data-test-id="${tid}"]`).first(); if(!(await sel.count())) return 'no select '+tid; await sel.scrollIntoViewIfNeeded(); await sel.click(); await p.waitForTimeout(700);
    await p.keyboard.type(want.replace(/[()]/g,'').slice(0,14),{delay:40}); await p.waitForTimeout(1600);
    const opts=p.getByRole('option').locator('visible=true'); const n=await opts.count(); const texts=[]; for(let i=0;i<n;i++) texts.push((await opts.nth(i).innerText()).split('\n').map(l=>l.trim()).filter(l=>l&&l!=='check'&&l!=='check_box_outline_blank'&&l!=='check_box')[0]||'');
    let i=texts.findIndex(t=>t===want); if(i<0) i=texts.findIndex(t=>t.replace(/^\([^)]*\)\s*/,'')===want); if(i<0){ await p.keyboard.press('Escape'); return 'not offered: '+want+' in '+JSON.stringify(texts.slice(0,8)); }
    await opts.nth(i).click(); await p.waitForTimeout(700); return 'ok '+texts[i]; };
  for(const g of before.collection) for(const r of g.options){ const want=(process.env.ONLY&&!new RegExp(process.env.ONLY).test(g.title))?null:(plan[r.key]??plan[r.name]); if(!want){ R.skipped.push(g.title+' / '+r.name); continue; }
    R.set.push([g.title,r.name,want,await pick('select_quickbooks_option_'+r.key,want)]);
    if(cogs[r.name]) R.set.push([g.title,r.name+' COGS',cogs[r.name],await pick('select_quickbooks_cogs_'+r.key,cogs[r.name])]); }
  await H.shot(o,process.env.ONLY?'m08-us-quickbooks-taxes-tx12-filled.png':'m02-us-quickbooks-mapping-filled.png','Mapping filled, before Save',{fullPage:true});
  const save=p.locator('[data-test-id$=quickbooks_save]').first(); R.saveDisabled=await save.isDisabled().catch(()=>null); await save.click(); await p.waitForTimeout(6000);
  R.afterSaveText=(await p.evaluate(()=>[...document.querySelectorAll('.q-notification,.q-dialog,[data-test-id^=banner_quickbooks]')].map(e=>e.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,800);
  await p.reload(); await p.waitForTimeout(10000); R.loc2=await p.evaluate(()=>localStorage.getItem('location')); await H.shot(o,process.env.ONLY?'m09-us-quickbooks-after-reload-tx12.png':'m03-us-quickbooks-mapping-after-reload.png','ZZAUTOTEST Ship To US, Settings → QuickBooks after Save and reload',{fullPage:true});
  const after=await integ(); fs.writeFileSync(X+(process.env.ONLY?'/map-after3.json':'/map-after.json'),JSON.stringify(after,null,1));
  R.after=after.collection.flatMap(g=>g.options.map(r=>[g.title,r.name,r.selected?.name||r.selected||null,r.selectedCogsAccount?.name||null,(r.issues||[]).map(i=>i.message||i).join(';')]));
}catch(e){ R.err=String(e).split('\n').slice(0,3).join(' | ').slice(0,300); await H.shot(o,'m99-error.png','error').catch(()=>{}); }
fs.writeFileSync(X+(process.env.ONLY?'/M1c.json':'/M1.json'),JSON.stringify(R,null,1)); console.log('done'); await H.b.browser.close();
