import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const net=[];
p.on('response',r=>{ if(/categor/i.test(r.url())&&r.request().method()!=='GET') net.push(r.status()+' '+r.request().method()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,200)); });
await p.goto(BASE+'/administration/categories',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
await p.getByText('ZZAUTOTEST TP tax exempt 32719',{exact:true}).click(); await p.waitForTimeout(3000);
console.log('dlg',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,600));
const tg=await p.$$eval('.q-dialog [role="checkbox"], .q-dialog .q-toggle, .q-dialog [data-test-id]',e=>e.map(x=>(x.getAttribute('data-test-id')||x.className.slice(0,30))+'|'+(x.getAttribute('aria-checked')||'')+'|'+(x.innerText||'').slice(0,30)));
console.log('ctrls',JSON.stringify(tg).slice(0,1500));
await p.screenshot({path:EV+'/prod-category-dialog.png'}); console.log(net.join('\n')); await s.close();
