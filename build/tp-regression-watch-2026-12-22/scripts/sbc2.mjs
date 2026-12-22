import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev', WHO=process.env.WHO||'admin', TAG=process.env.TAG||WHO;
const D='/tmp/qa9'+WHO+E; fs.mkdirSync(D,{recursive:true});
const WP=process.env.WP||(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'), TZ=process.env.TZ2||(PROD?'Asia/Karachi':'America/Edmonton');
const creds=fs.readFileSync(WHO==='tech'?''+(process.env.TECHCREDS||'/tmp/prod/creds.tptech'):'/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:creds[0],pw:creds[1],vp:{width:1600,height:1000},dpr:1}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:WHO==='tech'?'tech':'admin',vp:{width:1600,height:1000},dpr:1});
const p=s.page;
await s.api('/api/iam/change-location',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:WP,workplace_timezone:TZ})});
await p.evaluate(([w,t])=>{localStorage.setItem('location',w);localStorage.setItem('timezone',t);},[WP,TZ]);
const fe=(await s.api('/api/auth/me/fe-permissions')).json?.data; 
await p.goto(s.host.app+'/reports/sales-by-customer',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(10000);
const url=p.url().replace(s.host.app,'');
if(!/sales-by-customer/.test(url)){ console.log(JSON.stringify({E,TAG,url,note:'report not reachable'})); await s.browser.close(); process.exit(0); }
if(!(await p.locator('[data-test-id="filter_chip_dateRange"]').count())){ const t=(await p.evaluate(()=>(document.querySelector('main')||document.body).innerText)).replace(/\s+/g,' ').slice(0,300); console.log(JSON.stringify({E,TAG,url,sfd:fe?.cross_toggles?.seeFinancialData,perms:(fe?.fe_permissions||[]).join(','),note:'report page without filters',text:t})); await p.screenshot({path:EV+`/${E}-item9-sbc-${TAG}.png`}); await s.browser.close(); process.exit(0); }
if(process.env.RANGE){ await p.click('[data-test-id="filter_chip_dateRange"]'); await p.waitForTimeout(1500); const opts=await p.evaluate(()=>[...document.querySelectorAll('.q-menu, .q-dialog, [role=menu], [role=listbox], .q-popup-proxy')].map(i=>i.innerText.replace(/\s+/g,' ').slice(0,400))); console.log('range options',JSON.stringify(opts)); const o=p.locator('.q-menu *, [role=menu] *, .q-dialog *').filter({hasText:new RegExp('^\\s*('+process.env.RANGE+')\\s*$','i')}).last(); const o0=p.locator('.q-menu .q-item').filter({hasText:new RegExp(process.env.RANGE,'i')}).first(); if(await o.count()){ await o.click(); await p.waitForTimeout(6000);} await p.keyboard.press('Escape'); await p.waitForTimeout(1500);}
const chips=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^="filter_chip_"]')].map(e=>e.innerText.replace(/\s+/g,' ').trim()).join(' | '));
await p.click('[data-test-id="button_sbc_expand_all"]').catch(()=>{}); await p.waitForTimeout(5000);
const vb=await p.$$eval('[data-test-id^="button_sbc_expand_asset_"]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id')));
for(const id of vb.slice(0,60)){ await p.click(`[data-test-id="${id}"]`).catch(()=>{}); await p.waitForTimeout(600);} await p.waitForTimeout(3000);
const r=await p.evaluate(()=>{ const out={svcLink:0,psLink:0,plain:[],sample:{}}; const tbl=document.querySelector('[data-test-id="table_sales_by_customer"]'); if(!tbl) return out;
  tbl.querySelectorAll('[data-test-id*="sbc_invoice"]').forEach(e=>{ const h=e.getAttribute('href')||''; const isA=e.tagName==='A'&&h; const t=e.innerText.trim();
    if(isA&&/part-sale/.test(h)){out.psLink++; out.sample.ps=t+' -> '+h;} else if(isA){out.svcLink++; out.sample.svc=t+' -> '+h;} else out.plain.push(e.tagName+':'+e.getAttribute('data-test-id').replace(/[0-9a-f-]{36}/,'<id>')+':'+t); });
  out.plainCount=out.plain.length; out.plain=out.plain.slice(0,4); return out; });
console.log(JSON.stringify({E,TAG,sfd:fe?.cross_toggles?.seeFinancialData,perms:(fe?.fe_permissions||[]).filter(x=>/report|partSales|invoicing|workOrdersView/.test(x)).join(','),chips,assetRowsExpanded:vb.length,...r}));
await p.screenshot({path:EV+`/${E}-item9-sbc-${TAG}.png`}); await s.browser.close();
