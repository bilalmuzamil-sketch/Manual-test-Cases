// node read.mjs <tag> <who...>  : reads Payments + Payment Methods for each login, with pictures
import {person} from './portal.mjs'; import fs from 'fs'; const [tag,...W]=process.argv.slice(2); const R={};
await Promise.all(W.map(async w=>{ const s=await person(w,{dpr:2}); const r={}; 
  await s.go('/payments'); r.url=s.p.url(); r.payText=(await s.p.locator('main').first().innerText()).replace(/\s*\n+\s*/g,' | ').slice(0,900); await s.shot(`${tag}-${w}-payments`);
  const P=await s.props('/payments'); const d=P.props?.payments; const L=d?.data||d||[]; r.payments=Array.isArray(L)?L.map(x=>({id:x.id,inv:x.invoice_number||x.reference||x.invoice?.number,cust:x.customer_name||x.customer?.name,amt:x.amount??x.total,st:x.status})):Object.keys(P.props||{});
  r.nPay=L.length; await s.go('/payment-methods'); r.pmText=(await s.p.locator('main').first().innerText()).replace(/\s*\n+\s*/g,' | ').slice(0,700); await s.shot(`${tag}-${w}-cards`);
  await s.save(); await s.b.close(); R[w]=r; })); fs.writeFileSync(`read-${tag}.json`,JSON.stringify(R,null,1)); for(const w of W) console.log('=====',w,'\nPAY',R[w].payText,'\n',JSON.stringify(R[w].payments).slice(0,700),'\nCARDS',R[w].pmText);
