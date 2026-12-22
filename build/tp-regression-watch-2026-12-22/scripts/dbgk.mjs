import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const E=PROD?'prod':'stg'; const st=JSON.parse(fs.readFileSync(EV+`/${E}-tdec.json`)); const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page;
await p.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
console.log((await s.ids()).filter(x=>/line|part|more|menu|request/i.test(x)).join(' | '));
await s.close();
