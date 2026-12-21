import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,wp,wo,tag,pn]=process.argv; const s=await boot(wp); const p=s.page;
await p.setViewportSize({width:1600,height:1300});
await p.goto(`${BASE}/workorders/${wo}/finance`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
await p.locator('[data-test-id="invoice-summary-total"]').scrollIntoViewIfNeeded(); await p.evaluate(()=>window.scrollBy(0,-500)); await p.waitForTimeout(1200);
await shotWithRects(p,EV+`/${tag}-item4.png`,{row:{text:pn,closest:'tr'},linetot:{text:/^Line total/},parts:{sel:'[data-test-id="invoice-summary-parts"]'},total:{sel:'[data-test-id="invoice-summary-total"]'}},2);
await s.close();
