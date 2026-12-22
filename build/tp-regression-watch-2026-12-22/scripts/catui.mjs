import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page;
for(const r of ['/administration/categories','/administration/parts-categories','/parts/categories']){ await p.goto(BASE+r,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000); const t=(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' '); console.log(r,p.url(), t.match(/.{0,120}ZZAUTOTEST TP tax exempt.{0,160}/)?.[0]||t.slice(0,200)); }
const net=[]; p.on('response',r=>{ if(/categor/.test(r.url())) net.push(r.status()+' '+r.request().method()+' '+r.url()); });
await p.reload(); await p.waitForTimeout(6000); console.log(net.join('\n')); await s.close();
