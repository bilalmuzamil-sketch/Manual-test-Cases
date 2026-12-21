import {start,EV,BASE} from './lib.mjs';
const [,,wo,tag]=process.argv; const s=await start('/tmp/qabt',{width:1600,height:1100},1); const p=s.page;
await p.goto(`${BASE}/workorders/${wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
console.log(p.url()); await p.screenshot({path:EV+`/${tag}.png`,fullPage:true});
const t=await p.evaluate(()=>document.body.innerText); console.log(t.replace(/\n+/g,' | ').slice(0,3500));
await s.close();
