import {sess,S,read,n} from './lib.mjs'; import fs from 'fs'; const e=process.argv[2], keys=process.argv[3].split(','); const s=await sess(e); const D=S(e),p=s.page;
let last=null; p.on('response',async r=>{const u=r.url(); if(/receive-requested-parts|orders\/accept/.test(u)&&r.request().method()==='POST'){ last={u:new URL(u).pathname,st:r.status(),q:r.request().postData(),b:await r.text().catch(()=>'')}; }});
const LOG='/tmp/sv8736/recv-'+e+'.jsonl';
for(const kk of keys){ const [k,mode]=kk.split(':'); const d=D.wo[k]; const id=k==='STOCK'?D.x.stock:d.po[0][0]; last=null;
 await s.go(`/order/${id}?receive=1${d?'&workOrderId='+d.o:''}&returnTo=Orders`); await p.waitForSelector(`[data-test-id="currency_text_subtotal_${id}"]`,{timeout:15000}); await p.waitForTimeout(500);
 const ids=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id^="checkbox_item_"]')].map(x=>x.dataset.testId.slice(14)));
 const set=async(t,v)=>{const l=p.locator(`[data-test-id="${t}"]`).first(); const i=(await l.evaluate(x=>x.tagName))==='INPUT'?l:l.locator('input'); await i.fill(String(v)); };
 if(mode==='part8') for(const i of ids.slice(8)) await p.locator(`[data-test-id="checkbox_item_${i}"]`).click();
 if(mode==='edit'){ await set('input_cost_'+ids[0],10.00555); await set('input_qty_'+ids[1],1); await set('input_cost_'+ids[2],20.00444);}
 const inv=`Z${k}${mode?mode[0]:''}${String(Date.now()).slice(-6)}`; await set('input_invoice_'+id,inv); await p.keyboard.press('Tab'); await p.waitForTimeout(500);
 const r=await read(p,'^(currency_text_(line_total|subtotal|total)_|input_tax_)'); const all=t=>r.filter(x=>x[0]===t).map(x=>x[1]); const ln=all('currency_text_line_total').map(n);
 const b=p.locator(`[data-test-id="button_receive_po_${id}"]`).first(); await b.scrollIntoViewIfNeeded(); await b.click(); await p.waitForTimeout(2500);
 const dlg=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].filter(x=>x.getBoundingClientRect().width).map(x=>x.innerText.replace(/\s+/g,' ').slice(0,300)+' || '+[...x.querySelectorAll('button')].map(b=>b.dataset.testId).join(',')));
 if(dlg.length){ console.log('  DIALOG',dlg); const y=p.locator('.q-dialog button').filter({hasText:/partial|keep|continue|yes|confirm|ordered/i}).last(); if(await y.count()) {await y.click(); await p.waitForTimeout(2500);} }
 for(let i=0;i<10&&!last;i++) await p.waitForTimeout(500);
 const q=last&&JSON.parse(last.q); const o=(await s.api('/api/inventory/orders/'+id)).json?.data?.order;
 console.log(k,mode||'',inv,'| screen sub',all('currency_text_subtotal').join('+'),'tax',all('input_tax').join('+'),'total',all('currency_text_total').join('+'),'lines',ln.join(' '),'| sent',last?.u.split('/').pop(),last?.st,'total',q?.total,'tax',q?.tax,'| ->',p.url().replace(s.host.app,''),'| PO now',o?.status,o?.total_price_decimal, last?.st>=300?last.b.slice(0,300):'');
 fs.appendFileSync(LOG,JSON.stringify({k,mode,id,inv,screen:r,sent:q,resp:last?.b,url:p.url()})+'\n');
}
await s.close();
