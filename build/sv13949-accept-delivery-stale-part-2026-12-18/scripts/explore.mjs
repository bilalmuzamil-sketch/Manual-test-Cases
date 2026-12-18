import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [ENV,TAG]=process.argv.slice(2); const seed=JSON.parse(fs.readFileSync(`../ev/seed-${ENV}-${TAG}.json`,'utf8'));
const OUT=`/home/user/Manual-test-Cases/build/sv13949-accept-delivery-stale-part-2026-12-18/ev/explore-${ENV}-${TAG}`; fs.mkdirSync(OUT,{recursive:true});
const opts={env:ENV,dir:'/tmp/qa13949'+ENV,vp:{width:1440,height:900},dpr:1};
if(ENV==='staging') opts.cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); else { const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); opts.user=u; opts.pw=p; }
const s=await open(opts); const p=s.page;
if(ENV==='staging') await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})}); localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
console.log('MARKER',JSON.stringify(await s.marker()));
p.on('request',r=>{if(r.method()==='POST'&&/inventory\/orders/.test(r.url())) console.log('REQ',r.url().replace(/.*\/api/,''),(r.postData()||'').slice(0,300));});
p.on('response',r=>{if(r.request().method()==='POST'&&/inventory\/orders/.test(r.url())) console.log('RES',r.status(),r.url().replace(/.*\/api/,''));});
const ids=async re=>p.evaluate(r=>[...document.querySelectorAll('[data-test-id]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.getAttribute('data-test-id')).filter(x=>new RegExp(r).test(x)),re);
await s.go(`/order/${seed.orderId}`); await p.waitForTimeout(4000); await p.screenshot({path:OUT+'/01-order.png'});
console.log('ids',JSON.stringify(await ids('order_item|edit|receive|part')));
const ed=(await ids('^button_edit_order_item_'))[0]; console.log('edit',ed);
await p.click(`[data-test-id="${ed}"]`); await p.waitForTimeout(2000); await p.screenshot({path:OUT+'/02-edit-modal.png'});
console.log('modal ids',JSON.stringify(await ids('select_part|input_order|button_')));
// open the part picker, type B's number
await p.click('[data-test-id="select_part"]'); await p.waitForTimeout(500); await p.keyboard.press('Control+A'); await p.keyboard.press('Backspace'); await p.keyboard.type(seed.B.number,{delay:30}); await p.waitForTimeout(2500);
await p.screenshot({path:OUT+'/03-picker.png'});
const opts2=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.innerText.replace(/\s+/g,' ').trim()).slice(0,10)); console.log('options',JSON.stringify(opts2));
const opt=p.locator('.q-menu .q-item').filter({hasText:seed.B.number}).first(); if(await opt.count()){ await opt.click(); console.log('picked B option'); } await p.waitForTimeout(1200);
await p.screenshot({path:OUT+'/04-picked.png'}); console.log('desc',await p.inputValue('[data-test-id="input_order_item_description"]').catch(()=>'?'));
await p.click('[data-test-id="button_save_order_item"]'); await p.waitForTimeout(3000); await p.screenshot({path:OUT+'/05-saved.png'});
console.log('row',await p.evaluate(()=>document.querySelector('[data-test-id="order_items_table"]')?.innerText.replace(/\s+/g,' ').slice(0,300)));
await s.close();
