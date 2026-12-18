import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const MODE=process.argv[2], PRESET=process.argv[3]||'slow3g', PICK=process.argv[4], WO=process.argv[5], HUMAN=Number(process.argv[6]||600);
const NET={slow3g:{latency:2000,downloadThroughput:50000,uploadThroughput:50000}, slow4g:{latency:562.5,downloadThroughput:180000,uploadThroughput:84375}, custom4s:{latency:4000,downloadThroughput:50000,uploadThroughput:50000}}[PRESET];
const OUT='/home/user/Manual-test-Cases/build/sv14445-billto-discount-race-2026-12-18/ev/'+MODE;
fs.mkdirSync(OUT,{recursive:true});
const cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'));
const s=await open({env:'staging',cookies,dir:'/tmp/qa14445',vp:{width:1600,height:1000}});
const p=s.page; const T0=Date.now(); const t=()=>((Date.now()-T0)/1000).toFixed(2);
const log=[]; const L=(...a)=>{const m=t()+' '+a.join(' ');log.push(m);console.log(m);};
await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})});
 localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
L('APPVER',await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content));
p.on('request',r=>{const u=r.url(); if(/change-bill-to|invoices\/create/.test(u)&&r.method()!=='GET') L('REQ',r.method(),u.replace(/.*\/api/,''),(r.postData()||'').slice(0,110));});
p.on('response',r=>{const u=r.url(); if(/change-bill-to|invoices\/create/.test(u)) L('RES',r.status(),u.replace(/.*\/api/,''));});
await s.go('/workorders/'+WO+'/lines'); await p.waitForTimeout(3000);
const state=async tag=>{const x=await p.evaluate(()=>({url:location.pathname.split('/').pop(),billTo:document.querySelector('[data-test-id="text_bill_to_selected"]')?.innerText, selDis:document.querySelector('[data-test-id="select_bill_to"]')?.closest('.q-field')?.className.includes('disabled'), dialog:[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').slice(0,60)), toasts:[...document.querySelectorAll('.q-notification')].map(n=>n.innerText.replace(/\s+/g,' '))})); L('STATE',tag,JSON.stringify(x)); return x;};
// ordinary warm-up: open the Bill To list once and close it (names load), as a user browsing the card would
let sb=await s.box('select_bill_to'); await p.mouse.click(sb.x,sb.y); await p.locator('.q-menu .q-item').filter({hasText:PICK}).first().waitFor({timeout:10000}); await p.keyboard.press('Escape'); await p.waitForTimeout(500); L('warm-up: opened and closed the Bill To list');
await state('start'); await p.screenshot({path:OUT+'/01-start.png'});
const cdp=await s.ctx.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions',{offline:false,...NET}); L('Chrome network throttling ON:',PRESET,JSON.stringify(NET));
const cb=await s.box('button_create_invoice_header'); await p.mouse.click(cb.x,cb.y); const tc=Date.now(); L('clicked Create Invoice');
let got=null; const trace=[];
while(Date.now()-tc<40000){
  const st=await p.evaluate(()=>{const f=document.querySelector('[data-test-id="select_bill_to"]'); const fld=f?.closest('.q-field'); const dlg=!!document.querySelector('.q-dialog'); let free=false,x=0,y=0; if(f&&fld&&!fld.className.includes('disabled')){const r=f.getBoundingClientRect(); x=r.x+r.width/2;y=r.y+r.height/2; const top=document.elementFromPoint(x,y); free=f.contains(top)||fld.contains(top);} return {dlg,dis:fld?fld.className.includes('disabled'):null,free,x,y};});
  const k=JSON.stringify([st.dlg,st.dis,st.free]); if(trace.at(-1)?.k!==k) trace.push({ms:Date.now()-tc,k});
  if(st.free&&!st.dlg){ got=st; break; } if(st.dlg) break; await p.waitForTimeout(50);
}
L('timeline [warningShown, pickerLocked, pickerClickable]:',JSON.stringify(trace));
if(!got){ L('NO WINDOW: warning covered the page before the picker unlocked'); await p.screenshot({path:OUT+'/02-no-window.png'}); }
else {
  await p.waitForTimeout(HUMAN);
  const dlgNow=await p.evaluate(()=>!!document.querySelector('.q-dialog')); L('after human pause, warning shown?',dlgNow);
  if(!dlgNow){ await p.mouse.click(got.x,got.y); L('human: opened Bill To at',Date.now()-tc,'ms'); await p.waitForTimeout(HUMAN);
    const o=await p.evaluate(t=>{const e=[...document.querySelectorAll('.q-menu .q-item')].find(i=>i.innerText.trim()===t); if(!e) return null; const r=e.getBoundingClientRect(); const x=r.x+60,y=r.y+r.height/2; const top=document.elementFromPoint(x,y); return {x,y,clickable:e.contains(top),dlg:!!document.querySelector('.q-dialog')};},PICK);
    L('option',JSON.stringify(o)); await p.screenshot({path:OUT+'/03-list-open.png'});
    if(o&&o.clickable){ await p.mouse.click(o.x,o.y); L('human: picked',PICK,'at',Date.now()-tc,'ms'); }
  }
  await state('after-pick'); await p.screenshot({path:OUT+'/04-after-pick.png'});
  const cont=p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first();
  await cont.waitFor({timeout:40000}).catch(()=>L('no Continue')); L('warning visible'); await p.waitForTimeout(HUMAN);
  await state('before-continue'); await p.screenshot({path:OUT+'/05-before-continue.png'});
  await cont.click({timeout:4000}).then(()=>L('human: clicked Continue at',Date.now()-tc,'ms')).catch(e=>L('continue failed',e.message.slice(0,80)));
  await p.waitForTimeout(800); await state('continue+0.8'); await p.screenshot({path:OUT+'/06-after-continue.png'});
  await p.waitForTimeout(15000); await state('settled'); await p.screenshot({path:OUT+'/07-settled.png'});
}
await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:0,downloadThroughput:-1,uploadThroughput:-1});
const v=await s.api('/api/work-orders/view/'+WO); const w=v.json?.data?.work_order||{}; L('RESULT WO',w.number,w.status_value,'invoice_id='+JSON.stringify(w.invoice_id),'billTo='+w.bill_to_company_name);
fs.writeFileSync(OUT+'/log.txt',log.join('\n'));
await s.browser.close();
