import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const k=process.argv[2]; const s=await start('st',{dpr:2,vp:{width:1440,height:1000},tag:'c'}); const o=await s.tab(s.W[k].id); const p=o.p; await p.waitForTimeout(1500);
await p.goto(p.url().split('?')[0].replace(/\/lines.*/,'/finance'),{waitUntil:'domcontentloaded'}).catch(()=>{}); await p.waitForTimeout(8000);
for(const f of p.frames()){ const t=await f.evaluate(()=>document.body?.innerText||'').catch(()=>''); if(/amount removed/.test(t)) console.log('FRAME',f.url().slice(0,80),t.slice(Math.max(0,t.indexOf('amount removed')-200),t.indexOf('amount removed')+250)); }
await p.screenshot({path:process.argv[3]}); console.log(p.url().replace(/[0-9a-f-]{36}/,'<id>')); process.exit(0)
