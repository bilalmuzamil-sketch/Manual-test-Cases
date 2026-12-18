import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [ENV,MODE,WO,PO,TAG]=process.argv.slice(2);
const DPR=Number(process.env.DPR||1); const OUT=`/home/user/Manual-test-Cases/build/sv14000-receive-date-cleared-2026-12-18/${DPR>1?'ev2':'ev'}/${ENV}-${MODE}${TAG?'-'+TAG:''}`; fs.mkdirSync(OUT,{recursive:true});
const opts={env:ENV,dir:'/tmp/qa14000'+ENV,vp:{width:Number(process.env.VPW||1440),height:900},dpr:DPR};
if(ENV==='staging') opts.cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); else { const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); opts.user=u; opts.pw=p; }
const s=await open(opts); const p=s.page; const T0=Date.now(); const t=()=>((Date.now()-T0)/1000).toFixed(2); const log=[]; const L=(...a)=>{const m=t()+' '+a.join(' ');log.push(m);console.log(m);};
if(ENV==='staging') await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})}); localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
L('MARKER',JSON.stringify(await s.marker()));
const errs=[]; p.on('pageerror',e=>{errs.push(e.message); L('PAGE ERROR (uncaught):',e.message.slice(0,160));});
p.on('console',m=>{ if(m.type()==='error') L('console.error',m.text().slice(0,160)); });
const recv=[]; p.on('request',r=>{const u=new URL(r.url()); if(r.method()==='POST'&&/receive/.test(u.pathname)&&!/receive-view/.test(u.pathname)){recv.push(u.pathname); L('RECEIVE REQUEST',u.pathname,(r.postData()||'').slice(0,200));}});
p.on('response',r=>{const u=new URL(r.url()); if(r.request().method()==='POST'&&/receive/.test(u.pathname)) L('RES',r.status(),u.pathname);});
const ids=async re=>p.evaluate(r=>[...document.querySelectorAll('[data-test-id]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.getAttribute('data-test-id')).filter(x=>new RegExp(r).test(x)),re);
// exact element boxes for annotation (Rule 131), in screenshot px
const marks=async(file)=>{ const m=await p.evaluate(({sfx,inv,bs})=>{const R=e=>{if(!e) return null; const b=e.getBoundingClientRect(); return b.width?[b.x,b.y,b.right,b.bottom]:null;};
  const dw=sfx&&document.querySelector(`[data-test-id="date_input_invoice_date_${sfx}"]`); const iw=inv&&document.querySelector(`[data-test-id="${inv}"]`);
  const btn=[...document.querySelectorAll(bs)].find(b=>b.getBoundingClientRect().width>0);
  const msg=[...document.querySelectorAll('div,p,span')].filter(e=>/^Something went wrong loading this section$/.test((e.innerText||'').trim())&&e.getBoundingClientRect().width>0).pop();
  let crash=null; if(msg){ let c=msg; while(c&&!(c.innerText||'').includes('Retry')) c=c.parentElement; crash=R(c); }
  const dmsg=dw&&dw.closest('.q-field')?.querySelector('.q-field__messages');
  return {date:R(dw&&dw.closest('.q-field')), date_msg:R(dmsg&&dmsg.innerText.trim()?dmsg:null), invoice:R(iw&&(iw.closest('.q-field')||iw)), button:R(btn), crash, crash_msg:R(msg)};},{sfx:suffix,inv:invIdG,bs:btnSelG});
  const o={}; for(const [k,v] of Object.entries(m)) if(v) o[k]=v.map(x=>x*DPR); fs.writeFileSync(OUT+'/'+file+'.json',JSON.stringify(o,null,1)); L('marks',file,Object.keys(o).join(',')); };
let invIdG=null; const btnSelG=MODE==='modal'?`[data-test-id^="button_receive_vendor"]`:`[data-test-id^="button_receive"]`;
let suffix;
if(MODE==='po'||MODE==='bulk'){ await s.go(MODE==='po'?`/order/${PO}?receive=1&workOrderId=${WO}`:`/bulk-receive?ids=${PO}`); await p.waitForTimeout(3500);
  if(MODE==='bulk'){ const tg=p.locator('[data-test-id*="toggle_po_"]').first(); L('toggle ids',JSON.stringify(await ids('toggle_'))); if(await tg.count()){ await tg.click(); L('expanded the first PO row (chevron)'); await p.waitForTimeout(1500);}
    const ck=p.locator('[data-test-id^="checkbox_po_"]').first(); if(await ck.count()){ await ck.click(); L('ticked the PO checkbox'); await p.waitForTimeout(800);}  const cb=p.locator('.q-checkbox').first(); }
  const dis=await ids('^date_input_invoice_date_'); L('date fields on page',JSON.stringify(dis)); suffix=dis[0]?dis[0].replace('date_input_invoice_date_',''):PO; }
else { await s.go(`/workorders/${WO}/lines`); await p.waitForTimeout(3500);
  const pt=await s.box('link_parts_tab'); if(pt){ await p.mouse.click(pt.x,pt.y); L('clicked the Parts tab'); } else { const t2=p.locator('.q-tab,a').filter({hasText:/^Parts( \(\d+\))?$/}).nth(1); await t2.click().catch(()=>{}); L('clicked Parts tab by text'); }
  await p.waitForTimeout(3000); L('url',p.url()); await p.screenshot({path:OUT+'/00a-parts-tab.png'});
  L('parts-tab ids',JSON.stringify(await ids('receive|accept|deliver|kebab|menu|part_request_actions')));
  // open the row's actions and click the receive item
  const act=await p.evaluate(()=>{const e=[...document.querySelectorAll('button,[role=button],.q-item')].find(b=>/^(Receive|Accept delivery|Receive parts)$/i.test((b.innerText||'').trim())&&b.getBoundingClientRect().width>0); if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,t:e.innerText.trim()};});
  L('direct receive control',JSON.stringify(act));
  if(act){ await p.mouse.click(act.x,act.y); }
  await p.waitForTimeout(2500); await p.screenshot({path:OUT+'/00-after-open.png'});
  L('modal ids',JSON.stringify(await ids('invoice|receive_parts|date_input')));
  const pc=p.locator('[data-test-id^="checkbox_receive_part_"]').first(); if(await pc.count()){ await pc.click(); L('ticked the part'); await p.waitForTimeout(800); }
  const di=(await ids('^date_input_invoice_date_'))[0]; suffix=di?di.replace('date_input_invoice_date_',''):null; }
L('suffix',suffix);
await p.screenshot({path:OUT+'/01-open.png'});
const invId=(await ids(`^input_(invoice_|invoice_number_)${suffix}$`))[0]||(await ids('^input_invoice'))[0]; L('invoice # field',invId); invIdG=invId;
if(invId){ await p.click(`[data-test-id="${invId}"]`); await p.keyboard.type('ZZ14000-'+Date.now().toString().slice(-6)); }
// cost/sell so that the date is the only missing thing
const cost=await ids('^input_(cost|sell)_'); L('cost/sell fields',JSON.stringify(cost));
for(const c of cost){ const v=await p.inputValue(`[data-test-id="${c}"]`).catch(()=>''); if(!v||v==='0'||v==='0.00'){ await p.fill(`[data-test-id="${c}"]`,c.includes('sell')?'40':'20',{timeout:3000}).catch(()=>{}); } }
const btnSel=MODE==='modal'?`[data-test-id^="button_receive_vendor"]`:`[data-test-id^="button_receive"]`;
const btnState=async()=>p.evaluate(s=>[...document.querySelectorAll(s)].filter(b=>b.getBoundingClientRect().width>0).map(b=>(b.getAttribute('data-test-id'))+':'+((b.disabled||b.getAttribute('aria-disabled')==='true'||b.classList.contains('disabled'))?'disabled':'enabled')),btnSel);
const dateVal=async()=>p.evaluate(id=>{const w=document.querySelector(`[data-test-id="date_input_invoice_date_${id}"]`); const i=w?.querySelector('input')||w; const f=w?.closest('.q-field')||w; return {value:i?.value, error:f?.classList.contains('q-field--error'), msg:(f?.querySelector('.q-field__messages')?.innerText||'').trim()};},suffix);
L('before: date',JSON.stringify(await dateVal()),'buttons',JSON.stringify(await btnState()));
// pick a day in the calendar
await p.click(`[data-test-id="date_icon_invoice_date_${suffix}"]`); await p.waitForTimeout(800);
const day=p.locator('.q-date__calendar-item--in button').filter({hasText:/^15$/}).first(); await day.click(); L('picked day 15'); await p.waitForTimeout(800);
const mid=await dateVal(); L('after pick: date',JSON.stringify(mid),'buttons',JSON.stringify(await btnState()));
await p.screenshot({path:OUT+'/02-date-picked.png'});
// open the calendar again and click the selected day again (clears it)
if(!(await p.locator('.q-date').count())){ await p.click(`[data-test-id="date_icon_invoice_date_${suffix}"]`); await p.waitForTimeout(800); }
const sel=p.locator('.q-date__calendar-item--in button').filter({hasText:/^15$/}).first(); await sel.click(); L('clicked the selected day 15 again (clears the date)'); await p.waitForTimeout(1200);
await p.keyboard.press('Escape'); await p.waitForTimeout(800);
const after=await dateVal(); const inv=invId?await p.inputValue(`[data-test-id="${invId}"]`).catch(()=>null):null;
L('after clear: date',JSON.stringify(after),'invoice # kept:',inv,'buttons',JSON.stringify(await btnState()));
await p.screenshot({path:OUT+'/03-date-cleared.png'}); await marks('03-date-cleared');
// try to submit
const b=await p.evaluate(s=>{const e=[...document.querySelectorAll(s)].find(b=>b.getBoundingClientRect().width>0); if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2};},btnSel);
if(b){ await p.mouse.click(b.x,b.y); L('clicked Receive with no date'); await p.waitForTimeout(2500); }
L('receive requests sent:',recv.length,'page errors:',errs.length,JSON.stringify(errs.map(e=>e.slice(0,120))));
await p.screenshot({path:OUT+'/04-after-submit-attempt.png'});
// click away (blur) and read the field again
if(MODE==='modal') await p.mouse.click(300,143); else await p.mouse.click(200,860); await p.waitForTimeout(800); L('after clicking away: date',JSON.stringify(await dateVal()));
await p.screenshot({path:OUT+'/05-blurred.png'}); await marks('05-blurred');
if(TAG==='full'){
  await p.click(`[data-test-id="date_icon_invoice_date_${suffix}"]`); await p.waitForTimeout(800);
  await p.locator('.q-date__calendar-item--in button').filter({hasText:/^16$/}).first().click(); await p.waitForTimeout(800); await p.keyboard.press('Escape'); await p.waitForTimeout(500);
  L('date re-picked',JSON.stringify(await dateVal()),'buttons',JSON.stringify(await btnState()));
  const b2=await p.evaluate(s=>{const e=[...document.querySelectorAll(s)].find(b=>b.getBoundingClientRect().width>0); const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2};},btnSel);
  const before=recv.length; await p.mouse.click(b2.x,b2.y); L('clicked Receive with the date set'); await p.waitForTimeout(4000);
  L('new receive requests:',recv.length-before,JSON.stringify(recv.slice(before)));
  await p.screenshot({path:OUT+'/06-received.png'});
}
fs.writeFileSync(OUT+'/log.txt',log.join('\n'));
await s.browser.close();
