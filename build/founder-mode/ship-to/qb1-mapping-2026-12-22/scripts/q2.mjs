import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const APP='https://qb1.qa.shopview.com', API='https://sv13430api.qa.shopview.com/api', OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-mapping-2026-12-22', X='/tmp/claude-0/s/009377708766/scratchpad/qa13430/qb1';
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'qb1',route:'/dashboard',key:'admin'});
const p=b.page; p.setDefaultTimeout(20000);
const call=(m,path,body)=>p.evaluate(async({u,m,body})=>{const o={method:m,credentials:'include',headers:{Accept:'application/json'}}; if(body!==undefined){o.headers['Content-Type']='application/json';o.body=JSON.stringify(body);} const r=await fetch(u,o); const t=await r.text(); let j=null; try{j=JSON.parse(t)}catch{} return {status:r.status,body:j??t.slice(0,300)};},{u:API+path,m,body});
const R={};
R.loc=await call('POST','/iam/change-location',{workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',workplace_timezone:'America/Edmonton'}).then(r=>r.status);
await p.goto(APP+'/dashboard'); await p.waitForTimeout(5000);
await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1500); R.profileMenu=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].map(e=>e.innerText.replace(/\s+/g,' ').trim()));
const sd=p.locator('.q-menu .q-item',{hasText:'South Dallas'}); R.sdItems=await sd.count();
if(R.sdItems){ await sd.first().click(); await p.waitForTimeout(6000); } else { const ch=p.locator('.q-menu .q-item',{hasText:/Location|Switch/i}); if(await ch.count()){ await ch.first().click(); await p.waitForTimeout(2000); R.switchDialog=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog, .q-menu')].map(d=>d.innerText.replace(/\s+/g,' ').trim().slice(0,300))); const it=p.locator('.q-dialog .q-item, .q-menu .q-item, .q-dialog button',{hasText:'South Dallas'}); if(await it.count()){ await it.first().click(); await p.waitForTimeout(6000);} } }
R.locStored=await p.evaluate(()=>localStorage.getItem('location'));
await p.goto(APP+'/administration/QuickBooks',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000); try{await p.waitForLoadState('networkidle',{timeout:10000})}catch{}
R.url=p.url(); R.header=await p.evaluate(()=>document.querySelector('[data-test-id=profile_menu_button]')?.innerText.replace(/\s+/g,' '));
R.text=await p.evaluate(()=>(document.querySelector('main')||document.body).innerText);
R.banners=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^=banner_]')].map(e=>e.getAttribute('data-test-id')+' = '+e.innerText.replace(/\s+/g,' ').trim()));
R.selects=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id*=quickbooks_option_], [data-test-id*=quickbooks_cogs_], [data-test-id*=quickbooks_class_]')].map(e=>{const f=e.closest('.q-field')||e; return (e.getAttribute('data-test-id'))+' = '+(f.innerText||'').replace(/\s+/g,' ').trim().slice(0,100);}));
R.adj=await call('GET','/bookkeeping/adjustment-item-mapping-status'); 
await p.screenshot({path:OUT+'/01-quickbooks-page-before-top.png'}); await p.screenshot({path:OUT+'/02-quickbooks-page-before-full.png',fullPage:true});
fs.writeFileSync(X+'/page-before.json',JSON.stringify(R,null,1));
console.log(JSON.stringify({...R,text:R.text.slice(0,6000)},null,1));
await b.browser.close();
