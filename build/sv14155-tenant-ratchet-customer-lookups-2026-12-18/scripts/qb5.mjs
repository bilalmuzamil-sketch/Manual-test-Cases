import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page; const want=process.argv[2]||'DEP-5103';
await p.goto('https://sandbox.qbo.intuit.com/app/customerdetail?nameId=1350',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(16000);
const row=p.locator('tr',{hasText:want}).first(); console.log('row',(await row.innerText()).replace(/\s+/g,' '));
await row.getByText('View/Edit').first().click(); await p.waitForTimeout(15000); console.log('url',p.url());
const t=(await q.text()).replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>'); console.log(t.slice(0,1800)); await q.shot('sr');
const dep=await p.evaluate(()=>[...document.querySelectorAll('input')].map(i=>[i.getAttribute('aria-label')||i.name||i.id,i.value]).filter(x=>x[1]).slice(0,40)); console.log(JSON.stringify(dep));
await q.close();
