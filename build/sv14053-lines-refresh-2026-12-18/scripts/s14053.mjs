import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import {shotWithRects as SR} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [ENV,SCEN,WO,HOLD,WOB,NUMB]=process.argv.slice(2); const hold=Number(HOLD||0);
const DPR=Number(process.env.DPR||1); const OUT=`/home/user/Manual-test-Cases/build/sv14053-lines-refresh-2026-12-18/${DPR>1?'ev2':'ev'}/${ENV}-${SCEN}`; fs.mkdirSync(OUT,{recursive:true});
const opts={env:ENV,dir:'/tmp/qa14053'+ENV,vp:{width:1440,height:900},dpr:DPR};
if(ENV==='staging') opts.cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'));
else { const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); opts.user=u; opts.pw=p; }
const MK={num:{text:/^S\d*-\d+$/},status:{text:/^(Review|Complete|Invoiced|In Progress|Estimate)$/},btn:{sel:'[data-test-id="button_mark_reviewed"]'},line:{text:'ZZAUTOTEST SV-14053 line',closest:'tr'},nav:{text:/^Work Orders$/,within:'header *'},create:{text:/^Create Work Order$/,closest:'button'},dialog:{sel:'.q-dialog .q-card'},dtitle:{text:/^New Line$/,within:'.q-dialog *'}};
const s=await open(opts); const p=s.page; const T0=Date.now(); const t=()=>((Date.now()-T0)/1000).toFixed(2); const log=[]; const L=(...a)=>{const m=t()+' '+a.join(' ');log.push(m);console.log(m);};
if(ENV==='staging') await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})});
 localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
