import {sess,S} from './lib.mjs'; import fs from 'fs'; const e=process.argv[2]; const s=await sess(e); const D=S(e),p=s.page;
p.on('request',r=>{if(/pdf/i.test(r.url()))console.log('   REQ',r.method(),r.url().replace(s.host.api,''),(r.postData()||'').slice(0,200))});
for(const k of (process.argv[3]||'A,HC1').split(',')){const id=D.wo[k].po[0][0]; await s.go('/order/'+id); await p.waitForTimeout(1200); const dl=p.waitForEvent('download',{timeout:15000}).catch(()=>null);
 await p.locator('[data-test-id="button_download_purchase_order_pdf"]').first().click(); const d=await dl; if(d){await d.saveAs(`/tmp/sv8736/po-${k}-${e}.pdf`);console.log(k,'saved')} else {await p.waitForTimeout(3000);console.log(k,'no download',s.writes.slice(-2));}}
for(const v of process.argv[3]?[]:['A','B','C']){await s.go(`/parts/vendor/${D.v[v]}/unpaid-invoices`); await p.waitForTimeout(1200); console.log('VENDOR',v,(await p.evaluate(()=>document.querySelector('.q-page').innerText.replace(/\s+/g,' '))).slice(0,1100));}
await s.close();
