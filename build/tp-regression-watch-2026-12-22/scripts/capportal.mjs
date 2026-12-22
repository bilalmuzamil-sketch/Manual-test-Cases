import fs from 'fs'; import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const {chromium}=pkg;
import {port} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev/'; const [,,host,state,num,tag,tax,total]=process.argv; const P=port('/tmp/qatpc');
const b=await chromium.launch({args:[`--proxy-server=http://127.0.0.1:${P}`,'--ignore-certificate-errors','--no-sandbox']}); const ctx=await b.newContext({viewport:{width:1300,height:900},deviceScaleFactor:2,ignoreHTTPSErrors:true,storageState:state}); const p=await ctx.newPage();
await p.goto(`https://${host}/approvals`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(4000); await p.getByText(num,{exact:true}).first().click(); await p.waitForTimeout(5000);
await p.getByText('Price Summary').first().scrollIntoViewIfNeeded(); await p.evaluate(()=>window.scrollBy(0,-120)); await p.waitForTimeout(800);
await shotWithRects(p,EV+`${tag}-portal.png`,{tax:{text:tax},total:{text:total},sum:{text:'Price Summary'}},2);
await b.close();
