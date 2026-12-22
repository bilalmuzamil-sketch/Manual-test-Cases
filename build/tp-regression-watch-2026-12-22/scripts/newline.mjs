import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const E=PROD?'prod':'stg'; const d=JSON.parse(fs.readFileSync(EV+`/${E}-item3.json`,'utf8'));
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page; const L=(...a)=>console.log(...a);
const net=[]; p.on('response',async r=>{ if(/\/api\//.test(r.url())&&r.request().method()!=='GET'&&!/sentry|preferences|recent-entities/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,150)}catch(e){} net.push(r.status()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,200)+' -> '+b);} });
await p.goto(BASE+'/workorders/'+d.W+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_new_line"]',{timeout:90000}); await p.waitForTimeout(2500);
await p.click('[data-test-id="button_new_line"]'); await p.waitForTimeout(2500);
L('dialog',(await p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,250))));
const ids=await p.$$eval('.q-dialog [data-test-id]',e=>e.map(x=>x.getAttribute('data-test-id'))); L('ids',ids.join(','));
const cs=p.locator('.q-dialog [data-test-id*="canned"]').first(); L('canned control',await cs.count());
if(await cs.count()){ await cs.click(); await p.waitForTimeout(800); await p.keyboard.type(d.PN); await p.waitForTimeout(2500);
  const opt=p.locator('.q-menu .q-item').filter({hasText:d.PN}).first(); L('option',await opt.count()); if(await opt.count()){ await opt.click(); await p.waitForTimeout(2500); }
  L('dialog after pick',(await p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,400))));
  const sv=p.locator('.q-dialog button').filter({hasText:/save|create|add/i}).last(); L('save btn',await sv.innerText().catch(()=>'')); await sv.click(); await p.waitForTimeout(5000); }
L(net.join('\n'));
const pr=(await s.A('GET',`/api/work-orders/${d.W}/parts/list-requests-by-line?search=`)).j.data.collection.flatMap(l=>l.part_requests.map(x=>({...x,ln:l.line_name})));
for(const x of pr) L('part',JSON.stringify({line:x.ln,pn:x.part_number,status:x.status,cost:x.cost,sell:x.sell_price}));
await p.screenshot({path:EV+`/${E}-item3-newline-canned.png`}); await s.close();
