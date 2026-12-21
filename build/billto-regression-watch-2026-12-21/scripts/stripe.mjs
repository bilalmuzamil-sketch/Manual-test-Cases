import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const EV='/home/user/Manual-test-Cases/build/billto-regression-watch-2026-12-21/ev/';
const s=await open({env:'staging',dir:'/tmp/qabtp',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1440,height:1000},dpr:2}); const p=s.page;
await p.goto(process.argv[2],{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForSelector('#cardNumber',{timeout:60000}).catch(e=>console.log('no card field')); await p.waitForTimeout(1500);
console.log('inputs',JSON.stringify(await p.$$eval('input,button',e=>e.filter(x=>x.offsetParent).map(x=>[x.tagName,x.id,x.name,x.type,x.getAttribute('data-testid'),(x.innerText||x.placeholder||'').slice(0,30)].join('|')))));
const cb=p.locator('[data-testid="card-accordion-item-button"]'); if(await cb.count()){ await cb.click(); await p.waitForTimeout(2000); console.log('inputs2',JSON.stringify(await p.$$eval('input',e=>e.filter(x=>x.offsetParent).map(x=>[x.id,x.name].join('|'))))); }
await p.waitForTimeout(12000);
for(const fr of p.frames()){ const ins=await fr.$$eval('input',e=>e.map(x=>[x.id,x.name,x.autocomplete,x.placeholder].join('|'))).catch(()=>[]); if(ins.length) console.log('frame',fr.url().slice(0,70),JSON.stringify(ins)); }
const fill=async(sels,v)=>{ for(const fr of p.frames()){ for(const sel of sels){ const l=fr.locator(sel); if(await l.count().catch(()=>0)){ await l.first().fill(v).catch(()=>{}); return sel; } } } return null; };
console.log('fill',await fill(['#cardNumber','input[name="cardnumber"]','input[autocomplete="cc-number"]'],'4242424242424242'),await fill(['#cardExpiry','input[name="exp-date"]','input[autocomplete="cc-exp"]'],'12 / 34'),await fill(['#cardCvc','input[name="cvc"]','input[autocomplete="cc-csc"]'],'123'),await fill(['#billingName','input[autocomplete="cc-name"]','input[name="billingName"]'],'ZZAUTOTEST Payer'),await fill(['#billingPostalCode','input[autocomplete="postal-code"]','input[name="billingPostalCode"]','input[name="postalCode"]'],'10001'));
await p.screenshot({path:EV+'stg-stripe-filled.png'});
p.mouse.click(987,665).catch(e=>console.log('submit err',e.message.slice(0,100)));
for(const t of [10000,10000,10000]){ await p.waitForTimeout(t); console.log('pay',p.url().slice(0,100),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,500)); }
await p.screenshot({path:EV+'stg-after-pay.png',fullPage:true}); await s.close();
