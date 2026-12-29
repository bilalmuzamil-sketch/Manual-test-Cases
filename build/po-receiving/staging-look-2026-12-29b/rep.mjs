import { hiDpi, APP, ver } from '../staging-look-2026-12-29/lib.mjs';
const r=process.argv[2]; const {browser,page}=await hiDpi('/reports/'+r);
await page.goto(APP+'/reports/'+r,{waitUntil:'domcontentloaded'}); await page.waitForSelector('table tbody tr',{timeout:45000}).catch(()=>{}); await page.waitForTimeout(3000);
console.log(await ver(page), page.url());
console.log(await page.evaluate(()=>JSON.stringify({h:[...document.querySelectorAll('table thead th')].map(x=>x.innerText.trim()),btn:[...document.querySelectorAll('button')].map(b=>b.innerText.trim()||b.getAttribute('aria-label')).filter(Boolean).slice(0,40),inp:[...document.querySelectorAll('input')].map(i=>i.placeholder||i.getAttribute('aria-label')),r:[...document.querySelectorAll('table tbody tr')].slice(0,3).map(x=>[...x.cells].map(c=>c.innerText.trim())),last:[...document.querySelectorAll('table tr')].slice(-1).map(x=>x.innerText.slice(0,200))})));
const cs=page.locator('[aria-label="Column Selection"]').first(); if(await cs.count()){await cs.click(); await page.waitForTimeout(700); console.log('cols',await page.evaluate(()=>[...document.querySelectorAll('.q-menu .q-item')].map(i=>i.innerText.trim()+':'+(i.querySelector('[aria-checked]')?.getAttribute('aria-checked'))).join(' | ')));}
await page.screenshot({path:'/tmp/claude-0/s/009377708766/scratchpad/look/rep-'+r+'.png'}); await browser.close();
