import { open, ST } from './B.mjs'; import fs from 'fs';
const key=process.argv[2]; const R=ST[key].records; const W=R.wos?.A; const B=await open(); const p=B.page; const out={key};
const txt=async()=>p.evaluate(()=>document.body.innerText.replace(/\s+/g,' '));
try{
 await B.toHD(); out.bar=await B.as(key); out.v=await B.ver();
 if(key==='10005786'){
   await B.go(`/workorders/${W.id}`,7000); out.tabs=await p.evaluate(()=>[...document.querySelectorAll('a,[role=tab],.q-tab')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(t=>t&&t.length<30));
   await B.snap(key,'01-work-order','Work order '+W.number+' (Estimate) for ST-S-10005786 Customer as it opens, Lines tab');
   const fin=p.locator('a:has-text("Finance"), [role=tab]:has-text("Finance")').first(); out.finance=await fin.count();
   if(out.finance){ await fin.click(); await p.waitForTimeout(4000);
     await p.locator('text=SUMMARY').last().scrollIntoViewIfNeeded(); await p.evaluate(()=>{ const e=[...document.querySelectorAll('*')].find(x=>x.childElementCount===0&&x.innerText?.trim()==='SUMMARY'); e?.scrollIntoView({block:'start'}); }); await p.waitForTimeout(1500);
     out.sumText=(await p.evaluate(()=>{ const e=[...document.querySelectorAll('*')].find(x=>x.childElementCount===0&&x.innerText?.trim()==='SUMMARY'); return e?.closest('div')?.parentElement?.innerText?.replace(/\s+/g,' ').slice(0,600); }));
     await B.snap(key,'02-finance-tab','Work order '+W.number+' Finance tab scrolled to the estimate SUMMARY: tax name (GST), tax amount and total');
     await p.locator('text=Financial Info').first().scrollIntoViewIfNeeded(); await p.waitForTimeout(1000);
     await B.snap(key,'03-financial-info','Work order '+W.number+' Financial Info card: Parts $100.00, Subtotal, GST, Total'); }
 }
 if(key==='10005787'){
   await B.go(`/workorders/${W.id}`,7000); out.text=(await txt()).slice(0,900);
   out.cand=await p.evaluate(()=>[...document.querySelectorAll('button,[role=button],i')].filter(e=>e.offsetParent).map(e=>({t:(e.innerText||'').trim().slice(0,30),dt:e.getAttribute('data-test-id'),aria:e.getAttribute('aria-label'),r:e.getBoundingClientRect().top|0})).filter(x=>x.r<420));
   await B.snap(key,'02-customer-card','Work order '+W.number+' for ST-S-10005787 Customer: the customer block at the top of the work order (Customer, Contact, Phone, Authorizer, Bill To) as it shows before Ship To; today there is no expand control on it',{full:false});
 }
}catch(e){ out.err=String(e).slice(0,400); try{ await p.screenshot({path:`err-${key}.png`}); }catch{} }
finally{ try{ out.exitBar=await B.exit(); }catch(e){ out.exitErr=String(e).slice(0,200);} fs.writeFileSync(`s2-${key}.json`,JSON.stringify(out,null,1)); await B.close(); }
console.log(JSON.stringify(out).slice(0,3000));
