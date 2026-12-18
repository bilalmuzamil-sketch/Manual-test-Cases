import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
await p.goto('https://sandbox.qbo.intuit.com/app/deposit',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(18000);
const t=(await q.text()).replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>'); const i=t.indexOf('Bank Deposit'); console.log(t.slice(i,i+2500)); await q.shot('deposit');
const rows=await p.$$eval('table tr',trs=>trs.map(r=>r.innerText.replace(/\s+/g,' ')).filter(x=>/1-Parth|DEP-5103|Sales Receipt/.test(x)).slice(0,10)); console.log('ROWS',JSON.stringify(rows));
await q.close();
