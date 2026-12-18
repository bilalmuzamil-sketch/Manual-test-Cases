import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const MODE=process.argv[2], DELAY=Number(process.argv[3]||0), PICK=process.argv[4], WO=process.argv[5];
const OUT='/home/user/Manual-test-Cases/build/sv14445-billto-discount-race-2026-12-18/ev/'+MODE+(DELAY?'-'+DELAY:'');
fs.mkdirSync(OUT,{recursive:true});
const cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'));
const s=await open({env:'staging',cookies,dir:'/tmp/qa14445',vp:{width:1600,height:1000}});
const p=s.page; const T0=Date.now(); const t=()=>((Date.now()-T0)/1000).toFixed(2);
const log=[]; const L=(...a)=>{const m=t()+' '+a.join(' ');log.push(m);console.log(m);};
await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})});
 localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
L('APPVER',await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content));
if(DELAY) await p.route('**/api/work-orders/change-bill-to',async r=>{L('BILLTO save held',DELAY,'ms (COMPARISON ONLY - slow network simulated in the test browser)'); await new Promise(x=>setTimeout(x,DELAY)); await r.continue();});
p.on('request',r=>{const u=r.url(); if(/change-bill-to|invoices\/create/.test(u)&&r.method()!=='GET') L('REQ',r.method(),u.replace(/.*\/api/,''),(r.postData()||'').slice(0,120));});
p.on('response',r=>{const u=r.url(); if(/change-bill-to|invoices\/create/.test(u)) L('RES',r.status(),u.replace(/.*\/api/,''));});
await s.go('/workorders/'+WO+'/lines'); await p.waitForTimeout(3000);
const state=async tag=>{const x=await p.evaluate(()=>({url:location.pathname.split('/').pop(),billTo:document.querySelector('[data-test-id="text_bill_to_selected"]')?.innerText, selDis:document.querySelector('[data-test-id="select_bill_to"]')?.closest('.q-field')?.className.includes('disabled'), create:(b=>b?(b.disabled||b.getAttribute('aria-disabled')==='true'?'disabled':'enabled'):'none')(document.querySelector('[data-test-id="button_create_invoice_header"]')), dialog:[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').slice(0,90)), toasts:[...document.querySelectorAll('.q-notification')].map(n=>n.innerText.replace(/\s+/g,' '))})); L('STATE',tag,JSON.stringify(x)); return x;};
await state('start'); await p.screenshot({path:OUT+'/01-start.png'});
if(MODE.startsWith('gap')){
  const cb=await s.box('button_create_invoice_header'); await p.mouse.click(cb.x,cb.y); const tc=Date.now(); L('clicked Create Invoice');
  let got=null; const trace=[];
  while(Date.now()-tc<15000){
    const st=await p.evaluate(()=>{const f=document.querySelector('[data-test-id="select_bill_to"]'); const fld=f?.closest('.q-field'); const dlg=!!document.querySelector('.q-dialog'); let free=false,x=0,y=0; if(f&&!fld.className.includes('disabled')){const r=f.getBoundingClientRect(); x=r.x+r.width/2;y=r.y+r.height/2; const top=document.elementFromPoint(x,y); free=f.contains(top)||fld.contains(top);} return {dlg,dis:fld?fld.className.includes('disabled'):null,free,x,y};});
    const k=JSON.stringify([st.dlg,st.dis,st.free]); if(trace.at(-1)?.k!==k) trace.push({ms:Date.now()-tc,k});
    if(st.free&&!st.dlg){ got=st; break; }
    if(st.dlg) break;
    await p.waitForTimeout(15);
  }
  L('picker timeline after click [dialogPresent, pickerDisabled, pickerClickable]:',JSON.stringify(trace));
  if(!got){ L('NO GAP: picker never clickable before the warning covered the page'); await p.screenshot({path:OUT+'/02-no-gap.png'}); }
  else {
    await p.mouse.click(got.x,got.y); L('clicked Bill To picker in the gap at',Date.now()-tc,'ms');
    const opt=p.locator('.q-menu .q-item').filter({hasText:PICK}).first();
    const ok=await opt.waitFor({timeout:8000}).then(()=>true).catch(()=>false); await p.screenshot({path:OUT+'/02-gap-menu.png'});
    const cont1=p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first(); await cont1.waitFor({timeout:15000}).catch(()=>{}); L('warning visible over the open list'); await p.screenshot({path:OUT+'/02b-warning-over-list.png'});
    if(ok){ const o=await p.evaluate(t=>{const e=[...document.querySelectorAll('.q-menu .q-item')].find(i=>i.innerText.trim()===t); if(!e) return null; const r=e.getBoundingClientRect(); const x=r.x+60,y=r.y+r.height/2; const top=document.elementFromPoint(x,y); return {x,y,top:(top?.className||'').toString().slice(0,60), topIsOption:e.contains(top)};},PICK);
      L('what is on top of the option:',JSON.stringify(o));
      await p.mouse.click(o.x,o.y); L('plain mouse click on',PICK); await p.waitForTimeout(150); }
    await state('after-pick'); await p.screenshot({path:OUT+'/03-after-pick.png'});
    const cont=p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first();
    await cont.waitFor({timeout:15000}).catch(()=>L('no Continue'));
    await state('before-continue'); await p.screenshot({path:OUT+'/04-before-continue.png'});
    await cont.click({timeout:4000}).then(()=>L('clicked Continue')).catch(e=>L('continue failed',e.message.slice(0,100)));
    await p.waitForTimeout(250); await state('continue+0.25'); await p.screenshot({path:OUT+'/05-right-after-continue.png'});
    await p.waitForTimeout(Math.max(DELAY,1000)+3000); await state('settled'); await p.screenshot({path:OUT+'/06-settled.png'});
  }
} else if(MODE.startsWith('pick-then-create')){
  const sb=await s.box('select_bill_to'); await p.mouse.click(sb.x,sb.y);
  const opt=p.locator('.q-menu .q-item').filter({hasText:PICK}).first(); await opt.waitFor({timeout:10000});
  await opt.click(); L('picked Bill To',PICK); await state('just-picked'); await p.screenshot({path:OUT+'/02-just-picked.png'});
  const cb=await s.box('button_create_invoice_header'); await p.mouse.click(cb.x,cb.y); L('clicked Create Invoice');
  await p.waitForTimeout(400); await state('create+0.4'); await p.screenshot({path:OUT+'/03-create-clicked.png'});
  const cont=p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first();
  const seen=await cont.waitFor({timeout:6000}).then(()=>true).catch(()=>false);
  L('warning appeared within 6s:',seen); await state('6s'); await p.screenshot({path:OUT+'/04-6s.png'});
  if(seen){ await cont.click(); L('clicked Continue'); }
  await p.waitForTimeout(Math.max(DELAY,1000)+4000); await state('settled'); await p.screenshot({path:OUT+'/05-settled.png'});
  if(!seen){ const cb2=await s.box('button_create_invoice_header'); const sum=await state('before-retry');
    if(cb2){ await p.mouse.click(cb2.x,cb2.y); L('RETRY Create Invoice'); }
    else { const f=await p.evaluate(()=>{const e=[...document.querySelectorAll('button')].find(b=>/^Create Invoice$/i.test(b.innerText.trim())&&b.getBoundingClientRect().width>0); if(!e)return null; const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,id:e.getAttribute('data-test-id')};}); L('retry button',JSON.stringify(f)); if(f) await p.mouse.click(f.x,f.y); }
    const c2=await cont.waitFor({timeout:8000}).then(()=>true).catch(()=>false); L('retry warning:',c2); await p.screenshot({path:OUT+'/06-retry-warning.png'}); if(c2){ await cont.click(); L('retry Continue'); await p.waitForTimeout(4000);} await state('after-retry'); await p.screenshot({path:OUT+'/07-after-retry.png'}); }
} else if(MODE==='keyboard'){
  const cb=await s.box('button_create_invoice_header'); await p.mouse.click(cb.x,cb.y);
  await p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first().waitFor({timeout:15000}); L('warning visible');
  const foc=[]; for(let i=0;i<20;i++){ await p.keyboard.press('Tab'); foc.push(await p.evaluate(()=>{const a=document.activeElement; return (a.closest('.q-dialog')?'DIALOG:':'PAGE:')+(a.getAttribute('data-test-id')||a.closest('[data-test-id]')?.getAttribute('data-test-id')||a.tagName);})); }
  L('focus walk with Tab x20:',JSON.stringify(foc));
  const c=p.locator('.q-dialog button').filter({hasText:/^Cancel$/}).first(); if(await c.count()) await c.click();
}
fs.writeFileSync(OUT+'/log.txt',log.join('\n'));
await s.browser.close();
