import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qa-labels-2026-12-22';
const APP='https://sv13430.qa.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'sv13430',route:'/dashboard',key:'admin'});
const p=b.page; p.setDefaultTimeout(20000);
const rec={marker:await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content), who:b.templateSlug, shots:[]};
const wait=async(ms=4000)=>{ await p.waitForTimeout(ms); try{await p.waitForLoadState('networkidle',{timeout:10000})}catch{} };
const shot=async(name,what)=>{ await p.screenshot({path:`${OUT}/${name}`}); rec.shots.push({file:name,what,url:p.url(),at:new Date().toISOString()}); };
const WO1='a6aa5f45-c288-45e8-ac17-0a0abe53ba85';
await p.goto(`${APP}/workorders/${WO1}/history`,{waitUntil:'domcontentloaded'}); await wait(7000);
rec.wo1Header=(await p.evaluate(()=>document.body.innerText)).slice(0,300).replace(/\n+/g,' | ');
rec.historyColumns=await p.evaluate(()=>[...document.querySelectorAll('thead th')].map(t=>t.innerText.trim()).filter(Boolean));
rec.historyEvents=await p.evaluate(()=>[...document.querySelectorAll('tbody tr')].map(r=>r.innerText.replace(/\s+/g,' ').trim()).slice(0,12));
await shot('01-history-tab-invoice-emailed.png','Work order History tab, with the row whose Event reads as the invoice-emailed version');
const row=p.locator('tbody tr',{hasText:'Invoice emailed'}).first();
if(await row.count()){ await row.click(); await wait(7000); rec.afterClickUrl=p.url();
  rec.historyModeText=(await p.evaluate(()=>document.body.innerText)).slice(0,1500).replace(/\n+/g,' | ');
  await shot('02-history-mode-after-clicking-invoice-emailed.png','What opens after clicking the Invoice emailed row (history mode)'); }
// lines bar on an open work order (look only; no button is pressed except a line checkbox, which saves nothing)
const F=async(path)=>p.evaluate(async(u)=>{const r=await fetch(u,{credentials:'include',headers:{Accept:'application/json'}}); return r.json()},'https://sv13430api.qa.shopview.com/api'+path);
const L=await F('/work-orders?'+new URLSearchParams({'pagination[page]':1,'pagination[rowsPerPage]':100,'pagination[sortBy]':'startDate','pagination[descending]':'true'}));
const open=(L.data.work_orders||[]).find(w=>/open|in_progress|progress/i.test(w.status) && w.linesCount>0) || (L.data.work_orders||[]).find(w=>w.status==='estimate'&&w.linesCount>0);
rec.wo2={number:open.number,id:open.id,status:open.status};
await p.goto(`${APP}/workorders/${open.id}`,{waitUntil:'domcontentloaded'}); await wait(8000);
const btns=async()=>p.evaluate(()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>(b.innerText||b.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(t=>/invoice|complete|finish/i.test(t)));
rec.buttonsBefore=await btns();
await shot('03-work-order-lines-before-selection.png','Open work order: the lines area with nothing selected');
const cb=p.locator('[role=checkbox], .q-checkbox').nth(1);
try{ await cb.click({timeout:5000}); await wait(2000); }catch(e){ rec.cbErr=String(e).slice(0,200); }
rec.buttonsAfter=await btns();
rec.barTestIds=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id]')].filter(e=>e.offsetParent && /bulk|finish|invoice/i.test(e.getAttribute('data-test-id'))).map(e=>e.getAttribute('data-test-id')+' = '+(e.innerText||'').replace(/\s+/g,' ').trim().slice(0,60)).slice(0,30));
await shot('04-lines-bar-with-a-line-selected.png','Open work order: the bar above the lines after ticking one line (nothing saved)');
fs.writeFileSync('/tmp/claude-0/s/009377708766/scratchpad/qa13430/rec.json',JSON.stringify(rec,null,1));
console.log(JSON.stringify(rec,null,1).slice(0,5000));
await b.browser.close();
