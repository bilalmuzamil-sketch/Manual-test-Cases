import {boot,obs,saveObs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const R={at:new Date().toISOString(),marker:H.marker};
const W=async(ms=2500)=>{ await p.waitForTimeout(ms); try{await p.waitForLoadState('networkidle',{timeout:6000})}catch{} };
const dlg=()=>p.locator('.q-dialog').last();
const fill=async(label,v)=>{ const i=dlg().locator(`input[aria-label="${label}"]`).first(); await i.click(); await i.fill(v); };
const sel=async(label,typed,pick)=>{ const i=dlg().locator(`input[aria-label="${label}"]`).first(); await i.click(); await p.waitForTimeout(600); if(typed){ await i.fill(typed); await p.waitForTimeout(1500);} const it=(typeof pick==='string'? p.getByRole('option',{name:pick,exact:true}) : p.getByRole('option',{name:pick})).locator('visible=true').first(); await it.click(); await p.waitForTimeout(800); };
const TAX='ZZAUTOTEST Ship To US CA 7.25%', LOC='ZZAUTOTEST Ship To US';
try{
  // 1. tax
  await p.goto('https://qb1.qa.shopview.com/administration/taxes'); await W(5000);
  R.taxExists=await p.getByText(TAX,{exact:true}).count();
  if(!R.taxExists){ await p.locator('[data-test-id=button_new_tax]').click(); await W(1500);
    await dlg().locator('[data-test-id=input_tax_name] input, input[data-test-id=input_tax_name]').first().fill(TAX);
    await dlg().locator('[data-test-id=input_rate_name_0] input, input[data-test-id=input_rate_name_0]').first().fill('California sales tax');
    await dlg().locator('[data-test-id=input_rate_percentage_0] input, input[data-test-id=input_rate_percentage_0]').first().fill('7.25');
    R.taxToggles=await p.evaluate(()=>['toggle_tax_labor','toggle_tax_parts','toggle_tax_shop_supplies'].map(t=>{const e=document.querySelector(`[data-test-id=${t}]`); return t+'='+(e?.getAttribute('aria-checked'))}));
    for(const t of ['toggle_tax_labor','toggle_tax_parts']){ const e=dlg().locator(`[data-test-id=${t}]`); if((await e.getAttribute('aria-checked'))!=='true') await e.click(); }
    await H.shot(o,'l01-new-tax-filled.png','Settings → Taxes → New Tax, filled before Save'); await p.locator('[data-test-id=button_save_tax]').click(); await W(3000); }
  R.taxRow=await p.getByText(TAX,{exact:true}).count(); await H.shot(o,'l02-taxes-list-after.png','Settings → Taxes after Save');
  // 2. location
  await p.goto('https://qb1.qa.shopview.com/administration/locations'); await W(5000);
  R.locExists=await p.getByText(LOC,{exact:true}).count();
  if(!R.locExists){ await p.locator('[data-test-id$=add_workplace]').first().click(); await W(2000);
    R.dialogLabels=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog input')].map(i=>i.getAttribute('aria-label')).filter(Boolean));
    await fill('Name *',LOC);
    await sel('Country','United States','United States');
    await fill('Address 1','1 Dr Carlton B Goodlett Pl'); await fill('City','San Francisco');
    await sel('State/Province','Calif','California'); await fill('ZIP/Postal code','94102');
    await sel('Timezone','Los_Angeles','America/Los_Angeles');
    const tel=dlg().locator('input[aria-label="Telephone"]').first(); await tel.click(); await tel.pressSequentially('4155550142');
    if(await dlg().locator('input[aria-label="Taxes"]').count()) await sel('Taxes',null,/ZZAUTOTEST Ship To US/);
    R.filled=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog .q-field')].map(f=>f.innerText.replace(/\s+/g,' ').trim().slice(0,80)).filter(Boolean));
    await H.shot(o,'l03-new-location-filled.png','Settings → Locations → New location, filled before Save & close',{fullPage:true});
    await dlg().getByRole('button',{name:/Save & close/i}).click(); await W(5000); R.afterSaveDialogs=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').slice(0,300))); R.toasts=await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.replace(/\s+/g,' '))); }
  await p.goto('https://qb1.qa.shopview.com/administration/locations'); await W(5000); await H.shot(o,'l04-locations-list-after.png','Settings → Locations after Save');
  const wl=(await H.call('GET','/workplaces?limit=100')).body?.data?.collection||[]; R.workplaces=wl.map(w=>({id:w.id,name:w.name,cc:w.country_code,st:w.state_or_province,city:w.city,zip:w.postal_code,tz:w.timezone,tel:w.telephone,a1:w.address_1,tax:w.tax?.name}));
  R.enrolled=((await H.call('GET','/staff/my-workplaces')).body?.data?.collection||[]).map(w=>w.name);
}catch(e){ R.err=String(e).split('\n').slice(0,3).join(' | ').slice(0,300); await H.shot(o,'l99-error.png','error state').catch(()=>{}); }
fs.writeFileSync(X+'/L1.json',JSON.stringify(R,null,1)); console.log(JSON.stringify(R,null,1).slice(0,4000)); await H.b.browser.close();
