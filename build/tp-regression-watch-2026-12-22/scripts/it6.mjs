import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const E=PROD?'prod':'stg'; const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page; const L=(...a)=>console.log(...a);
const gets=[]; p.on('response',async r=>{ if(/pric|matri/i.test(r.url())&&/\/api\//.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,300)}catch(e){} gets.push(r.status()+' '+r.request().method()+' '+r.url().replace(/^https:\/\/[^/]+/,'').slice(0,120)+' -> '+b);} });
await p.goto(BASE+'/administration/settings',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(4000);
await p.getByText('Pricing',{exact:true}).first().click(); await p.waitForTimeout(6000); L('url',p.url().replace(BASE,''));
L('text',(await p.evaluate(()=>(document.querySelector('main')||document.body).innerText)).replace(/\s+/g,' ').slice(0,900));
L('ids',(await p.$$eval('[data-test-id]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id')))).filter(x=>!/nav|menu|link_|module|clock|global|notif|skip|page_admin/.test(x)).slice(0,40).join(' '));
await p.screenshot({path:EV+`/${E}-item6-pricing.png`});
L(gets.slice(0,8).join('\n')); await s.close();
