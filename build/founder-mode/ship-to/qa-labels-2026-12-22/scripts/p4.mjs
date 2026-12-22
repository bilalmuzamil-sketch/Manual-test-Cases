import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qa-labels-2026-12-22'; const APP='https://sv13430.qa.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'sv13430',route:'/dashboard',key:'admin'});
const p=b.page; p.setDefaultTimeout(20000);
const rec=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/qa13430/rec.json','utf8')); rec.shots=rec.shots.filter(s=>!s.file.startsWith('02')&&!s.file.startsWith('04'));
const wait=async(ms=4000)=>{ await p.waitForTimeout(ms); try{await p.waitForLoadState('networkidle',{timeout:10000})}catch{} };
const shot=async(name,what)=>{ await p.screenshot({path:`${OUT}/${name}`}); rec.shots.push({file:name,what,url:p.url(),at:new Date().toISOString()}); };
const nav=[]; p.on('framenavigated',f=>{ if(f===p.mainFrame()) nav.push(f.url()); });
await p.goto(`${APP}/workorders/a6aa5f45-c288-45e8-ac17-0a0abe53ba85/history`,{waitUntil:'domcontentloaded'}); await wait(7000);
const cell=p.locator('td',{hasText:/^\s*Invoice emailed\s*$/}).first();
rec.cellCount=await p.locator('td',{hasText:/^\s*Invoice emailed\s*$/}).count();
rec.cellCursor=await cell.evaluate(e=>getComputedStyle(e.closest('tr')).cursor);
await cell.click(); await p.waitForTimeout(1500); rec.urlAt1500=p.url(); await wait(6000);
rec.afterClickUrl=p.url(); rec.nav=nav.slice();
rec.historyModeBanner=await p.evaluate(()=>{const t=document.body.innerText; const m=t.match(/[^\n]*(history|version|viewing)[^\n]*/ig); return (m||[]).slice(0,8);});
await shot('02-history-mode-after-clicking-invoice-emailed.png','What opens after clicking the Event cell "Invoice emailed" of the newest row');
// lines bar
await p.goto(`${APP}/workorders/acf33484-b802-497b-bbea-0f82c5860187/lines`,{waitUntil:'domcontentloaded'}); await wait(8000);
const head=p.locator('thead [role=checkbox], thead .q-checkbox').first();
rec.headCb=await head.count(); try{ await head.click({timeout:6000}); }catch(e){ rec.headErr=String(e).slice(0,160); const first=p.locator('[role=checkbox]').first(); await first.click({force:true}); }
await wait(2500);
rec.bulk=await p.evaluate(()=>{ const e=document.querySelector('[data-test-id=button_bulk_create_invoice]'); return e?{text:e.innerText.replace(/\s+/g,' ').trim(),aria:e.getAttribute('aria-label'),visible:!!e.offsetParent,disabled:e.disabled||e.getAttribute('aria-disabled')}:null; });
rec.barButtons=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^=button_bulk]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-test-id')+' = '+e.innerText.replace(/\s+/g,' ').trim()));
await shot('04-lines-bar-with-lines-selected.png','Open work order S3-19823: the bar above the lines after ticking the lines (nothing saved)');
const bb=await p.locator('[data-test-id=button_bulk_create_invoice]').boundingBox().catch(()=>null);
if(bb){ await p.screenshot({path:`${OUT}/04a-lines-bar-create-invoice-close-up.png`,clip:{x:Math.max(0,bb.x-500),y:Math.max(0,bb.y-40),width:Math.min(1600,bb.width+700),height:bb.height+80}}); rec.shots.push({file:'04a-lines-bar-create-invoice-close-up.png',what:'Close-up of the lines bar button',url:p.url(),at:new Date().toISOString()}); }
await p.keyboard.press('Escape');
fs.writeFileSync('/tmp/claude-0/s/009377708766/scratchpad/qa13430/rec.json',JSON.stringify(rec,null,1));
console.log(JSON.stringify({c:rec.cellCount,cur:rec.cellCursor,u1:rec.urlAt1500,u:rec.afterClickUrl,nav:rec.nav,ban:rec.historyModeBanner,head:rec.headCb,herr:rec.headErr,bulk:rec.bulk,bar:rec.barButtons},null,1));
await b.browser.close();
