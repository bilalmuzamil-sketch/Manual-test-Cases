import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,wp,wo,tag,tax,total]=process.argv; const s=await boot(wp); const p=s.page; await p.setViewportSize({width:1500,height:900});
await p.goto(`${BASE}/workorders/${wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="financial_info_card"]',{timeout:60000}); await p.waitForTimeout(3000); await p.evaluate(()=>{const c=document.querySelector('[data-test-id="financial_info_card"]'); c.scrollIntoView({block:'center'});}); await p.waitForTimeout(800);
await shotWithRects(p,EV+`/${tag}-app.png`,{tax:{text:tax},total:{text:total},card:{sel:'[data-test-id="financial_info_card"]'}},2);
await s.close();
