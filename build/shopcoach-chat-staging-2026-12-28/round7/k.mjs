import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('st',{dpr:2,vp:{width:1280,height:1150},tag:'b'}); const o=await s.tab(s.W.tg_4.id); const p=o.p; await p.waitForTimeout(4000);
await p.evaluate(()=>{ const w=document.createTreeWalker(document.body,4); let t; const tag=(re,q)=>{ const w=document.createTreeWalker(document.body,4); let t,last; while(t=w.nextNode()) if(re.test(t.textContent.trim())&&t.parentElement.getBoundingClientRect().width>0) last=t.parentElement; if(last) last.setAttribute('data-qa',q); };
 tag(/^Water pump gasket$/,'g'); tag(/^water pump gasket removed$/,'c'); tag(/^The water pump: water pump gasket removed$/,'r'); });
console.log(await p.evaluate(()=>[...document.querySelectorAll('[data-qa]')].map(e=>[e.dataset.qa,e.outerHTML.slice(0,120)])));
console.log(await shotWithRects(p,'/tmp/coach/n/K1.png',{msg:{text:/^Use RTV instead of the gasket$/},c:{sel:'[data-qa="c"]'},g:{sel:'[data-qa="g"]'},r:{sel:'[data-qa="r"]'}},2));
await p.getByRole('button',{name:/^Add \d+ Line/}).last().click(); await p.waitForTimeout(9000); process.exit(0)
