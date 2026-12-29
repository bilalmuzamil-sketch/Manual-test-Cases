import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('st',{dpr:2,vp:{width:1280,height:1250},tag:'b'}); const o=await s.tab(s.W.xf_1.id); const p=o.p; await p.waitForTimeout(4500);
await p.getByText('Details',{exact:true}).first().click(); await p.waitForTimeout(3000); await p.mouse.move(5,5);
await p.evaluate(()=>{ const w=document.createTreeWalker(document.body,4); let t; while(t=w.nextNode()){ const x=t.textContent.trim(),e=t.parentElement; if(!e.getBoundingClientRect().width) continue; if(/^Install kingpin kits/.test(x)) e.setAttribute('data-qa','k'); if(x==='Rebuild front end') e.setAttribute('data-qa','a'); } });
console.log(await shotWithRects(p,'/tmp/coach/n/U2.png',{k:{sel:'[data-qa="k"]'},a:{sel:'[data-qa="a"]'}},2)); process.exit(0)
