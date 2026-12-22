import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await boot('b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page; const L=(...a)=>console.log(...a);
const writes=[]; p.on('request',r=>{ if(/\/api\//.test(r.url())&&!['GET'].includes(r.method())&&/pric|matri/i.test(r.url())) writes.push(r.method()+' '+r.url()); });
await p.goto(BASE+'/administration/pricing/matrices/bc466caf-f9b4-49e8-b586-fb55ab46cd05',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
L('url',p.url().replace(BASE,'')); L('head',(await p.evaluate(()=>(document.querySelector('main')||document.body).innerText)).replace(/\s+/g,' ').slice(0,300));
const ids=await p.$$eval('[data-test-id]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id'))); L('ids',ids.filter(x=>/edit|range|save|cancel|remove|delete|add/i.test(x)).slice(0,30).join(' '));
const eb=p.locator('[data-test-id="button_edit_matrix_page"]'); L('edit btn',await eb.count()); if(await eb.count()){ await eb.click(); await p.waitForTimeout(3000); }
const rows=await p.evaluate(()=>{const rs=[...document.querySelectorAll('tr')].filter(t=>/\$\d|and up/.test(t.innerText)); return rs.map(t=>({txt:t.innerText.replace(/\s+/g,' ').slice(0,50), del:!!t.querySelector('[aria-label*="Remove"], [title*="Remove"], button .material-icons, [data-test-id*="remove"]') && [...t.querySelectorAll('button,[role=button]')].some(b=>/remove|delete|close/i.test((b.getAttribute('aria-label')||'')+(b.getAttribute('data-test-id')||'')+b.innerText))}));});
L('ranges',rows.length,JSON.stringify(rows.slice(0,8)));
const ids2=await p.$$eval('[data-test-id]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id'))); const k={}; ids2.forEach(i=>{const n=i.replace(/[0-9a-f-]{36}/g,'<id>').replace(/_\d+/g,'_<n>'); k[n]=(k[n]||0)+1}); L('edit-mode ids',JSON.stringify(Object.entries(k).filter(([n])=>/range|remove|delete|cell|rule/i.test(n))).slice(0,900));
await p.screenshot({path:EV+'/stg-item6-general-matrix-edit.png'});
const rm=await p.$$eval('[data-test-id]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id')).filter(x=>/remove|delete/i.test(x))); L('remove controls',rm.length,rm.slice(0,4).join(' '),'...',rm.slice(-2).join(' '));
const cancel=p.locator('button').filter({hasText:/Cancel/}).first(); if(await cancel.count()){ await cancel.click(); await p.waitForTimeout(1500); const disc=p.locator('.q-dialog button').filter({hasText:/Discard/}); if(await disc.count()) await disc.first().click(); }
L('writes sent',writes.length?writes.join(','):'none'); await s.close();
