import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; fs.mkdirSync('/tmp/qa8s',{recursive:true});
const s=await open({env:'staging',dir:'/tmp/qa8s',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:2}); const p=s.page;
const net=[]; p.on('response',async r=>{ if(/\/api\//.test(r.url())&&r.request().method()!=='GET'&&!/preferences/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,200)}catch(e){} net.push(r.status()+' '+r.request().method()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,100)+' -> '+b);} });
await p.goto(s.host.app+'/administration/categories/b25c5c04-fe8d-4c21-a15c-a02c69f1ee5d',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
const mv=p.locator('button').filter({hasText:/more_vert/}).first(); console.log('menu btn',await mv.count()); await mv.click(); await p.waitForTimeout(1500);
const items=await p.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].map(i=>i.innerText.trim()+(i.classList.contains('disabled')||i.getAttribute('aria-disabled')==='true'?' [greyed]':' [enabled]')));
console.log('Uncategorized ⋮ menu:',JSON.stringify(items));
const di=p.locator('.q-menu .q-item').filter({hasText:/delete/i}).first(); if(await di.count()){ await di.hover(); await p.waitForTimeout(1500); console.log('tooltip',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.q-tooltip')].map(e=>e.innerText).join('|')))); }
await shotWithRects(p,EV+'/stg-item8-uncategorized-menu.png',{menu:{sel:'.q-menu'}},2).catch(e=>console.log('shot',e.message));
await p.keyboard.press('Escape');
await p.goto(s.host.app+'/administration/categories/new',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
const name=p.locator('main input[type=text]').first(); await name.fill('Uncategorized'); await p.waitForTimeout(800);
await p.click('[data-test-id="button_create_category"]'); await p.waitForTimeout(3500);
console.log('after Create:',p.url().replace(s.host.app,''),'| toast',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | '))));
console.log('field message',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.q-field__messages,.text-negative')].map(e=>e.innerText.trim()).filter(Boolean).join(' | '))));
await shotWithRects(p,EV+'/stg-item8-create-uncategorized.png',{toast:{sel:'.q-notification'}},2).catch(e=>console.log('shot',e.message));
// put back the shared admin account's category-list preference we changed
const r=await s.api('/api/users/me/preferences/settings-categories',{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify({value:{search:'zz 123',sortBy:'matrix',descending:false}})}); console.log('pref restore',r.status);
console.log(net.join('\n')); await s.browser.close();
