// Look only (every write to the API is blocked): staging "before" pictures for S4-E5c of PRD v44: Edit Line, printed work order, Schedule with a deleted technician.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const APP='https://app.staging.shopview.com', WO='754b6f1a-7a0f-4ca0-a998-f8a7f6765585';
const b=await bootOrigin({app:APP,apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-28-sso.txt',label:'staging',route:'/dashboard',key:'admin'});
const ctx=await b.browser.newContext({viewport:{width:1700,height:1000},deviceScaleFactor:2,ignoreHTTPSErrors:true,storageState:await b.ctx.storageState(),timezoneId:'America/Edmonton'});
const blocked=[]; await ctx.route(/api\.staging\.shopview\.com/,r=>{const q=r.request(); if(['PUT','PATCH','DELETE'].includes(q.method())||(q.method()==='POST'&&!/list|search|fetch|auth|login|token|permissions|filter/i.test(q.url()))){blocked.push(q.method()+' '+q.url().split('.com')[1].slice(0,90)); return r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':APP,'access-control-allow-credentials':'true'},body:'{}'});} return r.continue();});
await ctx.addInitScript(()=>{window.print=()=>{window.__printed=(window.__printed||0)+1;};});
const p=await ctx.newPage(); p.setDefaultTimeout(9000); const txt=s=>p.evaluate(s=>{const e=document.querySelector(s); return e?e.innerText.replace(/\s+/g,' ').slice(0,1200):'none'},s);
await p.goto(`${APP}/workorders/${WO}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
await p.getByText('TP-S4-42 Line 1',{exact:true}).first().click(); await p.waitForTimeout(2500); console.log('CLICK LINE',p.url(),await txt('.q-dialog')); await p.screenshot({path:'a-line.png'});
await p.reload({waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
const ids=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id]')].map(e=>e.getAttribute('data-test-id'))); console.log('IDS',[...new Set(ids)].filter(x=>/menu|dots|action|print|more/i.test(x)).join(' '));
await p.locator('[data-test-id=button_work_order_nav_bar_menu]').first().click(); await p.waitForTimeout(1200); console.log('MENU',await txt('.q-menu')); await p.screenshot({path:'b-menu.png'});
await p.locator('.q-menu').getByText(/print/i).first().click().catch(e=>console.log('noprint',e.message.slice(0,80))); await p.waitForTimeout(2000); console.log('printed',await p.evaluate(()=>window.__printed));
await p.emulateMedia({media:'print'}); await p.screenshot({path:'c-print.png'}); console.log('PRINT',await p.evaluate(()=>document.body.innerText.replace(/\s+/g,' ').slice(0,1200)));
const q=await ctx.newPage(); q.setDefaultTimeout(9000); await q.goto(APP+'/schedule',{waitUntil:'domcontentloaded'}); await q.waitForTimeout(8000); await q.screenshot({path:'d-schedule.png'});
console.log('SCHED',await q.evaluate(()=>{const t=document.body.innerText.replace(/\s+/g,' '); return [t.length,t.indexOf('S2-69830'),t.indexOf('TP-S4-46'),t.indexOf('Deleted'),t.slice(2500,4500)].join(' # ')}));
console.log('blocked',blocked.join(' | ')); await b.browser.close();
