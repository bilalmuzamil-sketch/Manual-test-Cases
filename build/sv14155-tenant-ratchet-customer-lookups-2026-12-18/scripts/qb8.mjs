import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
await p.goto('https://sandbox.qbo.intuit.com/app/deposit',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(20000);
await p.evaluate(()=>document.getElementById('onetrust-consent-sdk')?.remove());
const t=await q.text(); const i=t.indexOf('Select the payments'); const j=t.indexOf('Add funds to this deposit'); console.log('len',t.length,'tail of payments list:',t.slice(Math.max(i,j-1500),j+200));
console.log('buttons',JSON.stringify((await p.locator('button').allInnerTexts()).map(x=>x.trim()).filter(x=>x&&x.length<40).slice(0,60)));
await q.close();
