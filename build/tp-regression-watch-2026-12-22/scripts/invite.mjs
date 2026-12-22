import fs from 'fs'; import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const {chromium}=pkg;
import {port} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev/'; const pw=fs.readFileSync('/tmp/tp/pw','utf8').trim();
fs.mkdirSync('/tmp/qatpc',{recursive:true}); const P=port('/tmp/qatpc');
const b=await chromium.launch({args:[`--proxy-server=http://127.0.0.1:${P}`,'--ignore-certificate-errors','--no-sandbox']}); const ctx=await b.newContext({viewport:{width:1440,height:1000},deviceScaleFactor:2,ignoreHTTPSErrors:true}); const p=await ctx.newPage();
const [,,url]=process.argv;
if(url){ await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(5000);
 console.log('invite',p.url(),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,500));
 await p.getByRole('button',{name:'Accept Invitation'}).click().catch(()=>p.getByText('Accept Invitation').last().click()); await p.waitForTimeout(6000); console.log('step2',p.url(),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,500));
 console.log('inputs',JSON.stringify(await p.$$eval('input',e=>e.map(x=>[x.name,x.type,x.id].join('|')))));
 for(const sel of ['input[name="password"]','input[name="password_confirmation"]']) if(await p.locator(sel).count()) await p.fill(sel,pw);
 for(const [sel,v] of [['input[name="first_name"]','ZZ'],['input[name="last_name"]','PRDVAL TP']]) if(await p.locator(sel).count()&&!(await p.locator(sel).inputValue())) await p.fill(sel,v);
 const cbs=p.locator('button[role="checkbox"],input[type="checkbox"]'); for(let i=0;i<await cbs.count();i++) await cbs.nth(i).click().catch(()=>{});
 await p.locator('button[type="submit"], button:has-text("Create"), button:has-text("Register"), button:has-text("Sign up")').first().click({timeout:15000}).catch(e=>console.log('nosubmit')); await p.waitForTimeout(8000);
 console.log('after',p.url(),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,1200));
 fs.writeFileSync(process.argv[3]||'/tmp/tp/portal-state.json',JSON.stringify(await ctx.storageState()));
 await p.screenshot({path:EV+'stg-portal-customer-home.png',fullPage:true}); }
await b.close();
