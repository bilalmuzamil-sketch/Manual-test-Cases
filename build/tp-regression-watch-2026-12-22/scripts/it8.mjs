import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; const D=PROD?'/tmp/qa8p':'/tmp/qa8s'; fs.mkdirSync(D,{recursive:true});
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:u,pw,vp:{width:1600,height:1000},dpr:2}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:2});
const p=s.page; const net=[]; p.on('response',async r=>{ if(/categor/i.test(r.url())&&r.request().method()!=='GET'){ let b=''; try{b=(await r.text()).slice(0,160)}catch(e){} net.push(r.status()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,80)+' -> '+b);} });
const dlg=async()=>p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,250));
await p.goto(s.host.app+'/administration/categories',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
const ids=await p.$$eval('[data-test-id]',els=>els.filter(e=>e.offsetParent!==null).map(e=>e.getAttribute('data-test-id')+'«'+(e.innerText||'').trim().replace(/\s+/g,' ').slice(0,25)+'»'));
console.log('ids',ids.filter(x=>!/menu|nav_|sidebar/i.test(x)).slice(0,25).join(' | '));
const unc=await p.evaluate(()=>[...document.querySelectorAll('tr,.q-item')].filter(e=>/^\s*Uncategorized\b/.test(e.innerText)).map(e=>e.innerText.replace(/\s+/g,' ').slice(0,100)));
console.log('Uncategorized rows',JSON.stringify(unc));
// 1) click the real Uncategorized
const ur=p.getByText('Uncategorized',{exact:true}).first(); await ur.click().catch(e=>console.log('click unc',e.message.slice(0,80))); await p.waitForTimeout(2500);
const d1=await dlg(); console.log('after clicking Uncategorized:',d1);
if(d1!=='none'){ const del=await p.evaluate(()=>{const b=[...document.querySelectorAll('.q-dialog button')].find(x=>/delete/i.test(x.innerText)); return b?{t:b.innerText.trim(),dis:b.disabled||b.getAttribute('aria-disabled')==='true'||b.classList.contains('disabled')}:null}); console.log('delete button',JSON.stringify(del));
  const db=p.locator('.q-dialog button').filter({hasText:/delete/i}).first(); if(await db.count()){ await db.hover({force:true}).catch(()=>{}); await p.waitForTimeout(1500); console.log('tooltip',await p.evaluate(()=>[...document.querySelectorAll('.q-tooltip')].map(e=>e.innerText).join('|'))); }
  await p.screenshot({path:EV+`/${E}-item8-uncategorized-open.png`}); await p.keyboard.press('Escape'); await p.goto(s.host.app+'/administration/categories',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000); }
else await p.screenshot({path:EV+`/${E}-item8-uncategorized-click.png`});
// 2) New Category named Uncategorized
const nb=p.locator('button').filter({hasText:/new category|add category/i}).first(); console.log('new btn',await nb.count());
if(await nb.count()){ await nb.click(); await p.waitForTimeout(2000); const ni=p.locator('[data-test-id="category_name_input"]'); const inp=(await ni.evaluate(e=>e.tagName))==='INPUT'?ni:ni.locator('input'); await inp.fill('Uncategorized'); await p.waitForTimeout(1500);
  const sv=p.locator('[data-test-id="category_save_button"]'); console.log('new "Uncategorized": save disabled',await sv.isDisabled(),'| dialog',await dlg()); await p.screenshot({path:EV+`/${E}-item8-new-uncategorized.png`}); }
console.log(net.join('\n')); await s.browser.close();
