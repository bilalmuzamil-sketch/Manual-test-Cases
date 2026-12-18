import {start,seeded,EV} from './lib.mjs';
const s=await start(); const p=s.page; const w=seeded()[0];
await p.goto('https://app.staging.shopview.com/workorders/'+w.id+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
console.log(p.url()); console.log((await s.ids()).filter(x=>/invoice|finance|tab|payment/i.test(x)).join('\n'));
await p.screenshot({path:EV+'/x1.png'}); await s.close();