L('MARKER',JSON.stringify(await s.marker()));
const lineReqs=[]; let after=false;
p.on('request',r=>{const u=new URL(r.url()); if(r.method()==='GET'&&/\/api\/work-orders\/.*lines/.test(u.pathname)){ lineReqs.push({t:t(),after,path:u.pathname}); L('GET',u.pathname);} if(/change-status/.test(u.pathname)&&r.method()==='POST') L('REQ POST',u.pathname,(r.postData()||'').slice(0,120));});
p.on('response',r=>{const u=new URL(r.url()); if(/change-status/.test(u.pathname)) L('RES',r.status(),u.pathname); if(/\/api\/work-orders\/lines\/?$/.test(u.pathname)) L('EMPTY-ID RESPONSE',r.status(),u.pathname);});
p.on('console',m=>{ if(m.type()==='error') L('console.error',m.text().slice(0,150)); });
if(hold) await p.route('**/api/work-orders/change-status',async r=>{L('status change held',hold,'ms (COMPARISON ONLY)'); await new Promise(x=>setTimeout(x,hold)); await r.continue();});
await s.go('/workorders/'+WO+'/lines'); await p.waitForTimeout(2500);
await SR(p,OUT+'/01-wo-lines.png',MK,DPR);
L('mark reviewed button',JSON.stringify(await s.box('button_mark_reviewed')));
await s.glideClick('button_mark_reviewed'); L('clicked Mark Reviewed'); after=true;
await p.waitForTimeout(150);
const conf=p.locator('.q-dialog button').filter({hasText:/^Confirm review$/}).first();
if(await conf.count()){ await p.screenshot({path:OUT+'/02-dialog.png'}); await conf.click(); L('clicked Confirm review'); }
if(SCEN.startsWith('board')){
  const nav=p.locator('a,button,.q-tab,.q-item').filter({hasText:/^Work Orders$/}).first(); const nb=await nav.boundingBox(); await p.mouse.click(nb.x+nb.width/2,nb.y+nb.height/2); L('clicked Work Orders (top menu)');
  await p.waitForTimeout(hold+5000); await SR(p,OUT+'/03-board-after.png',MK,DPR);
  // D: New Work Order dialog opens and closes after the review settled
  const cw=p.locator('button').filter({hasText:/^Create Work Order$/}).first();
  await cw.click(); L('clicked Create Work Order'); await p.waitForSelector('.q-dialog',{timeout:10000}); await p.waitForTimeout(1200); await SR(p,OUT+'/04-new-wo-dialog.png',MK,DPR);
  const xb=await p.evaluate(()=>{const d=[...document.querySelectorAll('.q-dialog')].pop(); const b=[...d.querySelectorAll('button')].find(b=>/close/i.test(b.innerText)||/close/i.test(b.getAttribute('aria-label')||'')); if(!b) return null; const r=b.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,label:b.getAttribute('aria-label')||b.innerText};});
  L('X button',JSON.stringify(xb)); await p.mouse.click(xb.x,xb.y); L('clicked the dialog X');
  const conf=p.locator('.q-dialog button').filter({hasText:/^Close$/}).last(); const seen=await conf.waitFor({timeout:5000}).then(()=>true).catch(()=>false);
  L('second confirmation shown:',seen); if(seen){ await p.screenshot({path:OUT+'/04b-close-confirmation.png'}); await conf.click(); L('clicked Close'); }
  await p.waitForTimeout(1500); const closed=await p.evaluate(()=>!document.querySelector('.q-dialog')); L('New Work Order dialog closed:',closed); await SR(p,OUT+'/05-after-close.png',MK,DPR);
} else if(SCEN.startsWith('otherwo')){
  // go to the board, search B and open it while the review is still held
  const nav=p.locator('a,button,.q-tab,.q-item').filter({hasText:/^Work Orders$/}).first(); const nb=await nav.boundingBox(); await p.mouse.click(nb.x+nb.width/2,nb.y+nb.height/2); L('clicked Work Orders');
  await p.waitForTimeout(1200);
  await p.evaluate(n=>{ const a=[...document.querySelectorAll('a[href*="/workorders/"]')]; window.__found=a.length; },NUMB);
  // open B through the app router (same as clicking its card)
  const routed=await p.evaluate(id=>{ const app=document.querySelector('#q-app')?.__vue_app__; const r=app?.config?.globalProperties?.$router; if(!r) return false; r.push('/workorders/'+id+'/lines'); return true;},WOB);
  L('opened empty work order B via the app router (in-app navigation, no reload):',routed,NUMB);
  await p.waitForTimeout(hold+5000);
  const rows=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^="line_row"],.work-order-line, tr')].map(e=>e.innerText.replace(/\s+/g,' ').slice(0,80)).filter(x=>/ZZAUTOTEST/.test(x)));
  const txt=await p.evaluate(()=>document.body.innerText.includes('ZZAUTOTEST SV-14053 line'));
  L('on B: page shows A\'s line text?',txt,'rows',JSON.stringify(rows)); L('URL',p.url());
  await SR(p,OUT+'/03-wo-b-after.png',MK,DPR);
  if(SCEN==='otherwo-back'){
    await p.evaluate(id=>{ const r=document.querySelector('#q-app').__vue_app__.config.globalProperties.$router; r.push('/workorders/'+id+'/lines'); },WO);
    L('back to A via the app router'); await p.waitForTimeout(3500);
    const a=await p.evaluate(()=>({status:[...document.querySelectorAll('.q-badge,.q-chip')].map(e=>e.innerText.trim()).filter(Boolean).slice(0,4), hasLine:document.body.innerText.includes('ZZAUTOTEST SV-14053 line'), url:location.pathname}));
    L('back on A:',JSON.stringify(a)); await SR(p,OUT+'/04-back-on-a.png',MK,DPR);
  }
}
L('LINE GETs',JSON.stringify(lineReqs));
const empty=lineReqs.filter(r=>/\/lines\/?$/.test(r.path)); L('EMPTY-ID line requests:',empty.length);
fs.writeFileSync(OUT+'/log.txt',log.join('\n'));
await s.browser.close();
