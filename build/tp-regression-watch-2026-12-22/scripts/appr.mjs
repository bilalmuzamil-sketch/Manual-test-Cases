import fs from 'fs'; import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const {chromium}=pkg;
import {port} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import {rects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev/'; const P=port('/tmp/qatpc');
const b=await chromium.launch({args:[`--proxy-server=http://127.0.0.1:${P}`,'--ignore-certificate-errors','--no-sandbox']}); const ctx=await b.newContext({viewport:{width:1440,height:1100},deviceScaleFactor:2,ignoreHTTPSErrors:true,storageState:(process.argv[3]||'/tmp/tp/portal-state.json')}); const p=await ctx.newPage();
const host=process.argv[2]||'staging.portal.shopview.com'; const STF=process.argv[3]||'/tmp/tp/portal-state.json';
await p.goto(`https://${host}/approvals`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(5000);
console.log('list',p.url(),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,600));
const links=await p.$$eval('a[href*="approval"]',a=>[...new Set(a.map(x=>x.href))]); console.log('links',links.join(' '));
const num=process.argv[4]; if(num){ await p.getByText(num,{exact:true}).first().click(); } else { await p.locator('table tbody tr').first().click(); }
await p.waitForTimeout(6000); console.log('url',p.url());
const t=(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' '); const i=t.indexOf('Price Summary'); console.log('summary',i>=0?t.slice(i,i+500):t.slice(0,1500)); console.log('full',t.slice(0,i));
const o=await rects(p,{tax:{text:/Sales Tax/},total:{text:/^Total$/}},2); const TG=(host.startsWith('staging')?'stg':'prod')+(process.argv[4]||''); fs.writeFileSync(EV+TG+'-portal-approval.json',JSON.stringify(o));
await p.screenshot({path:EV+(host.startsWith('staging')?'stg':'prod')+(process.argv[4]||'')+'-portal-approval.png',fullPage:true}); await b.close();
