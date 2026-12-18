import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page; const name=process.argv[2]||'1-Parth-customer';
const red=t=>t.replace(/Welcome, [^!]*!/g,'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>').replace(/Good (morning|afternoon|evening), [^!]*!/g,'Good day!');
await p.goto('https://sandbox.qbo.intuit.com/app/customers',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(15000);
const s=p.locator('input[placeholder="Search"]').last(); await s.fill(name); await p.waitForTimeout(6000);
await p.getByText(name,{exact:true}).first().click(); await p.waitForTimeout(15000);
console.log('url',p.url()); const t=red(await q.text()); console.log(t.slice(t.indexOf('Transaction List')>0?t.indexOf('Transaction List'):0).slice(0,3000)); await q.shot('cust');
await q.close();
