import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,k,out,rx]=process.argv; const s=await start('st',{dpr:2,vp:{width:1440,height:1350},tag:'e'}); const o=await s.tab(s.W[k].id); const p=o.p; await p.waitForTimeout(1500);
await p.goto(p.url().split('?')[0].replace(/\/lines.*/,'/finance'),{waitUntil:'domcontentloaded'}).catch(()=>{}); await p.getByText(new RegExp(rx.replace('^','').replace('$',''))).first().waitFor({timeout:30000}); await p.waitForTimeout(1500); await p.mouse.move(5,5);
await p.evaluate(rx=>{ const w=document.createTreeWalker(document.body,4); let t; while(t=w.nextNode()){ if(new RegExp(rx).test(t.textContent.trim())) t.parentElement.setAttribute('data-qa','e'); } },rx);
console.log(await shotWithRects(p,'/tmp/coach/n/'+out,{e:{sel:'[data-qa="e"]'}},2)); process.exit(0)
