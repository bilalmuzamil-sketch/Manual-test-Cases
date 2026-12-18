// open STAGING Canada sandbox with the QA lead's session; read-only look. Screenshots go to scratchpad (they show his name) — never committed.
import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
const red=t=>t.replace(/Welcome, [^!]*!/g,'Welcome, <name>!').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>');
await p.goto('https://sandbox.qbo.intuit.com/app/homepage',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(15000);
console.log('url',p.url()); console.log(red(await q.text()).slice(0,400)); await q.shot('home');
await q.close();
