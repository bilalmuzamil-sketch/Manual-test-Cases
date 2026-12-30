import {sess,S,read,n} from './lib.mjs'; import fs from 'fs'; const e=process.argv[2]; const s=await sess(e); const D=S(e),p=s.page;
const txt=async(sel,l=900)=>(await p.evaluate(x=>(document.querySelector(x)||document.body).innerText.replace(/\s+/g,' '),sel)).slice(0,l);
const oid=k=>k==='STOCK'?D.x.stock:D.wo[k].po[0][0];
for(const k of process.argv[3]?process.argv[3].split(','):['A','EDIT','HC1']){ await s.go('/order/'+oid(k)); await p.waitForTimeout(1500); console.log('PO DETAILS',k,p.url().replace(s.host.app,''),'\n  ',(await txt('.q-page',1500))); console.log('  buttons',await p.evaluate(()=>[...document.querySelectorAll('.q-page button,.q-page [role=tab]')].filter(x=>x.getBoundingClientRect().width).map(x=>(x.dataset.testId||'')+':'+x.innerText.trim().slice(0,18)).join(' ; '))); await p.screenshot({path:`/tmp/sv8736/po-${k}-${e}.png`}); }
console.log('order V api',JSON.stringify(await s.api('/api/inventory/orders/'+oid('V'))).slice(0,200));
const dl=(await s.api('/api/inventory/deliveries?pagination[page]=1&pagination[rowsPerPage]=40')).json.data.collection;
for(const k of ['ZV','ZHC','ZEDITe','ZSTOCK']){const r=dl.find(x=>String(x.invoice_number||x.invoiceNumber).startsWith(k)); if(!r) continue; await s.go('/parts/delivery/'+r.id); await p.waitForTimeout(1200); console.log('INVOICE',k,'\n  ',await txt('.q-page',1500)); await p.screenshot({path:`/tmp/sv8736/inv-${k}-${e}.png`});}
console.log('  buttons',await p.evaluate(()=>[...document.querySelectorAll('.q-page button')].filter(x=>x.getBoundingClientRect().width).map(x=>(x.dataset.testId||'')+':'+x.innerText.trim().slice(0,18)).join(' ; ')));
await s.go('/parts/deliveries'); await p.waitForTimeout(1500); console.log('VENDOR INVOICES LIST', (await p.evaluate(()=>[...document.querySelectorAll('tbody tr')].map(t=>t.innerText.replace(/\s+/g,' ')).filter(t=>/ Z[A-Z]/.test(t)).slice(0,14))).join('\n   '));
await s.close();
