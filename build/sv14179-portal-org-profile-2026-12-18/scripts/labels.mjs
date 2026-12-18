import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'staging',dir:'/tmp/qa14179',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1440,height:900}}); const p=s.page;
await s.go('/administration/settings'); await p.waitForTimeout(4000);
console.log('tabs',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.q-tab')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.innerText.trim()))));
const org=p.locator('.q-tab').filter({hasText:/^Organization/}).first(); if(await org.count()){ await org.click(); await p.waitForTimeout(2500); console.log('org tab text',(await p.evaluate(()=>document.querySelector('main, .q-page')?.innerText||'')).replace(/\s+/g,' ').slice(0,300)); console.log('logo controls',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('[data-test-id]')].map(e=>e.getAttribute('data-test-id')).filter(x=>/logo/i.test(x))))); }
const av=await p.evaluate(()=>{const e=document.querySelector('[data-test-id="button_profile_menu"],[data-test-id*="profile_menu"]'); return e?e.getAttribute('data-test-id'):null;}); console.log('profile btn',av);
if(av){ await p.click(`[data-test-id="${av}"]`); await p.waitForTimeout(1500); console.log('menu',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].map(e=>e.innerText.replace(/\s+/g,' ').trim())))); }
await s.close();
