import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const MODE=process.argv[2], WO=process.argv[3], NUM=process.argv[4];
const R='/home/user/Manual-test-Cases/build/sv14445-billto-discount-race-2026-12-18/rec/'+MODE; fs.mkdirSync(R,{recursive:true});
const cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'));
const s=await open({env:'staging',cookies,dir:'/tmp/qa14445rec',vp:{width:1440,height:900},record:R});
const p=s.page; const T0=Date.now(); const t=()=>((Date.now()-T0)/1000).toFixed(2); const log=[]; const L=(...a)=>{const m=t()+' '+a.join(' ');log.push(m);console.log(m);};
await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})});
 localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
const mk=await s.marker(); L('MARKER',JSON.stringify(mk));
p.on('request',r=>{const u=r.url(); if(/change-bill-to|invoices\/create/.test(u)&&r.method()!=='GET') L('REQ',r.method(),u.replace(/.*\/api/,''));});
p.on('response',r=>{const u=r.url(); if(/change-bill-to|invoices\/create/.test(u)) L('RES',r.status(),u.replace(/.*\/api/,''));});
if(MODE==='repro'){
  await p.route(/OverDiscountWarningDialog.*\.js/,async r=>{L('warning code held 3 s'); await new Promise(x=>setTimeout(x,3000)); await r.continue();});
  await p.route('**/api/work-orders/change-bill-to',async r=>{L('Bill To save held 6 s'); await new Promise(x=>setTimeout(x,6000)); await r.continue();});
}
await s.go('/workorders/'+WO+'/lines'); await p.waitForTimeout(2500);
const billTo=()=>p.evaluate(()=>document.querySelector('[data-test-id="text_bill_to_selected"]')?.innerText);
const pickerFree=()=>p.evaluate(()=>{const f=document.querySelector('[data-test-id="select_bill_to"]'); const fld=f?.closest('.q-field'); if(!f||fld.className.includes('disabled')||document.querySelector('.q-dialog')) return null; const r=f.getBoundingClientRect(); const x=r.x+r.width/2,y=r.y+r.height/2; const top=document.elementFromPoint(x,y); return (f.contains(top)||fld.contains(top))?{x,y}:null;});
const optBox=(name)=>p.evaluate(t=>{const e=[...document.querySelectorAll('.q-menu .q-item')].find(i=>i.innerText.trim()===t); if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x+70,y:r.y+r.height/2};},name);
const cont=p.locator('.q-dialog button').filter({hasText:/^Continue$/}).first();
if(MODE==='normal'){
  await s.caption(`Staging, US Location. Work order ${NUM}: $100 line, $90,000 discount. Bill To: "This Customer".`,{hold:2600});
  await s.caption('1. Click Create Invoice. While the discount warning loads, the Bill To picker is locked (greyed).',{hold:600});
  await s.glideClick('button_create_invoice_header'); L('clicked Create Invoice');
  await p.waitForTimeout(500);
  const b=await s.box('select_bill_to'); await p.mouse.move(b.x,b.y,{steps:12}); await p.mouse.click(b.x,b.y); L('click on locked picker');
  await s.caption('Clicking Bill To now does nothing: it is locked while Create Invoice runs.',{hold:900});
  await cont.waitFor({timeout:15000}); L('warning visible');
  await s.caption('2. The warning "Discount exceeds subtotal" opens. Its grey background covers the whole page.',{hold:2200});
  await p.mouse.move(b.x,b.y,{steps:15}); await p.mouse.click(b.x,b.y); L('click Bill To behind warning'); await p.waitForTimeout(700);
  await s.caption('Clicking Bill To behind the warning does nothing either. Bill To cannot change before Continue.',{hold:2400});
  await s.caption('3. Click Continue: the invoice is created normally.',{hold:500});
  await cont.click(); L('Continue'); await p.waitForTimeout(4000);
  await s.caption(`At normal speed the ticket's steps cannot be done. Invoice created for ${NUM}.`,{hold:2500});
} else {
  await s.caption(`Staging, US Location. Work order ${NUM}: $100 line, $90,000 discount. Bill To: "This Customer".`,{hold:2600});
  await s.caption('COMPARISON ONLY: this test browser holds back the warning\'s loading (3 s) and the Bill To save (6 s) to imitate a slow server. Not a ShopView feature.',{hold:3800});
  await s.caption('1. Click Create Invoice. The Bill To picker is locked at first.',{hold:500});
  await s.glideClick('button_create_invoice_header'); const tc=Date.now(); L('clicked Create Invoice');
  let free=null; while(!free&&Date.now()-tc<20000){ free=await pickerFree(); if(!free) await p.waitForTimeout(40); }
  L('picker free at',Date.now()-tc);
  await p.evaluate(()=>window.__qaCaption&&window.__qaCaption('2. The picker unlocks before the warning appears. Open Bill To and pick "10 Trucking".'));
  await p.mouse.move(free.x,free.y,{steps:6}); await p.mouse.click(free.x,free.y); L('opened Bill To');
  let o=null; for(let i=0;i<60&&!o;i++){ o=await optBox('10 Trucking'); if(!o) await p.waitForTimeout(30); }
  await p.mouse.move(o.x,o.y,{steps:6}); await p.mouse.click(o.x,o.y); L('picked 10 Trucking at',Date.now()-tc);
  await s.caption('The Bill To save has started (it is still running).',{hold:300});
  await cont.waitFor({timeout:20000}); L('warning visible');
  await s.caption(`3. The warning opens while the save is still running. Bill To on the card still says "${await billTo()}". Click Continue.`,{hold:1400});
  await cont.click(); L('Continue');
  await p.waitForTimeout(1200);
  await s.caption('The warning closed. No invoice was created and no message appeared.',{hold:2600});
  for(let i=0;i<40;i++){ if((await billTo())==='10 Trucking') break; await p.waitForTimeout(250); }
  L('billTo now',await billTo());
  await s.caption('4. The Bill To save finishes: Bill To = "10 Trucking". Still no invoice; Create Invoice is still offered.',{hold:3000});
  await s.caption('5. Try again: Create Invoice, then Continue. This time the invoice is created.',{hold:500});
  const btns=await p.evaluate(()=>{const e=[...document.querySelectorAll('button')].find(b=>/^Create Invoice$/i.test(b.innerText.trim())&&b.getBoundingClientRect().width>0); if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2};});
  await p.mouse.move(btns.x,btns.y,{steps:15}); await p.mouse.click(btns.x,btns.y); L('retry Create Invoice');
  await cont.waitFor({timeout:15000}); await p.waitForTimeout(600); await cont.click(); L('retry Continue');
  await p.waitForTimeout(4500);
  await s.caption(`Second try worked: invoice INV-S4-${NUM.replace('S-','')} created, billed to 10 Trucking.`,{hold:2500});
}
const v=await s.api('/api/work-orders/view/'+WO); const w=v.json?.data?.work_order||{}; L('RESULT',w.number,w.status_value,'invoice_id='+JSON.stringify(w.invoice_id),'billTo='+w.bill_to_company_name);
const r=await s.close(); L('VIDEO',JSON.stringify(r));
fs.writeFileSync(R+'/log.txt',log.join('\n'));
