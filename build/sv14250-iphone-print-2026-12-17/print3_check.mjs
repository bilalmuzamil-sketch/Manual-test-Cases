import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [user,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const engine=process.argv[2]||'chromium'; const out='/home/user/Manual-test-Cases/build/sv14250-iphone-print-2026-12-17/live-'+engine;
fs.mkdirSync(out,{recursive:true});
const s=await open({env:'prod',user,pw,dir:'/tmp/qa14250'+engine,device:'iPhone 12 Pro',engine});
const p=s.page, ctx=s.ctx;
console.log('APPVER',await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content));
await p.waitForTimeout(3000); await s.go('/workorders').catch(async()=>{await p.waitForTimeout(3000);});
const tabs=await p.evaluate(()=>[...document.querySelectorAll('.q-tab,[role=tab]')].map(e=>(e.innerText||'').trim()).filter(Boolean));
console.log('TABS',JSON.stringify(tabs));
const c=p.locator('.q-tab,[role=tab]').filter({hasText:/^Completed/i}).first();
if(await c.count()){ const bb=await c.boundingBox(); await p.mouse.click(bb.x+bb.width/2,bb.y+bb.height/2); await p.waitForTimeout(4000);}
const apiLog=[]; p.on('request',r=>{if(/\/api\/work-orders/.test(r.url())&&r.method()==='GET')apiLog.push(r.url())});
await p.goto(p.url().replace('assigned_to_me=1&',''),{waitUntil:'networkidle'}).catch(()=>{}); await p.waitForTimeout(3000);
let ids=await p.evaluate(()=>[...new Set([...document.querySelectorAll('a[href*="/workorders/"]')].map(a=>(a.getAttribute('href').match(/workorders\/([0-9a-f-]{36})/)||[])[1]).filter(Boolean))]);
console.log('APILOG',apiLog.slice(0,5)); if(!ids.length){ const r=await p.evaluate(async u=>{const x=await fetch(u,{credentials:'include'});return x.json()},apiLog.find(u=>/pagination/.test(u))); const arr=(r.data&&(r.data.work_orders||r.data.collection||r.data))||[]; console.log('SAMPLE',JSON.stringify((r.data.collection||[])[0]||{}).slice(0,300)); ids=(Array.isArray(arr)?arr:[]).map(w=>w.id).filter(Boolean); console.log('KEYS',Object.keys(r.data||{}).slice(0,10)); }
console.log('IDS',ids.length, p.url());
await p.screenshot({path:out+'/00-list.png'});
ids=ids.slice(0,3);
const log=[];
let pdfReqs=[];
p.on('response',async r=>{ if(/pdf/i.test(r.url())) pdfReqs.push({u:r.url().replace(/https:\/\/[^/]+/,''),st:r.status(),ct:r.headers()['content-type']}); });
for(const [i,id] of ids.entries()){
  pdfReqs=[];
  await s.go('/workorders/'+id+'/finance').catch(async()=>{await p.waitForTimeout(3000); await s.go('/workorders/'+id+'/finance');});
  await p.waitForTimeout(2500);
  const num=await p.evaluate(()=>document.title+' | '+((document.body.innerText.match(/S-\d+|INV-[\w-]+/)||[''])[0]));
  const pr=await s.box(null).catch(()=>null);
  const b=await p.evaluate(()=>{const e=document.querySelector('[data-test-id$="print_invoice"]'); if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,tid:e.getAttribute('data-test-id'),dis:e.disabled||e.getAttribute('aria-disabled')};});
  if(!b){ log.push({i,id,num,err:'no print button'}); await p.screenshot({path:out+`/${i+1}-nobutton.png`}); continue; }
  const popP=ctx.waitForEvent('page',{timeout:30000}).catch(()=>null);
  await p.mouse.click(b.x,b.y);
  const pop=await popP; const seq=[];
  if(pop){ for(const t of [200,1500,4000,9000]){ await new Promise(r=>setTimeout(r,t-(seq.at(-1)?.t||0))); seq.push({t,url:pop.url().slice(0,60),txt:await pop.evaluate(()=>document.body?document.body.innerText.slice(0,40):'').catch(e=>'ERR')}); }
    await pop.screenshot({path:out+`/${i+1}-popup.png`}).catch(()=>{}); await pop.close(); }
  await p.waitForTimeout(800);
  const toast=await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()));
  log.push({i:i+1,id,num,button:b.tid,popup:!!pop,seq,toast,pdfReqs:[...pdfReqs]});
  // download
  pdfReqs=[];
  const d=await p.evaluate(()=>{const e=document.querySelector('[data-test-id$="download_invoice"]'); if(!e) return null; const r=e.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2};});
  if(d){ const dlP=p.waitForEvent('download',{timeout:30000}).catch(()=>null); const pop2P=ctx.waitForEvent('page',{timeout:30000}).catch(()=>null);
    await p.mouse.click(d.x,d.y); const dl=await Promise.race([dlP,pop2P]);
    let info=null; if(dl&&dl.suggestedFilename){ const f=out+`/${i+1}-`+dl.suggestedFilename(); await dl.saveAs(f); info={file:f.split('/').pop(),bytes:fs.statSync(f).size, head:fs.readFileSync(f).slice(0,5).toString()}; } else if(dl){ info={popup:dl.url().slice(0,60)}; await dl.close(); }
    log.at(-1).download=info; log.at(-1).dlReqs=[...pdfReqs]; }
  await p.screenshot({path:out+`/${i+1}-finance.png`});
}
fs.writeFileSync(out+'/log.json',JSON.stringify(log,null,1));
console.log(JSON.stringify(log,null,1));
await s.browser.close();
