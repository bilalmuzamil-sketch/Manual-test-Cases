import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qa-labels-2026-12-22'; const APP='https://sv13430.qa.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'sv13430',route:'/dashboard',key:'admin'});
const p=b.page; p.setDefaultTimeout(20000);
const rec=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/qa13430/rec.json','utf8'));
const wait=async(ms=4000)=>{ await p.waitForTimeout(ms); try{await p.waitForLoadState('networkidle',{timeout:10000})}catch{} };
const shot=async(name,what)=>{ await p.screenshot({path:`${OUT}/${name}`}); rec.shots.push({file:name,what,url:p.url(),at:new Date().toISOString()}); };
const W='a6aa5f45-c288-45e8-ac17-0a0abe53ba85'; rec.controls=[];
for(const [label,idx] of [['Invoice created',0],['Invoice emailed',1]]){
  const nav=[]; const h=f=>{ if(f===p.mainFrame()) nav.push(f.url().replace(APP,'')); }; p.on('framenavigated',h);
  await p.goto(`${APP}/workorders/${W}/history`,{waitUntil:'domcontentloaded'}); await wait(7000); nav.length=0;
  await p.locator('td',{hasText:new RegExp('^\\s*'+label+'\\s*$')}).nth(idx).click();
  await p.waitForTimeout(900);
  const fname=label==='Invoice emailed'?'02b-finance-tab-moment-after-clicking-older-invoice-emailed.png':null;
  if(fname) await shot(fname,'Screen about one second after clicking the older "Invoice emailed" row');
  await wait(6000); p.off('framenavigated',h);
  rec.controls.push({row:label+' #'+(idx+1),nav:[...new Set(nav)],final:p.url().replace(APP,''),text:(await p.evaluate(()=>document.body.innerText)).match(/[^\n]*(History|history mode|Viewing|version)[^\n]*/g)?.slice(0,5)||[]});
}
// a work order whose lines are all complete and not invoiced
const F=async(path)=>p.evaluate(async(u)=>{const r=await fetch(u,{credentials:'include',headers:{Accept:'application/json'}}); return r.json()},'https://sv13430api.qa.shopview.com/api'+path);
let cand=null;
for(let pg=1;pg<=5&&!cand;pg++){
  const L=await F('/work-orders?'+new URLSearchParams({'pagination[page]':pg,'pagination[rowsPerPage]':100,'pagination[sortBy]':'startDate','pagination[descending]':'true'}));
  rec.statuses=[...new Set([...(rec.statuses||[]),...L.data.work_orders.map(w=>w.status+'/'+w.displayStatus)])];
  cand=L.data.work_orders.find(w=>/complete/i.test(w.status+w.displayStatus) && !/invoic/i.test(w.status) && w.linesCount>0 && w.classification==='billable');
}
rec.wo3=cand&&{number:cand.number,id:cand.id,status:cand.status,display:cand.displayStatus};
if(cand){
  await p.goto(`${APP}/workorders/${cand.id}/lines`,{waitUntil:'domcontentloaded'}); await wait(8000);
  await p.locator('thead [role=checkbox]').first().click(); await wait(2500);
  rec.bar3=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^=button_bulk]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-test-id')+' = '+e.innerText.replace(/\s+/g,' ').trim()));
  await shot('05-lines-bar-all-lines-complete.png',`Work order ${cand.number} (${cand.displayStatus}): the bar above the lines after ticking the lines (nothing saved)`);
  const bb=await p.locator('[data-test-id=button_bulk_create_invoice]').boundingBox().catch(()=>null);
  if(bb){ await p.screenshot({path:`${OUT}/05a-lines-bar-create-invoice-close-up.png`,clip:{x:Math.max(0,bb.x-600),y:Math.max(0,bb.y-30),width:Math.min(1590-Math.max(0,bb.x-600),bb.width+800),height:bb.height+60}}); rec.shots.push({file:'05a-lines-bar-create-invoice-close-up.png',what:'Close-up of the Create invoice button on the lines bar',url:p.url(),at:new Date().toISOString()}); }
  rec.header3=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id*=create_invoice]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-test-id')+' = '+e.innerText.replace(/\s+/g,' ').trim()));
}
fs.writeFileSync('/tmp/claude-0/s/009377708766/scratchpad/qa13430/rec.json',JSON.stringify(rec,null,1));
console.log(JSON.stringify({controls:rec.controls,statuses:rec.statuses,wo3:rec.wo3,bar3:rec.bar3,header3:rec.header3},null,1));
await b.browser.close();
