import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const d=JSON.parse(fs.readFileSync(EV+'/prod-item3.json','utf8'));
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const L=(...a)=>console.log(...a);
const net=[]; p.on('response',async r=>{ if(/\/api\//.test(r.url())&&r.request().method()!=='GET'&&!/sentry|preferences|recent-entities/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,200)}catch(e){} net.push(r.status()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,300)+' -> '+b);} });
await p.goto(BASE+'/workorders/'+d.W+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="line_title"]',{timeout:90000}); await p.waitForTimeout(3000);
const dd=p.locator('tr').filter({hasText:d.PN}).locator('text=Awaiting Receive').first(); L('status control',await dd.count()); await dd.click(); await p.waitForTimeout(1500);
const opts=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].map(i=>i.innerText.trim())); L('options',JSON.stringify(opts));
const rc=p.locator('.q-menu .q-item').filter({hasText:/^\s*Receive/}).first(); if(await rc.count()){ await rc.click(); await p.waitForTimeout(3000); L('after choose',p.url().replace(BASE,''),'| dialog',(await p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,300)))); }
await p.screenshot({path:EV+'/prod-item3-status-menu.png'});
L(net.join('\n')); await s.close();
