import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs'; import fs from 'fs';
const s=await start('st',{dpr:2,vp:{width:1440,height:900},tag:'e'}); 
for(const [n,id] of [['old','f5e362e8-5636-485f-9fe9-b6bd6b79c09f'],['new','554e5583-b14c-4b65-abb2-37e376387dc1']]){ const o=await s.tab(id); const p=o.p; await p.goto(`https://app.staging.shopview.com/workorders/${id}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
 console.log(n,await p.evaluate(()=>[...document.querySelectorAll('button,[role=button]')].filter(e=>e.getBoundingClientRect().width&&/details|hours/i.test((e.textContent||'')+(e.getAttribute('aria-label')||'')+(e.dataset.testId||''))).map(e=>[(e.textContent||'').trim().slice(0,30),e.getAttribute('aria-label'),e.dataset.testId,JSON.stringify(e.getBoundingClientRect().toJSON()).slice(0,60)]))); await p.screenshot({path:`/tmp/coach/n/spl_${n}.png`}); }
process.exit(0)
