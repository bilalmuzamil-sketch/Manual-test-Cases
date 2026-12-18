// QuickBooks sandbox: bank deposit containing the $15.00 1-Parth-customer sales receipt. GO=1 saves.
import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
await p.goto('https://sandbox.qbo.intuit.com/app/deposit',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(20000);
await p.evaluate(()=>document.getElementById('onetrust-consent-sdk')?.remove());
for(const pg of ['1','2','3']){ if(pg!=='1'){ const pager=p.locator('text=/of 117/').first().locator('xpath=..'); const el=pager.getByText(pg,{exact:true}).first(); if(await el.count()){ await el.click(); await p.waitForTimeout(4000);} }
 const n=await p.locator('[role="row"], tr').filter({hasText:'1-Parth-customer'}).count(); console.log('page',pg,'parth rows',n); if(n) break; }
const hit=await p.evaluate(()=>{ const rows=[...document.querySelectorAll('[role="row"], tr')]; const r=rows.filter(x=>/1-Parth-customer/.test(x.innerText)); return r.map(x=>x.innerText.replace(/\s+/g,' ').slice(0,160)); }); console.log('rows',JSON.stringify(hit));
const box=await p.evaluate(()=>{ const rows=[...document.querySelectorAll('[role="row"], tr')].filter(x=>/1-Parth-customer/.test(x.innerText)&&/Sales Receipt/.test(x.innerText)&&/15\.00/.test(x.innerText)&&x.innerText.length<120); const r=rows[0]; if(!r) return null; const cb=r.querySelector('input[type="checkbox"]'); (cb||r).scrollIntoView({block:'center'}); const b=(cb||r).getBoundingClientRect(); return {x:b.x+b.width/2,y:b.y+b.height/2,txt:r.innerText.replace(/\s+/g,' '),hasCb:!!cb}; });
console.log('target',JSON.stringify(box)); if(box){ await p.mouse.click(box.x,box.y); await p.waitForTimeout(2000); }
const t=await q.text(); console.log('amount', t.match(/AMOUNT \$[\d,.]+/)?.[0], t.match(/Total \$[\d,.]+/)?.[0]);
await q.shot('deposit-ticked');
console.log('savebtns',JSON.stringify(await p.locator('button, [role=button]').evaluateAll(els=>els.map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim()).filter(x=>/save|close/i.test(x)))));
if(process.env.GO){ await p.locator('button, [role=button]').filter({hasText:/^Save and new$/}).first().click(); await p.waitForTimeout(9000); console.log('after',p.url()); await q.shot('deposit-saved'); const tt=await q.text(); console.log(tt.match(/(error|cannot|required)[^.]{0,120}/i)?.[0]||'no error text'); }
await q.close();
