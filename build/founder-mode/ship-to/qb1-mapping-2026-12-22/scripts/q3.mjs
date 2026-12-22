import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const APP='https://qb1.qa.shopview.com', API='https://sv13430api.qa.shopview.com/api', OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-mapping-2026-12-22', X='/tmp/claude-0/s/009377708766/scratchpad/qa13430/qb1';
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'qb1',route:'/dashboard',key:'admin'});
const p=b.page; p.setDefaultTimeout(20000);
const call=(m,path,body,loc)=>p.evaluate(async({u,m,body,loc})=>{const o={method:m,credentials:'include',headers:{Accept:'application/json'}}; if(loc)o.headers['x-location-id']=loc; if(body!==undefined){o.headers['Content-Type']='application/json';o.body=JSON.stringify(body);} const r=await fetch(u,o); const t=await r.text(); let j=null; try{j=JSON.parse(t)}catch{} return {status:r.status,body:j??t.slice(0,300)};},{u:API+path,m,body,loc});
const R={at:new Date().toISOString(),marker:await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content)};
R.locStored=await p.evaluate(()=>localStorage.getItem('location'));
if(!String(R.locStored).includes('b3c8c820')){ await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); await p.locator('.q-menu .q-item',{hasText:'South Dallas'}).first().click(); await p.waitForTimeout(6000); R.switched=true; R.locStored=await p.evaluate(()=>localStorage.getItem('location')); }
const wl=await call('GET','/workplaces?limit=100'); const all=wl.body?.data?.collection||wl.body?.data||[]; R.orgLocationsStatus=wl.status;
R.orgLocations=[]; for(const w of (Array.isArray(all)?all:[])){ const i=(await call('GET','/bookkeeping/integration',undefined,w.id)); const d=i.body?.data||{}; R.orgLocations.push({id:w.id,name:w.name,country:w.country_code,status:i.status,connected:i.status!==200?'cannot read ('+i.status+')':(d.authUrl?'no (Connect offered)':(d.collection?'yes':'?')),qbCustomers:(d.options?.customers||d.customers||[]).length||null}); }
await p.goto(APP+'/administration/QuickBooks',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000); try{await p.waitForLoadState('networkidle',{timeout:10000})}catch{}
R.header=await p.evaluate(()=>document.querySelector('[data-test-id=profile_menu_button]')?.innerText.replace(/\s+/g,' '));
await p.screenshot({path:OUT+'/03-quickbooks-page-after-reload-full.png',fullPage:true});
for(const [k,f] of [['tax---78c0caf4-76ff-4a82-85d4-2464ca13a1aa','04-row-shipto-tax-7-no-quickbooks-code.png'],['tax---b37630a9-02ae-49e5-9e34-9e03c2bdd3e2','05-row-hst-bc-deleted-in-quickbooks.png'],['locationId','06-row-location-no-quickbooks-locations.png']]){
  const el=p.locator(`[data-test-id=select_quickbooks_option_${k}]`).first(); await el.scrollIntoViewIfNeeded(); const bb=await el.boundingBox(); if(bb) await p.screenshot({path:OUT+'/'+f,clip:{x:0,y:Math.max(0,bb.y-40),width:1600,height:Math.min(140,bb.height+90)}}); }
// open the tax list of the 7% row to show the codes on offer (no pick)
const tx=p.locator('[data-test-id=select_quickbooks_option_tax---78c0caf4-76ff-4a82-85d4-2464ca13a1aa]').first(); await tx.click(); await p.waitForTimeout(1500);
R.taxListOffered=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim()));
await p.screenshot({path:OUT+'/07-quickbooks-tax-codes-offered.png'}); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
const loc=p.locator('[data-test-id=select_quickbooks_option_locationId]').first(); await loc.click(); await p.waitForTimeout(1500); R.locationListOffered=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim())); await p.keyboard.press('Escape');
R.unsavedChangesShown=await p.evaluate(()=>!!document.querySelector('[data-test-id*=quickbooks_save]:not([disabled])'));
fs.writeFileSync(X+'/after.json',JSON.stringify(R,null,1)); console.log(JSON.stringify(R,null,1).slice(0,5000));
await b.browser.close();
