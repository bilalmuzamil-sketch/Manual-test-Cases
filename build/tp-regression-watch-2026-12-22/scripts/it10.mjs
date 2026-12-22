import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page; const E=PROD?'prod':'stg';
const reqs=[]; p.on('response',r=>{ if(/tier/i.test(r.url())) reqs.push(r.status()+' '+r.url().replace(/^https:\/\/[^/]+/,'').split('?')[0]); });
const N=process.env.SLOW?2:5;
if(process.env.SLOW){ const c=await p.context().newCDPSession(p); await c.send('Network.enable'); await c.send('Network.emulateNetworkConditions',{offline:false,latency:400,downloadThroughput:50000,uploadThroughput:50000}); console.log('slow 3G on'); }
const cust=PROD?'ac451dff-502d-4852-9587-49fa0e73369e':'9a07fe86-a669-4559-8e0d-6ed30df2e8f3'; const res=[];
const toastAfter=async()=>{ let t=''; for(let i=0;i<8;i++){ t=await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')); if(t) break; await p.waitForTimeout(400);} return t; };
for(let i=0;i<N;i++){ await p.goto(BASE+'/customers',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_new_customer"]',{timeout:180000}); await p.click('[data-test-id="button_new_customer"]'); await p.waitForTimeout(process.env.SLOW?9000:2000);
  const d=(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText.slice(0,40):'none'})).replace(/\s+/g,' '); res.push(`new#${i+1} dlg="${d}" toast="${await toastAfter()}"`); }
for(let i=0;i<N;i++){ await p.goto(BASE+'/customers/'+cust+'/work-orders',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_edit_customer"]',{timeout:180000}); await p.click('[data-test-id="button_edit_customer"]'); await p.waitForTimeout(process.env.SLOW?9000:2000);
  const d=(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText.slice(0,40):'none'})).replace(/\s+/g,' '); res.push(`edit#${i+1} dlg="${d}" toast="${await toastAfter()}"`); }
await p.screenshot({path:EV+`/${E}-item10-edit-customer${process.env.SLOW?'-slow':''}.png`});
console.log(res.join('\n')); console.log('tier requests',reqs.length,JSON.stringify(Object.entries(reqs.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{}))));
await s.close();
