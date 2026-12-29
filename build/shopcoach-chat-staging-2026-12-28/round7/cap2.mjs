import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('st',{dpr:2,vp:{width:1280,height:1150},tag:'b'});
const tag=(p,re,q)=>p.evaluate(([r,q])=>{ const re=new RegExp(r); const w=document.createTreeWalker(document.body,4); let t,last; while(t=w.nextNode()) if(re.test(t.textContent.trim())&&t.parentElement.getBoundingClientRect().width>0) last=t.parentElement; if(last) last.setAttribute('data-qa',q); return last&&last.outerHTML.slice(0,200); },[re,q]);
const S=q=>({sel:`[data-qa="${q}"]`});
{ const o=await s.tab(s.W.ti_2.id); const p=o.p; await p.waitForTimeout(3500); console.log(await tag(p,'amount removed','r'),await tag(p,'^How long will the whole job take\\?$','m')); console.log(await shotWithRects(p,'/tmp/coach/n/L1.png',{m:S('m'),r:S('r')},2)); }
{ const o=await s.tab(s.W.ts_1.id); const p=o.p; await p.waitForTimeout(3500); console.log(await tag(p,'^Never mind, we supply it$','m'),await tag(p,'^Coolant \\(gallon\\)$|^Coolant$','c'),await tag(p,'^Replace the radiator$','n')); console.log(await shotWithRects(p,'/tmp/coach/n/M1.png',{m:S('m'),c:S('c'),n:S('n')},2)); console.log((await o.txt()).slice(-800)); }
process.exit(0)
