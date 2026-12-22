import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const host='staging.portal.shopview.com'; const EV='/home/user/Manual-test-Cases/build/billto-regression-watch-2026-12-21/ev/'; const [,,step]=process.argv;
const s=await open({env:'staging',dir:'/tmp/qabtp',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1440,height:1000},dpr:2}); const p=s.page;
const pj=JSON.parse(fs.readFileSync(`/tmp/orgb/portal-A.json`,'utf8'));
await p.context().addCookies(pj.cookies.map(c=>{const [nv]=c.split(';'); const i=nv.indexOf('='); return {name:nv.slice(0,i),value:nv.slice(i+1),domain:host,path:'/'};}));
const net=[]; p.on('response',async r=>{const m=r.request().method(); if(m!=='GET'&&!/cdn-cgi|sentry|stripe\.com\/b|r\.stripe/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,300)}catch(e){} net.push(r.status()+' '+m+' '+r.url().slice(0,110)+' '+(r.request().postData()||'').slice(0,200)+' -> '+b.replace(/\s+/g,' '));}});
await p.goto(`https://${host}/deposits`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(5000);
await p.getByRole('button',{name:'Collect Deposit'}).first().click(); await p.waitForTimeout(3000);
console.log('dlg',(await p.evaluate(()=>{const d=document.querySelector('[role="dialog"]');return d?d.innerText:document.body.innerText.slice(0,800)})).replace(/\s+/g,' ').slice(0,1200));
console.log('fields',JSON.stringify(await p.$$eval('[role="dialog"] input,[role="dialog"] button,[role="dialog"] select,[role="dialog"] [role="combobox"]',els=>els.map(e=>[e.tagName,e.type,e.name,e.placeholder,(e.innerText||'').trim().slice(0,40),e.getAttribute('aria-label')].join('|')))));
await p.getByRole('button',{name:'Select a work order or part sale'}).click(); await p.waitForTimeout(1500);
console.log('pop',JSON.stringify(await p.$$eval('input',e=>e.filter(x=>x.offsetParent).map(x=>[x.placeholder,x.type,x.getAttribute('role')].join('|')))));
const si=p.locator('input[placeholder*="earch"]').last(); await si.fill('48426'); await p.waitForTimeout(4000);
console.log('items',(await p.evaluate(()=>{const d=[...document.querySelectorAll('[data-radix-popper-content-wrapper],[role="listbox"],[cmdk-list],[role="dialog"]')].map(e=>e.innerText).join(' ## ');return d})).replace(/\s+/g,' ').slice(0,900));
const opts=await p.$$eval('[role="option"]',e=>e.map(x=>x.innerText.replace(/\s+/g,' '))); console.log('opts',JSON.stringify(opts));
await p.getByText(/48426/).last().click(); await p.waitForTimeout(1500);
await p.fill('[role="dialog"] input[type="number"]','25'); await p.fill('input[placeholder="Shown on the deposit in ShopView"]','ZZAUTOTEST self-pay deposit');
await p.screenshot({path:EV+'v4-stg-portal-collect-filled.png'});
const all=[]; p.context().on('request',r=>{ if(!/cdn-cgi|sentry|\.(js|css|png|svg|woff2?)(\?|$)/.test(r.url())) all.push(r.method()+' '+r.url().slice(0,120)); });
const pops=[]; p.context().on('page',pg=>pops.push(pg));
await p.getByRole('button',{name:'Continue online'}).click(); await p.waitForTimeout(1500); await p.getByText('Card',{exact:false}).first().click().catch(()=>{}); await p.waitForTimeout(800);
await p.getByRole('button',{name:'Continue to checkout'}).click(); for(const t of [3000,6000]){ await p.waitForTimeout(t); await p.screenshot({path:EV+'v4-stg-portal-checkout-'+t+'.png'}); console.log('t'+t, p.url(), (await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,700)); }
const card=async(sel,v)=>{ const l=p.locator(sel); if(await l.count()){ await l.first().fill(v); return 1;} return 0; };
const cb=p.locator('[data-testid="card-accordion-item-button"],button:has-text("Card")'); if(await cb.count()) { await cb.first().click().catch(()=>{}); await p.waitForTimeout(1500); }
console.log('fill', await card('#cardNumber','4242424242424242'), await card('#cardExpiry','12 / 34'), await card('#cardCvc','123'), await card('#billingName','ZZAUTOTEST Payer'), await card('#billingPostalCode','T1H6N4'), await card('#email','zzautotest@example.com'));
await p.screenshot({path:EV+'stg-portal-stripe-filled.png'});
await p.locator('button[type="submit"], [data-testid="hosted-payment-submit-button"]').first().click(); 
for(const t of [8000,8000]){ await p.waitForTimeout(t); console.log('pay', p.url().slice(0,120), (await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,600)); }
await p.screenshot({path:EV+'stg-portal-after-pay.png',fullPage:true});
await s.close(); process.exit(0);
console.log('reqs',all.join('\n')); console.log('pops',pops.map(x=>x.url()).join(' ; '));
console.log('url',p.url()); console.log('after',(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,1200));
console.log('frames',p.frames().map(f=>f.url().slice(0,90)).join(' ; '));
await p.screenshot({path:EV+'stg-portal-collect-next.png',fullPage:true});
console.log(net.join('\n')); await s.close();
