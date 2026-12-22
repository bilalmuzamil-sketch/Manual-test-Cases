import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
const [,,wp,wo,tab,tag]=process.argv; const s=await boot(wp); const p=s.page;
await p.goto(`${BASE}/workorders/${wo}/${tab}`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
const t=(await p.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | '); {const k=t.indexOf('Financial Info'); console.log('FIN',t.slice(k,k+400));}
console.log((await s.ids()).filter(x=>/email|send|portal|approv|contact|estimate/i.test(x)).join(' | '));
await p.screenshot({path:EV+`/${tag}.png`,fullPage:true}); await s.close();
