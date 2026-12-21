import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const WP=PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'; const E=PROD?'prod':'stg';
const st=JSON.parse(fs.readFileSync(EV+`/${E}-state.json`)); const s=await boot(WP); const p=s.page;
await p.goto(`${BASE}/workorders/${st.wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);

console.log('tip',await p.$$eval('.q-tooltip',e=>e.map(x=>x.innerText)));
console.log((await s.ids()).filter(x=>/invoice|create|banner|hold|limit|mileage|payment|dialog/i.test(x)).join(' | '));
const t=(await p.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | '); console.log(t.slice(0,1500));
await s.close();
