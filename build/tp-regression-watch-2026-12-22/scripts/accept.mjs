import fs from 'fs'; import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const {chromium}=pkg; import {port} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
fs.mkdirSync('/tmp/qatpc',{recursive:true}); const P=port('/tmp/qatpc');
const b=await chromium.launch({args:[`--proxy-server=http://127.0.0.1:${P}`,'--ignore-certificate-errors','--no-sandbox']}); const p=await (await b.newContext({ignoreHTTPSErrors:true})).newPage();
await p.goto(fs.readFileSync('/tmp/tp/techinvite.txt','utf8').trim(),{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
console.log('url',p.url()); console.log((await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,300));
console.log((await p.$$eval('input,[data-test-id]',e=>e.map(x=>(x.getAttribute('data-test-id')||'')+':'+(x.type||'')))).join(' '));
await p.screenshot({path:'/tmp/claude-0/s/603979787929/scratchpad/accept.png'});
const pw=fs.readFileSync('/tmp/tp/pw','utf8').trim();
const pws=p.locator('input[type=password]'); const n=await pws.count(); for(let i=0;i<n;i++) await pws.nth(i).fill(pw);
const fn=p.locator('input[type=text]'); console.log('text inputs',await fn.count());
const btn=p.locator('[data-test-id="button_login"]'); console.log('btn',await btn.count(), await btn.innerText().catch(()=>''));
if(await btn.count()){ await btn.click(); await p.waitForTimeout(6000); }
console.log('after',p.url(), (await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,200));
await b.close();
