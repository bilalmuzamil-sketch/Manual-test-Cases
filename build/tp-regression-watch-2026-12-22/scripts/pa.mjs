import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev', TAG=process.env.TAG;
const D='/tmp/qa9pa'+E; fs.mkdirSync(D,{recursive:true}); const creds=fs.readFileSync(process.env.TECHCREDS||'/tmp/prod/creds.tptech2','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:creds[0],pw:creds[1],vp:{width:1600,height:1000},dpr:1}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'tech',vp:{width:1600,height:1000},dpr:1});
const p=s.page; const T=PROD?{svc:'/workorders/0c9e1678-a879-4fe0-95ef-669450a5e594/finance',ps:'/parts/part-sale/9d24630b-54ca-45a0-a30c-4fc333ab567f/part-requests'}:{svc:'/workorders/e233639d-ccc4-4d77-93fd-76e715e75e4c/finance',ps:'/parts/part-sale/a6b12f39-ae10-49c4-a68f-b0d469b382cf/part-requests'};
const out={E,TAG};
for(const [k,u] of Object.entries(T)){ await p.goto(s.host.app+u,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000); const t=(await p.evaluate(()=>(document.querySelector('main')||document.body).innerText)).replace(/\s+/g,' ');
  out[k]={landed:p.url().replace(s.host.app,''), invoiceShown:/Invoice|INVOICE/.test(t)&&/Total/.test(t), text:t.slice(0,160)}; await p.screenshot({path:EV+`/${E}-item9-open-${k}-${TAG}.png`}); }
console.log(JSON.stringify(out)); await s.browser.close();
