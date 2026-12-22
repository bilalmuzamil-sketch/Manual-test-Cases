// ENV=prod|staging node tdec2.mjs <cost> : Add Part -> more options (full dialog), type cost, preview vs saved
import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const E=PROD?'prod':'stg'; const st=JSON.parse(fs.readFileSync(EV+`/${E}-tdec.json`)); const cost=process.argv[2]||'1.005';
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page; const L=(...a)=>console.log(...a);
const net=[]; p.on('response',async r=>{const u=r.url(); if(/price|sell|calculat|matrix|part\/(make|change)/i.test(u)&&!/sentry/.test(u)){ let b=''; try{b=(await r.text()).slice(0,200)}catch(e){} net.push(r.status()+' '+r.request().method()+' '+u.replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,160)+' -> '+b);}});
await p.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_add_part"]',{timeout:60000}); await p.waitForTimeout(2000);
await p.locator('[data-test-id="button_add_part"]').first().click(); await p.waitForTimeout(2500);
const mo=p.locator('[data-test-id="button_more_options_inline_part"]'); if(await mo.count()){ await mo.click(); await p.waitForTimeout(1500); L('menu',JSON.stringify(await p.locator('.q-menu .q-item').allInnerTexts())); }
const items=p.locator('.q-menu .q-item'); if(await items.count()){ await items.filter({hasText:/more|detail|full|dialog|open|advanced/i}).first().click().catch(()=>{}); await p.waitForTimeout(2500); }
L('dlg',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,500));
const costIn=await p.$$eval('.q-dialog input',e=>e.map(x=>[x.getAttribute('data-test-id'),x.getAttribute('aria-label'),x.getAttribute('inputmode'),x.getAttribute('maxlength'),x.getAttribute('step')].join('|')));
L('inputs',JSON.stringify(costIn));
const pn='ZZ3E'+Date.now().toString().slice(-6);
const n=p.locator('.q-dialog [data-test-id="select_part"]'); await n.click(); await n.type(pn); await p.waitForTimeout(1500); await p.keyboard.press('Enter'); await p.waitForTimeout(800); await p.locator('.q-dialog [data-test-id="input_workorder_part_description"]').click();
await p.fill('.q-dialog [data-test-id="input_workorder_part_description"]','ZZAUTOTEST three-decimal cost dialog');
await p.fill('.q-dialog [data-test-id="input_workorder_part_quantity"]','1');
L('after pn',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,300), JSON.stringify(await p.$$eval('[data-test-id="input_part_cost"]',e=>e.map(x=>[x.disabled,x.readOnly,x.offsetParent!==null]))));
const c=p.locator('[data-test-id="input_part_cost"]').first(); await p.evaluate(()=>{const i=document.querySelector('[data-test-id="input_part_cost"]'); i.scrollIntoView({block:'center'}); i.focus(); if(i.select) i.select();}); await p.keyboard.press('Backspace'); await p.keyboard.type(cost,{delay:90}); await p.waitForTimeout(2500);
await p.screenshot({path:EV+`/${E}-tdec2-typed.png`}); L('dlg now',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,300), JSON.stringify(await p.$$eval('.q-dialog input',e=>e.map(x=>(x.getAttribute('data-test-id')||x.getAttribute('aria-label'))+'='+x.value))));
L('while typing: cost box',JSON.stringify(await p.$eval('[data-test-id="input_part_cost"]',x=>x.value)),'sell',await p.$eval('[data-test-id="input_workorder_part_sell_price"]',x=>x.value));
await p.screenshot({path:EV+`/${E}-tdec2-typed.png`});
await p.keyboard.press('Tab'); await p.waitForTimeout(2500);
L('after leaving cost: cost box',JSON.stringify(await p.$eval('[data-test-id="input_part_cost"]',x=>x.value)),'sell',await p.$eval('[data-test-id="input_workorder_part_sell_price"]',x=>x.value));
await shotWithRects(p,EV+`/${E}-5v4-before-save.png`,{cost:{sel:'[data-test-id="input_part_cost"]',closest:'label'},sell:{sel:'[data-test-id="input_workorder_part_sell_price"]',closest:'label'},dlg:{sel:'.q-dialog .q-card'}},2);
const bb=await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(x=>/Save Part/i.test(x.innerText||''));if(!b)return null;const r=b.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2,t:b.innerText,dt:b.getAttribute('data-test-id')}}); console.log('save btn',JSON.stringify(bb)); if(bb) await p.mouse.click(bb.x,bb.y); else await p.mouse.click(1027,766); await p.waitForTimeout(6000); console.log('dlg after save',(await p.evaluate(()=>{const d=document.querySelector('.q-dialog');return d?d.innerText:'none'})).replace(/\s+/g,' ').slice(0,200));
const ls=(await s.A('GET','/api/work-orders/lines/'+st.wo)).j.data.collection; const pr=ls.flatMap(l=>l.part_requests||[]).find(x=>x.part_number===pn);
L('saved',JSON.stringify(pr&&{cost:pr.cost,sell:pr.sell_price,pn}));
await p.reload({waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_add_part"]',{timeout:60000}); await p.waitForTimeout(3000);
const rr=await p.evaluate(pn=>{const tr=[...document.querySelectorAll('tr')].find(t=>t.innerText.includes(pn)); if(!tr) return null; tr.scrollIntoView({block:'center'}); return tr.innerText.replace(/\s+/g,' ');},pn); L('row',rr); await p.waitForTimeout(800);
await shotWithRects(p,EV+`/${E}-5v4-after-save.png`,{row:{text:pn,closest:'tr'},desc:{text:'ZZAUTOTEST three-decimal cost dialog'}},2);
L(net.join('\n')); await s.close();
