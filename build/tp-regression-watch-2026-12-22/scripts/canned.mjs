import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const E=PROD?'prod':'stg'; const d=JSON.parse(fs.readFileSync(EV+`/${E}-item3.json`,'utf8'));
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page;
const gets=[]; p.on('response',async r=>{ if(/canned/i.test(r.url())&&r.request().method()==='GET'){ try{gets.push({u:r.url().replace(/^https:\/\/[^/]+/,''),t:await r.text()})}catch(e){} } });
await p.goto(BASE+'/administration/settings',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(5000);
const link=p.getByText('Canned Lines',{exact:true}).first(); await link.click(); await p.waitForTimeout(6000); console.log('url',p.url().replace(BASE,''));
const srch=p.locator('input[placeholder*="earch"]').first(); if(await srch.count()){ await srch.fill(d.PN); await p.waitForTimeout(3000); }
const row=p.locator('tr,.q-item').filter({hasText:d.PN}).first(); console.log('row',await row.count()); if(await row.count()){ await row.click(); await p.waitForTimeout(5000); }
const t=(await p.evaluate(()=>(document.querySelector('.q-dialog')||document.querySelector('main')||document.body).innerText)).replace(/\s+/g,' ');
const i=t.indexOf(d.PN); console.log('canned view',p.url().replace(BASE,''),'|',i<0?t.slice(0,300):t.slice(Math.max(0,i-100),i+200));
for(const g of gets.filter(g=>g.t.includes(d.PN)||/\/[0-9a-f-]{36}/.test(g.u))) console.log('GET',g.u.slice(0,140),(g.t.match(/"(sell_price|price|cost|part_number)":[^,}]*/g)||[]).slice(0,8).join(' '));
await p.screenshot({path:EV+`/${E}-item3-canned.png`}); await s.close();
