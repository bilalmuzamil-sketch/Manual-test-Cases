// QuickBooks sandbox: change Sales Receipt DEP-5103 (txnId 3977) "Deposit to" -> Undeposited Funds. GO=1 to save.
import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
await p.goto('https://sandbox.qbo.intuit.com/app/salesreceipt?txnId=3977',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(18000);
await p.evaluate(()=>document.getElementById('onetrust-consent-sdk')?.remove());
const id=await p.locator('input[value="Chequing"]').first().getAttribute('id'); const f=p.locator('#'+id); console.log('field',id);
await f.click(); await f.fill(''); await f.type('Undeposited',{delay:80}); await p.waitForTimeout(3000);
const opts=await p.locator('[role="option"]').allInnerTexts(); console.log('opts',JSON.stringify(opts.slice(0,10)));
const o=p.locator('[role="option"]',{hasText:/Undeposited Funds/}).first(); if(await o.count()){ await o.click(); await p.waitForTimeout(1500);} 
console.log('now',await p.locator('input[id^="idsDropdownTypeaheadTextField"]').evaluateAll(els=>els.map(e=>e.value)));
await q.shot('sr-edit');
const btns=await p.locator('button').allInnerTexts(); console.log('buttons',JSON.stringify(btns.map(b=>b.trim()).filter(b=>/save|close/i.test(b))));
if(process.env.GO){ const b=p.locator('button',{hasText:/^Save and close$/}).first(); if(await b.count()) await b.click(); else await p.locator('button',{hasText:/^Save$/}).first().click(); await p.waitForTimeout(8000); console.log('after url',p.url()); console.log((await q.text()).slice(0,300).replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>')); await q.shot('sr-saved'); }
await q.close();
