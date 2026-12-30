// receive through the work order's Receive parts window
import {sess,S,read,n} from './lib.mjs'; const e=process.argv[2]; const s=await sess(e); const D=S(e),p=s.page;
p.on('response',async r=>{if(/receive-requested-parts/.test(r.url())&&r.request().method()==='POST'){const q=JSON.parse(r.request().postData());console.log('  POST',r.status(),q.invoice_number,'total',q.total,'tax',q.tax);}});
for(const k of process.argv[3].split(',')){const d=D.wo[k]; await s.go(`/workorders/${d.o}/part-requests`); await p.waitForSelector('[data-test-id="button_part_request_action"]');
 const bb=await p.locator('[data-test-id="button_part_request_action"]').first().boundingBox(); await p.mouse.click(bb.x+bb.width/2,bb.y+bb.height/2); await p.waitForSelector('[data-test-id^="button_receive_select_all_"]'); await p.waitForTimeout(700);
 console.log(k,'vendor cards',await p.locator('[data-test-id^="card_receive_vendor_"]').count());
 await p.locator('[data-test-id^="button_receive_select_all_"]').first().click(); await p.waitForTimeout(500);
 const l=p.locator('[data-test-id^="input_invoice_number_"]').first(); const i=(await l.evaluate(x=>x.tagName))==='INPUT'?l:l.locator('input'); await i.fill('ZW'+k+String(Date.now()).slice(-6)); await p.keyboard.press('Tab'); await p.waitForTimeout(500);
 const r=await read(p,'^currency_text_(row_total|card_)|^input_tax_'); console.log('  ',JSON.stringify(r.map(x=>x[1])));
 await p.locator('[data-test-id^="button_receive_vendor_"]').first().click(); await p.waitForTimeout(4000);
 const fin=await p.evaluate(()=>document.body.innerText.match(/Financial Info[\s\S]{0,260}/)?.[0].replace(/\s+/g,' ')); console.log('  ',fin);
}
await s.close();
