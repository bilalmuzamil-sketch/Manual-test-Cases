import { qbStart } from '/home/user/Manual-test-Cases/build/credit-terms/run66/qblib.mjs';
const OUT='/tmp/claude-0/s/603979787929/scratchpad/qb'; const q=await qbStart(OUT,'stgcan'); const p=q.page;
await p.goto('https://sandbox.qbo.intuit.com/app/deposit',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(18000);
const t=await q.text(); for(const m of t.matchAll(/1-Parth-customer[^$]{0,80}\$[\d,.]+/g)) console.log('TXT',m[0]);
const info=await p.evaluate(()=>{ const out=[]; for(const el of document.querySelectorAll('*')){ if(el.children.length===0 && /1-Parth-customer/.test(el.textContent)){ let r=el; for(let k=0;k<6&&r;k++){ if(/\$15\.00|\$150\.83/.test(r.innerText||'')&& (r.innerText||'').length<200){ out.push([r.tagName,r.className.toString().slice(0,60),r.innerText.replace(/\s+/g,' ')]); break;} r=r.parentElement; } } } return out.slice(0,10); });
console.log(JSON.stringify(info,null,0));
await q.close();
