// QuickBooks sandbox: open the -$15.00 Deposit on 1-Parth-customer and delete it (GO=1)
import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
await p.goto('https://sandbox.qbo.intuit.com/app/customerdetail?nameId=1350',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(16000);
await p.evaluate(()=>document.getElementById('onetrust-consent-sdk')?.remove());
const row=p.locator('tr',{hasText:'Deposit'}).filter({hasText:'15.00'}).first(); console.log('row',(await row.innerText()).replace(/\s+/g,' '));
await row.getByText('View/Edit').first().click(); await p.waitForTimeout(15000); console.log('url',p.url());
await p.evaluate(()=>document.getElementById('onetrust-consent-sdk')?.remove());
const btns=await p.locator('button, [role=button], a').evaluateAll(els=>els.map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim()).filter(x=>x&&x.length<30)); console.log('btns',JSON.stringify([...new Set(btns)].filter(x=>/more|delete|save|close|void/i.test(x))));
if(process.env.GO){ await p.locator('button, [role=button], a').filter({hasText:/^More$/}).first().click(); await p.waitForTimeout(1500);
 console.log('menu',JSON.stringify(await p.locator('[role=menuitem], li').allInnerTexts().then(a=>a.filter(x=>/delete|void|transaction/i.test(x)).slice(0,10))));
 await p.locator('[role=menuitem], li, button').filter({hasText:/^Delete$/}).first().click(); await p.waitForTimeout(2500);
 const dl=await p.locator('[role=dialog], [role=alertdialog]').allInnerTexts(); console.log('dialogs',JSON.stringify(dl.map(x=>x.replace(/\s+/g,' ').slice(0,200))));
 await q.shot('del-confirm'); const yes=p.locator('[role=dialog] button, [role=alertdialog] button').filter({hasText:/^Delete transaction$/}).last(); console.log('yes',await yes.count(), await yes.innerText().catch(()=>'')); await yes.click(); await p.waitForTimeout(8000); console.log('after',p.url()); }
await q.close();
